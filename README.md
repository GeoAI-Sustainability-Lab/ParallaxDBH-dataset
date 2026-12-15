# ParallaxDBH dataset: fixed-baseline smartphone stereo photographs of tree stems with tape-measured DBH

[中文說明](README.zh-TW.md)

This dataset contains 3,330 photographs (1,665 pairs) of tree stems taken with a smartphone on a fixed-baseline slide rail: 100 planted trees on the campus of National Chung Hsing University and 55 trees in a natural forest in the upper Dakeng Creek, Taichung, Taiwan. The diameter at breast height (DBH) of every tree was measured with a diameter tape at 1.3 m above the ground. The photographs are the HEIC files of an iPhone 13 with the Exif written by the phone, including the capture time, the GPS position and the accelerometer vector. Faces and licence plates were masked before release (see [Data governance](#data-governance)).

The dataset is an independent, openly licensed resource of the Department of Forestry, National Chung Hsing University, and the [Smart Sustainable New Agriculture Research Center (SMARTer)](https://smarter.nchu.edu.tw/en/index.php), Taichung, Taiwan, released for any research or teaching use rather than as supplementary material of a single study.

At each distance a tree was photographed from the left and the right stop of the rail, 42.0 cm apart. With the stem width *w* and the disparity *d* between the two photographs (both in pixels) and the baseline *B*, the DBH is *D* = *w*·*B*/*d*, without the focal length or the camera-to-stem distance. Among other uses, the data serve fixed-baseline stereo measurement of stem diameter, stem detection and segmentation, target selection among neighbouring trees, monocular and stereo depth estimation, comparisons of scale sources (the baseline, the tape distance with the focal length, monocular depth models), and studies of phone sensors such as GPS and the accelerometer in field measurement.

| Campus tree T082, *Araucaria cunninghamii*, DBH 43.6 cm, distance 250 cm, pair 1 |
|---|
| ![Left and right photographs of campus tree T082 at 250 cm](docs/sample_pair_campus_T082_d250_p1.jpg) |

| Natural forest, C26, DBH 43.2 cm, distance 300 cm, pair 2 |
|---|
| ![Left and right photographs of forest tree C26 at 300 cm](docs/sample_pair_forest_C26_d300_p2.jpg) |

Left, the photograph from the left stop; right, from the right stop. The previews are made from the released photographs, reduced to 1,008 pixels in width; the photographs are 4,032 × 3,024 pixels.

## Overview

| | Campus trees | Natural forest | Total |
|---|---|---|---|
| Site | Campus of National Chung Hsing University, South District, Taichung | Natural forest in the upper Dakeng Creek, Beitun District, Taichung | |
| Trees | 100, 23 species | 55 (development batch 20, second batch 35) | 155 |
| DBH range | 8.7–67.2 cm | 8.1–57.1 cm | |
| Camera-to-stem distances | 100, 150, 200, 250, 300 cm | 300 cm | |
| Pairs per tree and distance | 3 | 3 | |
| Pairs | 1,500 | 165 | 1,665 |
| Photographs | 3,000 | 330 | 3,330 |
| Photographs with masked faces or plates | 2,097 | 4 | 2,101 |
| Capture dates | 2026-09-11 to 09-18; T004 and T005 on 2026-11-08 | Development batch 2026-10-29, second batch 2026-11-03 | |
| File size | 21.9 GB | 1.7 GB | 23.6 GB |

Six of the 3,000 campus photographs are edited copies of another pair of the same set, so 3,324 photographs (1,662 pairs) are independent captures; see [Known issues](#known-issues-and-notes) 1.

## Equipment and procedure

- **Phone**: the rear wide camera of an Apple iPhone 13 (Exif lens model iPhone 13 back dual wide camera 5.1mm f/1.6, 35 mm equivalent focal length 26 mm) at 1× zoom, HEIC, 4,032 × 3,024 pixels. The system version was iOS 26.6.1 for the campus trees and 27.0.1 for the natural forest and for T004 and T005, photographed on 2026-11-08.
- **Rig**: a slide rail on a tripod; the carriage holds a bubble level and a phone clamp, and stops at the two ends of the rail give the left and right positions. The distance between the stops was measured once with a tape, 42.0 cm, and is the baseline *B*.
- **Capture**: the lens 1.3 m above the ground and level, the target stem in the centre of the frame. The left photograph was taken first, then the carriage was moved to the right stop for the second; the two make a pair, and the median interval between them is 2.8 s. Three pairs were taken per tree and distance, all by the same photographer with the same phone.
- **Distance**: the horizontal distance from the centre of the tripod to the bark at 1.3 m above the ground, measured with a tape.
- **DBH**: measured with a diameter tape at 1.3 m above the ground.
- **Phone attitude**: the Apple MakerNote of each photograph records the accelerometer vector. The median absolute roll about the optical axis is 0.44° for the campus trees (96.5% below 1°) and 0.48° for the natural forest (87.0% below 1°).

## Study sites

**Campus trees**: planted trees on the campus of National Chung Hsing University, within about 430 m east–west and 260 m north–south. The species with five or more trees are *Bischofia javanica* (20), *Liquidambar formosana* (14), *Araucaria cunninghamii* (11), *Roystonea regia* (10), *Cassia fistula* (6), *Pistacia chinensis* (6) and *Senna siamea* (5); `metadata/trees.csv` gives the species of every tree.

**Natural forest**: natural forest in the upper Dakeng Creek, where the sample trees stand among neighbouring trees and shrubs. The development batch C01–C20 and the second batch C21–C55 lie at two places of the same valley about 650 m apart, with median GPS altitudes of the photographs of about 485 and 595 m. The species of the forest trees are not given in this version.

The GPS positions were recorded by the phone; the median horizontal error is 14.2 m for the campus trees and 4.8 m for the natural forest, so the tree positions are approximate.

## Getting the data

| Location | Content |
|---|---|
| GitHub (this repository) | Documentation, metadata, scripts and previews |
| Zenodo, [10.5281/zenodo.25232698](https://doi.org/10.5281/zenodo.25232698) | All photographs in HEIC and the same metadata |

The Zenodo record has not been published yet; the photographs will be available there once it is published, and until then the DOI above does not resolve.

The photographs total 23.6 GB, more than a GitHub repository should hold, so they are only on Zenodo, in six zip files:

| File | Content | Photographs | Size |
|---|---|---|---|
| `ParallaxDBH_campus_d100.zip` | Campus trees, 100 cm | 600 | 4.06 GB |
| `ParallaxDBH_campus_d150.zip` | Campus trees, 150 cm | 600 | 4.25 GB |
| `ParallaxDBH_campus_d200.zip` | Campus trees, 200 cm | 600 | 4.45 GB |
| `ParallaxDBH_campus_d250.zip` | Campus trees, 250 cm | 600 | 4.49 GB |
| `ParallaxDBH_campus_d300.zip` | Campus trees, 300 cm | 600 | 4.63 GB |
| `ParallaxDBH_forest_d300.zip` | Natural forest, 300 cm | 330 | 1.74 GB |

The record also holds `ParallaxDBH_repository_v1.0.0.zip`, the content of this repository. Unzipping the six photograph files into the folder of this repository gives the `images/` structure below; `scripts/verify_release.py` then checks the size and SHA-256 of every photograph against `metadata/photos.csv`.

## Folder structure

```
ParallaxDBH-dataset/
├── README.md
├── README.zh-TW.md
├── LICENSE
├── CITATION.cff
├── docs/
│   ├── sample_pair_campus_T082_d250_p1.jpg
│   └── sample_pair_forest_C26_d300_p2.jpg
├── metadata/
│   ├── trees.csv            one row per tree, 155 rows
│   ├── photos.csv           one row per photograph, 3,330 rows
│   ├── privacy_masks.csv    one row per masked rectangle, 7,802 rows
│   ├── forest_id_map.csv    field numbers and dataset numbers of the forest trees
│   └── build_log.txt        log of building the dataset from the source folders
├── scripts/
│   ├── heic_meta.py              reads the Exif of HEIC files and computes SHA-256
│   ├── build_release.py          renames the photographs and writes the metadata
│   ├── apply_privacy_masks.py    masks the rectangles of privacy_masks.csv
│   └── verify_release.py         checks the unzipped photographs
└── images/                  unzipped from the Zenodo files
    ├── campus/
    │   ├── T001/  campus_T001_d100_p1_L.HEIC … campus_T001_d300_p3_R.HEIC (30 photographs)
    │   └── … T100/
    └── forest/
        ├── C01/   forest_C01_d300_p1_L.HEIC … forest_C01_d300_p3_R.HEIC (6 photographs)
        └── … C55/
```

## File names

```
{site}_{tree}_d{distance}_p{pair}_{stop}[_edited].HEIC
```

| Field | Values | Meaning |
|---|---|---|
| site | `campus`, `forest` | Campus trees, natural forest |
| tree | `T001`–`T100`, `C01`–`C55` | Campus trees: T and the tree number of the source folders, three digits; forest trees: C and the dataset number, two digits (`forest_id_map.csv`) |
| distance | `d100`, `d150`, `d200`, `d250`, `d300` | Camera-to-stem distance, cm |
| pair | `p1`, `p2`, `p3` | Pair number of the tree at the distance, from the source folders sample1–sample3 |
| stop | `L`, `R` | Left stop, right stop |
| `_edited` | 6 photographs only | Copy edited (cropped) on the phone; see Known issues 1 |

Examples: `campus_T082_d250_p1_L.HEIC` is the left photograph of pair 1 of campus tree 82 at 250 cm; `forest_C26_d300_p2_R.HEIC` is the right photograph of pair 2 of forest tree C26 at 300 cm.

Apart from the privacy masks, the photographs were only renamed and placed in new folders. The source folder and the iPhone file name of every photograph are in `source_folder` and `source_file` of `photos.csv`; for example, `campus_T082_d250_p1_L.HEIC` was `tree/82_肯氏南洋杉_DBH_43.6/250/sample1/left/IMG_8883.HEIC`. The source folder names hold the species and DBH, which `trees.csv` now gives.

The forest trees were renumbered on 2026-11-04: the development batch C01–C20 kept its numbers, and the 35 trees kept from the second batch became C21–C55. `forest_id_map.csv` maps the field numbers to the dataset numbers.

## Metadata

### trees.csv

| Column | Meaning |
|---|---|
| `tree_id` | Tree number |
| `site` | `campus` or `forest` |
| `batch` | `campus`, `forest_dev` (development batch) or `forest_batch2` (second batch) |
| `species_zh`, `species_sci` | Chinese and scientific names, campus trees only. The scientific names were checked against the Taiwan Catalogue of Life (TaiCOL), the Taiwan Plant Information Integration Query System and Plants of the World Online on 2026-12-08 |
| `dbh_gt_cm` | DBH measured with a diameter tape at 1.3 m above the ground (cm) |
| `n_photos` | Number of photographs: 30 per campus tree, 6 per forest tree |
| `distances_cm` | Camera-to-stem distances (cm) |
| `date_first`, `date_last` | Dates of the first and the last photograph |
| `gps_lat_median`, `gps_lon_median`, `gps_hpe_median_m` | Medians of the GPS latitude and longitude (WGS84) and of the horizontal error (m) over the photographs of the tree |
| `source_folder` | Source folder |

### photos.csv

| Column | Meaning |
|---|---|
| `file_name`, `path` | File name and relative path in the dataset |
| `site`, `tree_id`, `distance_cm`, `pair`, `side` | The fields of the file name |
| `datetime_original`, `utc_offset` | Capture time with milliseconds and time zone, from the Exif |
| `width_px`, `height_px` | Width and height as displayed with the HEIF rotation and crop properties (pixels) |
| `heif_rotation_deg` | HEIF rotation property of the released file: 180° for the photographs released as taken (readers turn them upright), 0° for the masked photographs, which are stored upright |
| `focal_length_mm`, `focal_length_35mm`, `f_number`, `exposure_s`, `iso` | Focal length, 35 mm equivalent focal length, f-number, exposure time (s) and ISO from the Exif |
| `gps_lat`, `gps_lon`, `gps_alt_m`, `gps_hpe_m`, `gps_img_direction_deg` | Latitude and longitude (WGS84), altitude (m), horizontal error (m) and image direction (°) from the Exif |
| `accel_x`, `accel_y`, `accel_z` | Accelerometer vector of the Apple MakerNote (g) |
| `roll_deg` | Roll about the optical axis, atan2(`accel_y`, `accel_x`) (°) |
| `masked_regions` | Number of masked rectangles, 0 for photographs released as taken |
| `bytes`, `sha256` | Size and SHA-256 of the released file |
| `source_folder`, `source_file` | Source folder and iPhone file name |
| `duplicate_of` | For the edited copies, the file name of the photograph copied; empty otherwise |
| `note` | Notes on single photographs |

### privacy_masks.csv

| Column | Meaning |
|---|---|
| `file_name` | Photograph |
| `kind` | `plate` (licence plate) or `face` (face or head) |
| `x0`, `y0`, `x1`, `y1` | Rectangle in pixels of the upright photograph (4,032 × 3,024; 4,032 × 2,268 for the edited copies): left, top, right and bottom, with x1 and y1 exclusive |

### forest_id_map.csv

Field number `field_id`, dataset number `tree_id`, batch, DBH and whether the tree is included. The second batch photographed 41 trees, of which 6 are not included (field numbers C36, C39, C42, C46, C49 and C54); see Known issues 5.

## Data governance

### De-identification

The campus photographs show pedestrians, cyclists and parked vehicles behind the trees. Faces and licence plates were masked in 2,101 photographs (2,097 campus, 4 forest) with 7,802 rectangles: 5,538 licence plates and 2,264 faces or heads.

- **Search**: persons and vehicles were found on copies of every photograph reduced to 1,600 pixels in width with RT-DETR (`PekingU/rtdetr_r18vd_coco_o365`, COCO classes), and faces on the same copies with YuNet (`face_detection_yunet_2023mar`). Every person and vehicle was then cut from the full-resolution photograph. Faces were searched in the person crops with YuNet, and licence plates in the vehicle crops with a YOLO11 licence-plate detector (`morsetechlab/yolov11-license-plate-detection`, small and medium weights), a second time in tiles of the crops enlarged up to three times, to find small, distant plates.
- **Decision**: a rectangle was placed over every plate found with a confidence of at least 0.10 (0.15 in the enlarged tiles) and the shape of a plate, over every face found in a person crop with a score of at least 0.4, and over the top fifth of every person found with a score of at least 0.4 and no face. The six edited copies take the rectangles of the photographs they copy.
- **Review by eye**: faces found only on the reduced copies (373) and persons found with lower scores and at least about 200 pixels high (107) were checked, which kept 10 faces and added 11 rectangles over heads. Rectangles that a monocular depth estimate (Depth Anything V2 Small) placed about as near as the target stem (157) and the rectangles of the forest photographs were checked as well, and 13 that covered neither a face nor a plate were removed. Rectangles over faces or plates partly hidden by a stem were kept and may touch its edge. Random samples of vehicles without a rectangle and of photographs without any rectangle were checked last.
- **Masking**: each rectangle was replaced by a coarse, blurred version of itself, reduced to at most six cells along its longer side, so that its content cannot be recovered (`scripts/apply_privacy_masks.py`). `metadata/privacy_masks.csv` lists every rectangle, so that the masked areas can be left out of an analysis.
- **File changes**: a masked photograph was decoded, masked and saved again as HEIC (x265, quality 90). In 20 masked photographs drawn at random, the pixels outside the rectangles differ from the source by a mean of 0.21 grey levels (0.15–0.31 per photograph). A masked photograph keeps the Exif of the source, including the capture time, GPS position and accelerometer vector, but it is stored upright (HEIF rotation 0°, Exif orientation 1, whereas the other photographs carry a HEIF rotation of 180°) and does not keep the HEIF thumbnail, the HDR gain map or the XMP packet of the source. The 1,229 photographs without a mask are the source files byte for byte.

### Location and time

The Exif keeps the capture time and the GPS position recorded by the phone. They describe where and when the trees were photographed, on a university campus and in a natural forest, and they are part of the data: `photos.csv` and `trees.csv` give them as columns.

### Responsible use

- Do not try to identify persons or vehicles in the photographs, or to recover masked content.
- If you find a face or licence plate that can still be recognised, write to the contact below; it will be masked in the next version, and the change will be listed under [Versions](#versions).
- Give credit as the [license](#license) requires; [Citation](#citation) shows how.

## Usage examples

Install the packages:

```bash
pip install pillow pillow-heif pandas numpy
```

Read a photograph and the metadata:

```python
import pandas as pd
from PIL import Image
import pillow_heif

pillow_heif.register_heif_opener()
im = Image.open("images/campus/T082/campus_T082_d250_p1_L.HEIC")    # turned upright from the HEIF rotation
print(im.size)                                                        # (4032, 3024)

trees = pd.read_csv("metadata/trees.csv").set_index("tree_id")
photos = pd.read_csv("metadata/photos.csv")
print(trees.loc["T082", "species_sci"], trees.loc["T082", "dbh_gt_cm"])  # Araucaria cunninghamii 43.6
```

List the pairs of independent captures, one row per pair with the left and right photograph:

```python
independent = photos[photos["duplicate_of"].isna()]                   # without the 6 edited copies
pairs = independent.pivot_table(index=["tree_id", "distance_cm", "pair"], columns="side",
                                values="path", aggfunc="first")
print(len(pairs))                                                     # 1662
```

Leave the masked rectangles out of an analysis:

```python
import numpy as np

masks = pd.read_csv("metadata/privacy_masks.csv")

def valid_pixels(file_name, width, height):
    """True where the pixels are as taken, False inside a masked rectangle"""
    ok = np.ones((height, width), bool)
    for r in masks[masks["file_name"] == file_name].itertuples():
        ok[r.y0:r.y1, r.x0:r.x1] = False
    return ok

ok = valid_pixels("campus_T082_d250_p1_L.HEIC", *im.size)
```

Turn a stem width and a disparity measured in a pair into DBH with the baseline of the rig:

```python
def dbh_cm(width_px, disparity_px, baseline_cm=42.0):
    """DBH from the stem width w and the disparity d of the stem between the left and right photograph, D = w * B / d"""
    return width_px * baseline_cm / disparity_px
```

Check the unzipped photographs against the metadata:

```bash
python scripts/verify_release.py .                  # all 3,330 photographs
python scripts/verify_release.py . --independent    # without the 6 edited copies
```

## Known issues and notes

1. **Edited copies**: in three sets of the campus trees, one pair is a copy of another pair of the same set, edited (cropped) on the phone to a height of 2,268 pixels at the same width. These three sets thus have only two independent captures: pair 1 of T008 at 300 cm copies pair 2 (IMG_E6538, IMG_E6539), pair 3 of T011 at 200 cm copies pair 2 (IMG_E6616, IMG_E6617), and pair 3 of T019 at 250 cm copies pair 2 (IMG_E6869, IMG_E6870). They are kept as the pairs of the source folders, with `_edited` in the file name and the copied photograph in `duplicate_of`. For independent repeats, leave out the 6 photographs with a non-empty `duplicate_of`.
2. **Pairing of T093 at 250 and 300 cm**: the left and right photographs of pair 1 at these two distances are 28.6 s apart, whereas the other pairs are 3 to 6 s apart. The capture times suggest that the left and right photographs may be shifted by one, so that the pairs at 250 cm would be IMG_9245 with 9246, 9247 with 9248 and 9249 with 9250, the photographs at 300 cm would begin with IMG_9251, and one photograph at 300 cm would be missing. The dataset keeps the pairing of the source folders and marks the 12 photographs concerned in `note`.
3. **Pairs with a long interval**: the left and right photographs of pair 3 of T006 at 300 cm and of pair 1 of C30 are 39.9 and 31.3 s apart; all other pairs are within 20 s. `build_log.txt` lists these pairs; `datetime_original` allows other checks.
4. **Pair numbers and capture order**: the pair numbers follow the source folders sample1–sample3; pair 3 of T011 at 250 cm was taken before pairs 1 and 2.
5. **Photographs not included**: (a) campus trees 4 and 5 were originally two *Chionanthus retusus* photographed in September 2026 in a way that did not follow the capture procedure; on 2026-11-08 two *Nageia nagi* were photographed instead as T004 and T005, and the photographs of the original trees 4 and 5 are not included. (b) The photographs of 6 further trees of the second forest batch were blurry and are not included; `forest_id_map.csv` gives their field numbers. (c) The target positions clicked by hand in the forest photographs are not included in this version.
6. **Duplicate files in the source folders**: the source folder `tree/8_流蘇_DBH_8.7/300/sample1/right/` holds a nested `sample3/` folder with two photographs identical to pair 3 of T011 at 200 cm. They are not independent photographs, are not included and are recorded in `build_log.txt`.

## License

The photographs, metadata and scripts are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); please give credit when you use them.

## Citation

Hsu, Y.-C. (2026). ParallaxDBH dataset: fixed-baseline smartphone stereo photographs of tree stems with tape-measured DBH (Version v1.0.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25232698

`CITATION.cff` holds the same citation data, which GitHub shows under "Cite this repository".

## Author and contact

Yu-Chun Hsu (許鈺群), Department of Forestry, National Chung Hsing University, and Smart Sustainable New Agriculture Research Center (SMARTer), Taichung 402202, Taiwan; bigq@nchu.edu.tw

## Acknowledgements

The photographs were taken and the trees measured by Kar Keat Teoh (張家傑). The dataset was produced with the support of the National Science and Technology Council (NSTC), Taiwan, through the [Smart Sustainable New Agriculture Research Center (SMARTer)](https://smarter.nchu.edu.tw/en/index.php) under Grant NSTC 114-2634-F-005-002 and Grant NSTC 114-2121-M-005-007-MY2.

## Versions

| Version | Date | Notes |
|---|---|---|
| v1.0.0 | 2026-12-14 | First release: 3,330 photographs, metadata and privacy masks |
