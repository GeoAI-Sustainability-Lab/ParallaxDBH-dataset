# -*- coding: utf-8 -*-
"""Build the ParallaxDBH dataset release from the source folders: new file names, metadata tables and (with --copy) the renamed
copies, checked against their SHA-256 checksums.

Usage:
    python build_release.py SOURCE_INVENTORY_CSV OUT_DIR [--masks MASKS_CSV MASKED_FILES_CSV] [--copy SOURCE_ROOT]
                            [--budget SECONDS]
SOURCE_INVENTORY_CSV is the output of heic_meta.py. Without --copy only metadata/photos.csv, metadata/trees.csv and
metadata/build_log.txt are written; with --copy the photographs are also copied from SOURCE_ROOT to OUT_DIR/images/. With
--masks, the photographs listed in MASKS_CSV (privacy_masks.csv) are released as written by apply_privacy_masks.py: they are not
copied, and photos.csv takes their size and SHA-256 from MASKED_FILES_CSV, the record of apply_privacy_masks.py. Copying skips
photographs already in place with the expected size and stops after --budget seconds, so that it can be resumed. The source
files are only read, never moved or changed."""
import csv, datetime as dt, hashlib, json, math, os, shutil, statistics, sys, time
from collections import defaultdict

# Scientific names checked against the Taiwan Catalogue of Life (TaiCOL), the Plants of Taiwan database and Plants of the World
# Online on 2026-12-08.
SPECIES = {"茄苳": "Bischofia javanica", "楓香": "Liquidambar formosana", "肯氏南洋杉": "Araucaria cunninghamii",
           "大王椰子": "Roystonea regia", "阿勃勒": "Cassia fistula", "黃連木": "Pistacia chinensis", "鐵刀木": "Senna siamea",
           "流蘇": "Chionanthus retusus", "小葉南洋杉": "Araucaria heterophylla", "樟樹": "Camphora officinarum",
           "小葉欖仁": "Terminalia mantaly", "竹柏": "Nageia nagi", "掌葉蘋婆": "Sterculia foetida", "美人樹": "Ceiba speciosa",
           "藍花楹": "Jacaranda mimosifolia", "陰香": "Cinnamomum burmannii", "檸檬桉": "Corymbia citriodora",
           "白千層": "Melaleuca leucadendra", "小葉桃花心木": "Swietenia mahagoni", "山鳳果": "Garcinia hombroniana",
           "鳳凰木": "Delonix regia", "石栗": "Aleurites moluccanus", "木賊葉木麻黃": "Casuarina equisetifolia"}
SITE_DIR = {"tree": "campus", "tree_complex300": "forest"}
EDITED_NOTE = ("Copy of {orig} of the same set, edited (cropped) in iOS to a height of 2,268 pixels; kept as pair {pair}, as in "
               "the source folders (README, Known issues 1)")
T093_NOTE = "File order and capture time disagree; the left and right photographs may be shifted by one (README, Known issues 2)"
PHOTO_FIELDS = ["file_name", "path", "site", "tree_id", "distance_cm", "pair", "side", "datetime_original", "utc_offset", "width_px",
                "height_px", "heif_rotation_deg", "focal_length_mm", "focal_length_35mm", "f_number", "exposure_s", "iso", "gps_lat",
                "gps_lon", "gps_alt_m", "gps_hpe_m", "gps_img_direction_deg", "accel_x", "accel_y", "accel_z", "roll_deg",
                "masked_regions", "bytes", "sha256", "source_folder", "source_file", "duplicate_of", "note"]
TREE_FIELDS = ["tree_id", "site", "batch", "species_zh", "species_sci", "dbh_gt_cm", "n_photos", "distances_cm", "date_first",
               "date_last", "gps_lat_median", "gps_lon_median", "gps_hpe_median_m", "source_folder"]


def parse(rel):
    p = rel.split("/")
    if len(p) != 6 or p[0] not in SITE_DIR or p[3] not in ("sample1", "sample2", "sample3") or p[4] not in ("left", "right"):
        return None
    site = SITE_DIR[p[0]]
    head, dbh = p[1].rsplit("_DBH_", 1)
    if site == "campus":
        num, sp = head.split("_", 1)
        tid = f"T{int(num):03d}"
    else:
        num, sp = head, ""
        tid = f"C{int(num[1:]):02d}"
    return dict(site=site, tree_id=tid, species_zh=sp, dbh_gt_cm=float(dbh), distance_cm=int(p[2]), pair=int(p[3][-1]),
                side="L" if p[4] == "left" else "R", source_folder="/".join(p[:5]), source_file=p[5], tree_folder=p[1])


