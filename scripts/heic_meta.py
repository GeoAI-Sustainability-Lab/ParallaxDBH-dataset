# -*- coding: utf-8 -*-
"""Read the metadata of iPhone HEIC photographs without decoding the image, and list every photograph of the ParallaxDBH source
folders with its size and SHA-256 checksum.

The HEIF container is parsed only as far as the Exif item (ISO/IEC 23008-12 boxes meta, iinf, iloc); the Exif block is read with
Pillow. The Apple MakerNote tag 8 holds the accelerometer vector (gravity in g) recorded at capture time.

Usage:
    python heic_meta.py SOURCE_ROOT OUTPUT_CSV [SUBFOLDER ...] [--range a:b]
SOURCE_ROOT is the folder that holds tree/ and tree_complex300/; the subfolders default to these two. Only Pillow is required."""
import csv, hashlib, os, struct, sys, time
from PIL import Image

FIELDS = ["rel_path", "file_name", "bytes", "sha256", "datetime_original", "offset_time", "subsec", "make", "model", "software",
          "lens_model", "focal_length_mm", "focal_length_35mm", "f_number", "exposure_s", "iso", "width_px", "height_px",
          "heif_rotation_deg", "exif_width_px", "exif_height_px", "orientation", "gps_lat", "gps_lon", "gps_alt_m", "gps_hpe_m", "gps_img_direction_deg", "accel_x", "accel_y", "accel_z",
          "parse_error"]


def boxes(buf, start, end):
    """(type, payload start, payload end) of the boxes in buf[start:end]"""
    pos = start
    while pos + 8 <= end:
        size, typ = struct.unpack(">I4s", buf[pos:pos + 8])
        hlen = 8
        if size == 1:
            size = struct.unpack(">Q", buf[pos + 8:pos + 16])[0]
            hlen = 16
        elif size == 0:
            size = end - pos
        if size < hlen:
            break
        yield typ.decode("latin-1"), pos + hlen, pos + size
        pos += size


def exif_block(buf):
    """bytes of the Exif payload starting at the TIFF header, or None"""
    meta = next(((s, e) for t, s, e in boxes(buf, 0, len(buf)) if t == "meta"), None)
    if meta is None:
        return None
    ms, me = meta[0] + 4, meta[1]                          # FullBox: version and flags
    kids = {t: (s, e) for t, s, e in boxes(buf, ms, me)}
    if "iinf" not in kids or "iloc" not in kids:
        return None
    # item types (iinf / infe version 2 or 3)
    s, e = kids["iinf"]
    ver = buf[s]
    off = s + 4
    if ver == 0:
        n = struct.unpack(">H", buf[off:off + 2])[0]; off += 2
    else:
        n = struct.unpack(">I", buf[off:off + 4])[0]; off += 4
    exif_ids = []
    for t, ps, pe in boxes(buf, off, e):
        if t != "infe":
            continue
        v = buf[ps]
        if v < 2:
            continue
        if v == 2:
            iid = struct.unpack(">H", buf[ps + 4:ps + 6])[0]; p = ps + 6
        else:
            iid = struct.unpack(">I", buf[ps + 4:ps + 8])[0]; p = ps + 8
        if buf[p + 2:p + 6] == b"Exif":
            exif_ids.append(iid)
    if not exif_ids:
        return None
    # item locations (iloc version 0, 1 or 2)
    s, e = kids["iloc"]
    ver = buf[s]
    p = s + 4
    offset_size, length_size = buf[p] >> 4, buf[p] & 15
    base_size = buf[p + 1] >> 4
    index_size = (buf[p + 1] & 15) if ver in (1, 2) else 0
    p += 2
    pos = [p]

    def rd(sz):
        v = int.from_bytes(buf[pos[0]:pos[0] + sz], "big") if sz else 0
        pos[0] += sz
        return v
    n = rd(2) if ver < 2 else rd(4)
    for _ in range(n):
        iid = rd(2) if ver < 2 else rd(4)
        method = rd(2) & 15 if ver in (1, 2) else 0
        rd(2)                                                 # data reference index
        base = rd(base_size)
        exts = []
        for _ in range(rd(2)):
            if index_size:
                rd(index_size)
            eo, el = rd(offset_size), rd(length_size)
            exts.append((base + eo, el))
        if iid == exif_ids[0]:
            if method != 0:
                return None
            data = b"".join(buf[a:a + b] for a, b in exts)
            tiff = struct.unpack(">I", data[:4])[0]
            return data[4 + tiff:]
    return None


