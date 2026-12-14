# -*- coding: utf-8 -*-
"""Mask faces and licence plates in the ParallaxDBH photographs and write the released copies.

For every photograph listed in metadata/privacy_masks.csv the source HEIC is decoded with pillow-heif (HEIF rotation applied),
each listed rectangle is replaced by a smooth, coarse version of itself (reduced to at most 6 cells along its longer side, then
enlarged and Gaussian-blurred), and the result is saved as HEIC (x265, quality 90, preset medium) with the original Exif block. In that block only
the orientation tag is set to 1, because the pixels are stored upright, and an Exif thumbnail, if present, is erased. The
HEIF thumbnail, the auxiliary images (such as the HDR gain map) and the XMP packet of the source file are not carried over.
Photographs without a mask are not touched by this script; the release keeps them byte for byte.

Usage:
    python apply_privacy_masks.py MASKS_CSV PHOTOS_CSV SOURCE_ROOT OUT_DIR RECORD_CSV [--budget SECONDS]
MASKS_CSV columns: file_name, kind, x0, y0, x1, y1 (pixels of the upright full-resolution photograph). PHOTOS_CSV is
metadata/photos.csv (source_folder, source_file, path). The masked photograph is written to OUT_DIR/<path>, and its size, SHA-256
and a key of its rectangles are added to RECORD_CSV (file_name, bytes, sha256, masks_key), which build_release.py reads. A
photograph already written with the same rectangles is skipped, so that a run stopped by --budget can be resumed and a changed
list of rectangles only redoes the photographs it changes. Requires pillow and pillow-heif."""
import csv, hashlib, io, json, os, struct, sys, time
from collections import defaultdict
from multiprocessing import Pool

CELLS = 6


def patch_exif(raw):
    """Exif block with orientation 1 and any IFD1 thumbnail erased; everything else byte for byte"""
    b = bytearray(raw)
    o = 6 if b[:6] == b"Exif\x00\x00" else 0
    bo = "<" if b[o:o + 2] == b"II" else ">"
    u16 = lambda p: struct.unpack(bo + "H", b[o + p:o + p + 2])[0]
    u32 = lambda p: struct.unpack(bo + "I", b[o + p:o + p + 4])[0]
    ifd0 = u32(4)
    n = u16(ifd0)
    for k in range(n):
        e = ifd0 + 2 + 12 * k
        if u16(e) == 0x0112:
            b[o + e + 8:o + e + 12] = struct.pack(bo + "HH", 1, 0)
    nxt = ifd0 + 2 + 12 * n
    ifd1 = u32(nxt)
    if ifd1:
        tags = {}
        for k in range(u16(ifd1)):
            e = ifd1 + 2 + 12 * k
            tags[u16(e)] = u32(e + 8)
        if 0x0201 in tags and 0x0202 in tags:
            s, ln = tags[0x0201], tags[0x0202]
            b[o + s:o + s + ln] = bytes(ln)
        b[o + nxt:o + nxt + 4] = bytes(4)
    return bytes(b)


def mask_region(im, box):
    from PIL import ImageFilter
    x0, y0, x1, y1 = box
    reg = im.crop(box)
    w, h = reg.size
    s = CELLS / max(w, h)
    small = reg.resize((max(1, round(w * s)), max(1, round(h * s))), resample=3)
    big = small.resize((w, h), resample=3).filter(ImageFilter.GaussianBlur(max(w, h) / CELLS / 2))
    im.paste(big, (x0, y0))


def masks_key(boxes):
    return hashlib.sha1(json.dumps(sorted(boxes)).encode()).hexdigest()[:12]


def work(args):
    src, dst, boxes = args
    import pillow_heif
    from PIL import Image
    pillow_heif.register_heif_opener()
    im = Image.open(src)
    exif = im.info.get("exif")
    im = im.convert("RGB")
    W, H = im.size
    for x0, y0, x1, y1 in boxes:
        x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
        if x1 > x0 and y1 > y0:
            mask_region(im, (x0, y0, x1, y1))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    kw = {"quality": 90, "enc_params": {"preset": "medium"}}
    if exif:
        kw["exif"] = patch_exif(exif)
    buf = io.BytesIO()
    im.save(buf, format="HEIF", **kw)
    data = buf.getvalue()
    with open(dst + ".part", "wb") as fh:
        fh.write(data)
    os.replace(dst + ".part", dst)
    return os.path.basename(dst), len(data), hashlib.sha256(data).hexdigest(), masks_key(boxes)


def main():
    a = sys.argv[1:]
    budget = 1e12
    if "--budget" in a:
        k = a.index("--budget"); budget = float(a[k + 1]); del a[k:k + 2]
    masks_csv, photos_csv, root, out, record = a
    t0 = time.time()
    done = {}
    if os.path.exists(record):
        for r in csv.DictReader(open(record, encoding="utf-8")):
            done[r["file_name"]] = r["masks_key"]
    new = not os.path.exists(record)
    rec = open(record, "a", newline="", encoding="utf-8")
    rw = csv.writer(rec)
    if new:
        rw.writerow(["file_name", "bytes", "sha256", "masks_key"])
    per = defaultdict(list)
    for r in csv.DictReader(open(masks_csv, encoding="utf-8")):
        per[r["file_name"]].append(tuple(int(round(float(r[k]))) for k in ("x0", "y0", "x1", "y1")))
    ph = {r["file_name"]: r for r in csv.DictReader(open(photos_csv, encoding="utf-8"))}
    jobs = []
    for fn, boxes in sorted(per.items()):
        r = ph[fn]
        dst = os.path.join(out, r["path"])
        if not (os.path.exists(dst) and done.get(fn) == masks_key(boxes)):
            jobs.append((os.path.join(root, r["source_folder"], r["source_file"]), dst, boxes))
    n = 0
    if jobs:
        with Pool(2) as pool:
            for row in pool.imap_unordered(work, jobs):
                rw.writerow(row); rec.flush()
                n += 1
                if time.time() - t0 > budget:
                    pool.terminate()
                    break
    rec.close()
    left = len(jobs) - n
    print(f"masked {n} photographs this run, {left} left, {time.time() - t0:.0f} s", flush=True)


if __name__ == "__main__":
    main()