def main():
    args = sys.argv[1:]
    src_root, masks_csv, masked_csv, budget = None, None, None, float("inf")
    if "--copy" in args:
        k = args.index("--copy"); src_root = args[k + 1]; del args[k:k + 2]
    if "--masks" in args:
        k = args.index("--masks"); masks_csv, masked_csv = args[k + 1], args[k + 2]; del args[k:k + 3]
    if "--budget" in args:
        k = args.index("--budget"); budget = float(args[k + 1]); del args[k:k + 2]
    t0 = time.time()
    inv_csv, out = args
    os.makedirs(os.path.join(out, "metadata"), exist_ok=True)
    log = []
    inv = list(csv.DictReader(open(inv_csv, encoding="utf-8")))
    by_sha = defaultdict(list)
    for r in inv:
        by_sha[r["sha256"]].append(r["rel_path"])
    photos, trees = [], {}
    for r in inv:
        m = parse(r["rel_path"])
        if m is None:
            twin = [x for x in by_sha[r["sha256"]] if x != r["rel_path"]]
            log.append(f"not released (not in a tree/distance/pair/side folder): {r['rel_path']}"
                       + (f"; byte-identical to {', '.join(twin)}" if twin else ""))
            continue
        edited = r["file_name"].startswith("IMG_E")
        fn = f"{m['site']}_{m['tree_id']}_d{m['distance_cm']}_p{m['pair']}_{m['side']}{'_edited' if edited else ''}.HEIC"
        acc = [float(r[k]) for k in ("accel_x", "accel_y", "accel_z")] if r["accel_x"] else None
        note = T093_NOTE if m["tree_id"] == "T093" and m["distance_cm"] in (250, 300) else ""
        photos.append(dict(file_name=fn, path=f"images/{m['site']}/{m['tree_id']}/{fn}", site=m["site"], tree_id=m["tree_id"],
                           distance_cm=m["distance_cm"], pair=m["pair"], side=m["side"],
                           datetime_original=r["datetime_original"].replace(":", "-", 2).replace(" ", "T") + (f".{r['subsec']}" if r["subsec"] else ""),
                           utc_offset=r["offset_time"], width_px=r["width_px"], height_px=r["height_px"],
                           heif_rotation_deg=r["heif_rotation_deg"], focal_length_mm=r["focal_length_mm"],
                           focal_length_35mm=r["focal_length_35mm"], f_number=r["f_number"],
                           exposure_s=f"{float(r['exposure_s']):.6f}" if r["exposure_s"] else "", iso=r["iso"],
                           gps_lat=f"{float(r['gps_lat']):.7f}" if r["gps_lat"] else "",
                           gps_lon=f"{float(r['gps_lon']):.7f}" if r["gps_lon"] else "",
                           gps_alt_m=f"{float(r['gps_alt_m']):.2f}" if r["gps_alt_m"] else "",
                           gps_hpe_m=f"{float(r['gps_hpe_m']):.2f}" if r["gps_hpe_m"] else "",
                           gps_img_direction_deg=f"{float(r['gps_img_direction_deg']):.2f}" if r["gps_img_direction_deg"] else "",
                           accel_x=f"{acc[0]:.6f}" if acc else "", accel_y=f"{acc[1]:.6f}" if acc else "",
                           accel_z=f"{acc[2]:.6f}" if acc else "",
                           roll_deg=f"{math.degrees(math.atan2(acc[1], acc[0])):.3f}" if acc else "",
                           masked_regions=0, bytes=r["bytes"], sha256=r["sha256"], source_folder=m["source_folder"], source_file=m["source_file"],
                           duplicate_of="", note=note, _edited=edited))
        t = trees.setdefault(m["tree_id"], dict(tree_id=m["tree_id"], site=m["site"], species_zh=m["species_zh"],
                                                dbh_gt_cm=m["dbh_gt_cm"], source_folder=f"{m['source_folder'].split('/')[0]}/{m['tree_folder']}",
                                                rows=[]))
        t["rows"].append(photos[-1])
    # edited copies (IMG_E....) point to the original capture of the same tree and distance
    for p in photos:
        if p.pop("_edited"):
            orig = [q for q in photos if q["tree_id"] == p["tree_id"] and q["distance_cm"] == p["distance_cm"]
                    and q["source_file"] == p["source_file"].replace("IMG_E", "IMG_")]
            assert len(orig) == 1, p["file_name"]
            p["duplicate_of"] = orig[0]["file_name"]
            p["note"] = EDITED_NOTE.format(orig=orig[0]["file_name"], pair=p["pair"])
            log.append(f"edited copy: {p['file_name']} (source {p['source_file']}) duplicates {orig[0]['file_name']} "
                       f"(source {orig[0]['source_file']})")
    # privacy masks: the masked photographs are released as written by apply_privacy_masks.py
    if masks_csv:
        boxes = defaultdict(list)
        for r in csv.DictReader(open(masks_csv, encoding="utf-8")):
            boxes[r["file_name"]].append(tuple(int(round(float(r[k]))) for k in ("x0", "y0", "x1", "y1")))
        nmask = {k: len(v) for k, v in boxes.items()}
        rec = {r["file_name"]: r for r in csv.DictReader(open(masked_csv, encoding="utf-8"))}     # the last row of a photograph counts
        names = {p["file_name"] for p in photos}
        assert set(nmask) <= names, sorted(set(nmask) - names)[:5]
        key = lambda b: hashlib.sha1(json.dumps(sorted(b)).encode()).hexdigest()[:12]
        missing = sorted(f for f in nmask if f not in rec or rec[f]["masks_key"] != key(boxes[f]))
        assert not missing, f"{len(missing)} masked photographs not yet written with their current rectangles, e.g. {missing[:3]}"
        for p in photos:
            if p["file_name"] in nmask:
                r = rec[p["file_name"]]
                p.update(masked_regions=nmask[p["file_name"]], bytes=r["bytes"], sha256=r["sha256"], heif_rotation_deg="0")
        log.append(f"privacy masks: {sum(nmask.values())} rectangles in {len(nmask)} photographs, released as masked copies")
    # one photograph per tree, distance, pair and side; each pair taken left first
    key = defaultdict(list)
    for p in photos:
        key[(p["tree_id"], p["distance_cm"], p["pair"], p["side"])].append(p)
    assert all(len(v) == 1 for v in key.values()), [k for k, v in key.items() if len(v) != 1]
    order_issues = []
    for (tid, dist, pair, side), (p,) in key.items():
        if side == "L":
            q = key[(tid, dist, pair, "R")][0]
            if not p["datetime_original"] < q["datetime_original"]:
                order_issues.append((tid, dist, pair, "right photograph taken before the left"))
            gap = (dt.datetime.fromisoformat(q["datetime_original"]) - dt.datetime.fromisoformat(p["datetime_original"])).total_seconds()
            if gap > 20:
                order_issues.append((tid, dist, pair, f"right photograph taken {gap:.1f} s after the left"))
        if side == "L" and pair < 3:
            nxt = key.get((tid, dist, pair + 1, "L"))
            if nxt and not p["datetime_original"] < nxt[0]["datetime_original"] and not p["duplicate_of"] and not nxt[0]["duplicate_of"]:
                order_issues.append((tid, dist, pair, "pair numbered before a pair taken earlier"))
    for tid, dist, pair, what in sorted(order_issues):
        log.append(f"capture order: {tid} {dist} cm pair {pair}: {what}")
    # tree table
    for t in trees.values():
        rows = t.pop("rows")
        t["batch"] = "campus" if t["site"] == "campus" else ("forest_dev" if int(t["tree_id"][1:]) <= 20 else "forest_batch2")
        t["species_sci"] = SPECIES.get(t["species_zh"], "")
        assert t["site"] == "forest" or t["species_sci"], t["species_zh"]
        t["n_photos"] = len(rows)
        t["distances_cm"] = " ".join(str(d) for d in sorted({r["distance_cm"] for r in rows}))
        dts = sorted(r["datetime_original"] for r in rows)
        t["date_first"], t["date_last"] = dts[0][:10], dts[-1][:10]
        for k, col in (("gps_lat_median", "gps_lat"), ("gps_lon_median", "gps_lon"), ("gps_hpe_median_m", "gps_hpe_m")):
            vals = [float(r[col]) for r in rows if r[col]]
            t[k] = f"{statistics.median(vals):.{2 if k.endswith('_m') else 7}f}" if vals else ""
    tree_rows = sorted(trees.values(), key=lambda t: (t["site"] != "campus", t["tree_id"]))
    photos.sort(key=lambda p: (p["site"] != "campus", p["tree_id"], p["distance_cm"], p["pair"], p["side"]))
    with open(os.path.join(out, "metadata", "photos.csv"), "w", newline="", encoding="utf-8") as fo:
        w = csv.DictWriter(fo, fieldnames=PHOTO_FIELDS); w.writeheader(); w.writerows(photos)
    with open(os.path.join(out, "metadata", "trees.csv"), "w", newline="", encoding="utf-8") as fo:
        w = csv.DictWriter(fo, fieldnames=TREE_FIELDS); w.writeheader(); w.writerows({k: t[k] for k in TREE_FIELDS} for t in tree_rows)
    n_c = sum(p["site"] == "campus" for p in photos); n_f = len(photos) - n_c
    log.insert(0, f"released photographs: {len(photos)} (campus {n_c}, forest {n_f}); trees: {len(trees)}")
    if src_root:
        todo = [p for p in photos if not p["masked_regions"]]
        left = 0
        for i, p in enumerate(todo):
            dst = os.path.join(out, p["path"])
            if os.path.exists(dst) and os.path.getsize(dst) == int(p["bytes"]):
                continue
            if time.time() - t0 > budget:
                left = sum(1 for q in todo[i:] if not (os.path.exists(os.path.join(out, q["path"]))
                                                     and os.path.getsize(os.path.join(out, q["path"])) == int(q["bytes"])))
                break
            src = os.path.join(src_root, p["source_folder"], p["source_file"])
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst + ".part")
            with open(dst + ".part", "rb") as fh:
                assert hashlib.sha256(fh.read()).hexdigest() == p["sha256"], dst
            os.replace(dst + ".part", dst)
        if left:
            print(f"copying stopped after {budget:.0f} s, {left} photographs left; run again to resume")
            return
        log.append(f"copied and verified: {len(todo)} photographs released as taken")
    open(os.path.join(out, "metadata", "build_log.txt"), "w", encoding="utf-8").write("\n".join(log) + "\n")
    print("\n".join(log))


if __name__ == "__main__":
    main()