def primary_size(buf):
    """(width, height, rotation in degrees) of the primary image as displayed: ispe, then clap (clean aperture), then irot"""
    meta = next(((s, e) for t, s, e in boxes(buf, 0, len(buf)) if t == "meta"), None)
    if meta is None:
        return None
    kids = {t: (s, e) for t, s, e in boxes(buf, meta[0] + 4, meta[1])}
    if "pitm" not in kids or "iprp" not in kids:
        return None
    s, _ = kids["pitm"]
    pid = struct.unpack(">H", buf[s + 4:s + 6])[0] if buf[s] == 0 else struct.unpack(">I", buf[s + 4:s + 8])[0]
    ip = {t: (a, b) for t, a, b in boxes(buf, *kids["iprp"])}
    props = list(boxes(buf, *ip["ipco"]))                   # 1-based property indices
    s, e = ip["ipma"]
    ver, flags = buf[s], int.from_bytes(buf[s + 1:s + 4], "big")
    p = s + 4
    n = struct.unpack(">I", buf[p:p + 4])[0]; p += 4
    assoc = []
    for _ in range(n):
        if ver < 1:
            iid = struct.unpack(">H", buf[p:p + 2])[0]; p += 2
        else:
            iid = struct.unpack(">I", buf[p:p + 4])[0]; p += 4
        k = buf[p]; p += 1
        idx = []
        for _ in range(k):
            if flags & 1:
                idx.append(struct.unpack(">H", buf[p:p + 2])[0] & 0x7FFF); p += 2
            else:
                idx.append(buf[p] & 0x7F); p += 1
        if iid == pid:
            assoc = idx
    w = h = None
    rot = 0
    for i in assoc:
        t, a, b = props[i - 1]
        if t == "ispe":
            w, h = struct.unpack(">II", buf[a + 4:a + 12])
        elif t == "clap":
            v = struct.unpack(">8I", buf[a:a + 32])
            w, h = round(v[0] / v[1]), round(v[2] / v[3])
        elif t == "irot":
            rot = (buf[a] & 3) * 90
    if w is None:
        return None
    if rot in (90, 270):
        w, h = h, w
    return w, h, rot


def apple_accel(mn):
    """accelerometer vector (x, y, z) from an Apple iOS MakerNote, offsets relative to the MakerNote start"""
    if not mn or not mn.startswith(b"Apple iOS"):
        return None
    end = ">" if mn[12:14] == b"MM" else "<"
    n = struct.unpack(end + "H", mn[14:16])[0]
    for i in range(n):
        e = mn[16 + 12 * i:28 + 12 * i]
        tag, typ, cnt = struct.unpack(end + "HHI", e[:8])
        if tag == 8 and typ in (5, 10) and cnt == 3:
            o = struct.unpack(end + "I", e[8:12])[0]
            fmt = end + ("ii" if typ == 10 else "II")
            vals = []
            for k in range(3):
                a, b = struct.unpack(fmt, mn[o + 8 * k:o + 8 * k + 8])
                vals.append(a / b if b else float("nan"))
            return vals
    return None


def num(x):
    try:
        return float(x)
    except Exception:
        return None


def dms(v, ref):
    if not v:
        return None
    d = num(v[0]) + num(v[1]) / 60 + num(v[2]) / 3600
    return -d if ref in ("S", "W") else d


def describe(buf):
    out = {}
    tiff = exif_block(buf)
    if tiff is None:
        out["parse_error"] = "no Exif item"
        return out
    ex = Image.Exif()
    ex.load(tiff)
    ei, gi = ex.get_ifd(0x8769), ex.get_ifd(0x8825)
    out.update(make=ex.get(0x010F), model=ex.get(0x0110), software=ex.get(0x0131), orientation=ex.get(0x0112),
               datetime_original=ei.get(0x9003), offset_time=ei.get(0x9011), subsec=ei.get(0x9291), lens_model=ei.get(0xA434),
               focal_length_mm=num(ei.get(0x920A)), focal_length_35mm=ei.get(0xA405), f_number=num(ei.get(0x829D)),
               exposure_s=num(ei.get(0x829A)), iso=ei.get(0x8827), exif_width_px=ei.get(0xA002), exif_height_px=ei.get(0xA003))
    ps = primary_size(buf)
    if ps:
        out.update(width_px=ps[0], height_px=ps[1], heif_rotation_deg=ps[2])
    if gi:
        out.update(gps_lat=dms(gi.get(2), gi.get(1)), gps_lon=dms(gi.get(4), gi.get(3)), gps_hpe_m=num(gi.get(31)),
                   gps_img_direction_deg=num(gi.get(17)))
        alt = num(gi.get(6))
        if alt is not None:
            out["gps_alt_m"] = -alt if gi.get(5) in (1, b"\x01") else alt
    acc = apple_accel(ei.get(0x927C))
    if acc:
        out.update(accel_x=acc[0], accel_y=acc[1], accel_z=acc[2])
    return out


def main():
    args = sys.argv[1:]
    rng = None
    if "--range" in args:                                  # --range a:b lists files a..b-1 and appends them (for short sessions)
        k = args.index("--range")
        rng = tuple(int(x) for x in args[k + 1].split(":"))
        del args[k:k + 2]
    root, dst = args[0], args[1]
    subs = args[2:] or ["tree", "tree_complex300"]
    files = sorted(os.path.relpath(os.path.join(d, f), root).replace(os.sep, "/")
                   for s in subs for d, _, fs in os.walk(os.path.join(root, s)) for f in fs if f.lower().endswith(".heic"))
    total = len(files)
    if rng:
        files = files[rng[0]:rng[1]]
    t0 = time.time()
    new = not rng or rng[0] == 0
    with open(dst, "w" if new else "a", newline="", encoding="utf-8") as fo:
        w = csv.DictWriter(fo, fieldnames=FIELDS)
        if new:
            w.writeheader()
        for i, rel in enumerate(files, 1):
            buf = open(os.path.join(root, rel), "rb").read()
            row = dict(rel_path=rel, file_name=os.path.basename(rel), bytes=len(buf), sha256=hashlib.sha256(buf).hexdigest())
            try:
                row.update(describe(buf))
            except Exception as err:                       # recorded, not hidden
                row["parse_error"] = f"{type(err).__name__}: {err}"
            w.writerow({k: ("" if row.get(k) is None else row.get(k)) for k in FIELDS})
            if i % 200 == 0 or i == len(files):
                print(f"{i}/{len(files)} files of this run ({total} in all), {time.time() - t0:.0f} s", flush=True)


if __name__ == "__main__":
    main()
