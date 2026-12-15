# ParallaxDBH 資料集：固定基線手機立體照片與胸高直徑實測值

[English](README.md)

本資料集收錄以固定基線手機立體裝置拍攝的樹幹照片 3,330 張（1,665 對），對象為國立中興大學校園樹木 100 棵與臺中市大坑溪上游天然林 55 棵，每棵附直徑捲尺於離地 1.3 m 量測的胸高直徑（diameter at breast height, DBH）。照片為 iPhone 13 拍攝的 HEIC 檔，保留手機寫入的 EXIF，包括拍攝時間、GPS 位置與加速度計向量。公開前已遮蔽人臉與車牌，見[資料治理](#資料治理)。

本資料集是國立中興大學森林學系與[智慧永續新農業研究發展中心（SMARTer）](https://smarter.nchu.edu.tw/)以開放授權公開的獨立資料集，供各種研究與教學使用，不是單一研究的附屬資料。

同一棵樹在同一拍攝距離以滑軌的左右兩個停點各拍一張，兩停點相距 42.0 cm。樹幹在左右照片中的寬度 *w* 與視差 *d*（單位皆為像素）配合基線 *B* 即可換算 DBH，*D* = *w*·*B*/*d*，不需要相機焦距與拍攝距離。資料可用於固定基線立體量測樹幹直徑、樹幹偵測與分割、有鄰近樹木時的目標選取、單目與立體深度估計、比較不同的尺度來源（基線、捲尺距離加焦距、單目深度模型），以及研究 GPS、加速度計等手機感測器在野外量測的表現。

| 校園樹木，T082 肯氏南洋杉，DBH 43.6 cm，拍攝距離 250 cm，第 1 對 |
|---|
| ![校園樹木 T082 在 250 cm 的左右照片](docs/sample_pair_campus_T082_d250_p1.jpg) |

| 天然林，C26，DBH 43.2 cm，拍攝距離 300 cm，第 2 對 |
|---|
| ![天然林 C26 在 300 cm 的左右照片](docs/sample_pair_forest_C26_d300_p2.jpg) |

左為左停點、右為右停點的照片，由公開的照片縮小為寬 1,008 像素以便預覽，照片為 4,032 × 3,024 像素。

## 資料概要

| 項目 | 校園樹木 | 天然林 | 合計 |
|---|---|---|---|
| 地點 | 臺中市南區國立中興大學校園 | 臺中市北屯區大坑溪上游的天然林地 | |
| 樹木 | 100 棵，23 種 | 55 棵（開發批 20 棵、第二批 35 棵） | 155 棵 |
| DBH 範圍 | 8.7–67.2 cm | 8.1–57.1 cm | |
| 拍攝距離 | 100、150、200、250、300 cm | 300 cm | |
| 每棵每個距離 | 3 對 | 3 對 | |
| 照片對 | 1,500 | 165 | 1,665 |
| 照片 | 3,000 | 330 | 3,330 |
| 遮蔽人臉或車牌的照片 | 2,097 | 4 | 2,101 |
| 拍攝日期 | 2026-09-11 至 09-18，T004 與 T005 為 2026-11-08 | 開發批 2026-10-29，第二批 2026-11-03 | |
| 檔案大小 | 21.9 GB | 1.7 GB | 23.6 GB |

校園樹木的 3,000 張中有 6 張是同組另一對照片的編輯副本，獨立拍攝的照片為 3,324 張（1,662 對），見[已知問題](#已知問題與使用注意) 1。

## 拍攝裝置與流程

- **手機**：Apple iPhone 13 的後置廣角相機（EXIF 鏡頭型號 iPhone 13 back dual wide camera 5.1mm f/1.6，35 mm 等效焦距 26 mm），1 倍變焦，HEIC 格式，4,032 × 3,024 像素。系統版本校園樹木為 iOS 26.6.1，天然林與 2026-11-08 拍攝的 T004、T005 為 27.0.1。
- **裝置**：三腳架上架設滑軌，滑座上有水準氣泡與手機夾具，滑軌兩端的限位塊構成左右兩個停點。兩停點的距離以捲尺量測一次，為 42.0 cm，即基線 *B*。
- **拍攝**：鏡頭離地 1.3 m 並保持水平，目標樹幹置於畫面中央。先在左停點拍攝，再將滑座移到右停點拍攝，兩張構成一對，左右照片拍攝間隔的中位數為 2.8 s。同一棵樹在同一距離拍三對，所有照片由同一位拍攝者以同一支手機拍攝。
- **拍攝距離**：離地 1.3 m 處由腳架中心量至樹皮的水平距離，以捲尺量測。
- **DBH**：以直徑捲尺於離地 1.3 m 處量測。
- **手機姿態**：每張照片的 Apple MakerNote 記錄加速度計向量。繞光軸的滾轉角絕對值中位數，校園樹木為 0.44°（96.5% 小於 1°），天然林為 0.48°（87.0% 小於 1°）。

## 研究地點

**校園樹木**：國立中興大學校園內栽植的樹木，分布於東西約 430 m、南北約 260 m 的範圍。株數 5 棵以上的樹種為茄苳 20 棵、楓香 14 棵、肯氏南洋杉 11 棵、大王椰子 10 棵、阿勃勒 6 棵、黃連木 6 棵與鐵刀木 5 棵，各樹種的學名列於 `metadata/trees.csv`。

**天然林**：大坑溪上游的天然林地，樣樹周圍有鄰近樹木與灌叢。開發批 C01–C20 與第二批 C21–C55 位於同一溪谷的兩處，相距約 650 m，照片 GPS 海拔的中位數分別約為 485 與 595 m。天然林樣樹的樹種本版未提供。

照片的 GPS 由手機記錄，水平誤差的中位數校園樹木為 14.2 m、天然林為 4.8 m，樣樹位置只能視為概略位置。

## 取得資料

| 位置 | 內容 |
|---|---|
| GitHub（本儲存庫） | 說明、後設資料、程式與預覽圖 |
| Zenodo，[10.5281/zenodo.25232698](https://doi.org/10.5281/zenodo.25232698) | 全部 HEIC 照片與同一份後設資料 |

Zenodo 紀錄尚未發布，照片將於紀錄發布後提供，在此之前上方的 DOI 無法解析。

照片共 23.6 GB，超過 GitHub 儲存庫建議的大小，因此照片只放在 Zenodo，分為 6 個 zip 檔：

| 檔名 | 內容 | 照片 | 大小 |
|---|---|---|---|
| `ParallaxDBH_campus_d100.zip` | 校園樹木，100 cm | 600 | 4.06 GB |
| `ParallaxDBH_campus_d150.zip` | 校園樹木，150 cm | 600 | 4.25 GB |
| `ParallaxDBH_campus_d200.zip` | 校園樹木，200 cm | 600 | 4.45 GB |
| `ParallaxDBH_campus_d250.zip` | 校園樹木，250 cm | 600 | 4.49 GB |
| `ParallaxDBH_campus_d300.zip` | 校園樹木，300 cm | 600 | 4.63 GB |
| `ParallaxDBH_forest_d300.zip` | 天然林，300 cm | 330 | 1.74 GB |

紀錄中另有 `ParallaxDBH_repository_v1.0.0.zip`，即本儲存庫的內容。6 個照片 zip 檔解壓到本儲存庫的資料夾後，即構成下方的 `images/` 結構，再以 `scripts/verify_release.py` 依 `metadata/photos.csv` 逐張比對大小與 SHA-256。

## 資料夾結構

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
│   ├── trees.csv            每棵樹一列，共 155 列
│   ├── photos.csv           每張照片一列，共 3,330 列
│   ├── privacy_masks.csv    每個遮蔽矩形一列，共 7,802 列
│   ├── forest_id_map.csv    天然林野外編號與資料集編號的對照
│   └── build_log.txt        由原始資料夾建立本資料集的紀錄
├── scripts/
│   ├── heic_meta.py              讀取 HEIC 的 EXIF 並計算 SHA-256
│   ├── build_release.py          依檔名規則改名並產生後設資料
│   ├── apply_privacy_masks.py    依 privacy_masks.csv 遮蔽矩形
│   └── verify_release.py         檢查解壓後的照片
└── images/                  由 Zenodo 的 zip 檔解壓
    ├── campus/
    │   ├── T001/  campus_T001_d100_p1_L.HEIC … campus_T001_d300_p3_R.HEIC（30 張）
    │   └── … T100/
    └── forest/
        ├── C01/   forest_C01_d300_p1_L.HEIC … forest_C01_d300_p3_R.HEIC（6 張）
        └── … C55/
```

## 檔名規則

```
{資料集}_{樹木編號}_d{拍攝距離}_p{對號}_{停點}[_edited].HEIC
```

| 欄位 | 值 | 說明 |
|---|---|---|
| 資料集 | `campus`、`forest` | 校園樹木、天然林 |
| 樹木編號 | `T001`–`T100`、`C01`–`C55` | 校園樹木以 T 加原始資料夾的樹木編號（三位數）；天然林以 C 加資料集編號（兩位數），對照見 `forest_id_map.csv` |
| 拍攝距離 | `d100`、`d150`、`d200`、`d250`、`d300` | 單位 cm |
| 對號 | `p1`、`p2`、`p3` | 同一棵樹在同一距離的第幾對，沿用原始資料夾的 sample1–sample3 |
| 停點 | `L`、`R` | 左停點、右停點 |
| `_edited` | 只出現在 6 張照片 | 手機編輯（裁切）後的副本，見已知問題 1 |

範例：`campus_T082_d250_p1_L.HEIC` 為校園樹木 82 號在 250 cm 第 1 對的左照片，`forest_C26_d300_p2_R.HEIC` 為天然林 C26 在 300 cm 第 2 對的右照片。

除了隱私遮蔽，照片只經過改名與重新歸檔。原始資料夾與 iPhone 檔名記錄在 `photos.csv` 的 `source_folder` 與 `source_file`，例如 `campus_T082_d250_p1_L.HEIC` 對應原始的 `tree/82_肯氏南洋杉_DBH_43.6/250/sample1/left/IMG_8883.HEIC`。原始資料夾名稱含樹種與 DBH，這些資訊改由 `trees.csv` 提供。

天然林於 2026-11-04 重新編號，第一批 C01–C20 不變，第二批保留的 35 棵改為 C21–C55。野外編號與資料集編號的對照列於 `forest_id_map.csv`。

## 後設資料欄位

### trees.csv

| 欄位 | 說明 |
|---|---|
| `tree_id` | 樹木編號 |
| `site` | `campus` 或 `forest` |
| `batch` | `campus`、`forest_dev`（開發批）或 `forest_batch2`（第二批） |
| `species_zh`、`species_sci` | 中文名與學名，校園樹木才有。學名依臺灣物種名錄（TaiCOL）、台灣植物資訊整合查詢系統與 Plants of the World Online 於 2026-12-08 核對 |
| `dbh_gt_cm` | 直徑捲尺於離地 1.3 m 量測的 DBH（cm） |
| `n_photos` | 照片張數，校園樹木 30 張、天然林 6 張 |
| `distances_cm` | 拍攝距離（cm） |
| `date_first`、`date_last` | 第一張與最後一張照片的拍攝日期 |
| `gps_lat_median`、`gps_lon_median`、`gps_hpe_median_m` | 該樹所有照片 GPS 緯度、經度（WGS84）與水平誤差（m）的中位數 |
| `source_folder` | 原始資料夾 |

### photos.csv

| 欄位 | 說明 |
|---|---|
| `file_name`、`path` | 檔名與在資料集中的相對路徑 |
| `site`、`tree_id`、`distance_cm`、`pair`、`side` | 與檔名的各欄相同 |
| `datetime_original`、`utc_offset` | 拍攝時間（含毫秒）與時區，取自 EXIF |
| `width_px`、`height_px` | 依 HEIF 的旋轉與裁切屬性顯示時的寬與高（像素） |
| `heif_rotation_deg` | 公開檔案的 HEIF 旋轉屬性。照原樣公開的照片為 180°，一般的讀取軟體會自動轉正；有遮蔽的照片以轉正後的方向儲存，為 0° |
| `focal_length_mm`、`focal_length_35mm`、`f_number`、`exposure_s`、`iso` | EXIF 的焦距、35 mm 等效焦距、光圈值、曝光時間（s）與 ISO |
| `gps_lat`、`gps_lon`、`gps_alt_m`、`gps_hpe_m`、`gps_img_direction_deg` | EXIF 的緯度、經度（WGS84）、海拔（m）、水平誤差（m）與拍攝方向（°） |
| `accel_x`、`accel_y`、`accel_z` | Apple MakerNote 的加速度計向量（單位為 g） |
| `roll_deg` | 繞光軸的滾轉角，atan2(`accel_y`, `accel_x`)（°） |
| `masked_regions` | 遮蔽矩形的個數，照原樣公開的照片為 0 |
| `bytes`、`sha256` | 公開檔案的大小與 SHA-256 |
| `source_folder`、`source_file` | 原始資料夾與 iPhone 檔名 |
| `duplicate_of` | 編輯副本所複製的原始照片檔名，其他照片為空白 |
| `note` | 個別照片的注意事項（英文） |

### privacy_masks.csv

| 欄位 | 說明 |
|---|---|
| `file_name` | 照片檔名 |
| `kind` | `plate`（車牌）或 `face`（人臉或頭部） |
| `x0`、`y0`、`x1`、`y1` | 矩形在轉正後照片（4,032 × 3,024，編輯副本為 4,032 × 2,268）的像素座標，依序為左、上、右、下，x1 與 y1 不含 |

### forest_id_map.csv

天然林的野外編號 `field_id`、資料集編號 `tree_id`、批次、DBH 與是否收錄。第二批原拍 41 棵，6 棵未收錄（野外編號 C36、C39、C42、C46、C49、C54），原因見已知問題 5。

## 資料治理

### 去識別

校園照片的背景拍到行人、騎車的人與停放的車輛。公開前遮蔽了 2,101 張照片中的人臉與車牌（校園 2,097 張、天然林 4 張），共 7,802 個矩形，其中車牌 5,538 個、人臉或頭部 2,264 個。

- **搜尋**：每張照片先縮為寬 1,600 像素的副本，以 RT-DETR（`PekingU/rtdetr_r18vd_coco_o365`，COCO 類別）找出人與車輛，並以 YuNet（`face_detection_yunet_2023mar`）找人臉；再從全解析度照片切出每個人與每輛車，在人的切圖中以 YuNet 找人臉，在車輛的切圖中以 YOLO11 車牌偵測模型（`morsetechlab/yolov11-license-plate-detection`，small 與 medium 兩組權重）找車牌，並將切圖放大至多 3 倍、分塊再找一次，以找出遠處的小車牌。
- **判定**：信心值至少 0.10（放大分塊至少 0.15）且形狀符合車牌的偵測框、人的切圖中分數至少 0.4 的人臉，皆加上遮蔽矩形；分數至少 0.4 但找不到人臉的人，遮蔽其外框的上方五分之一。6 張編輯副本沿用所複製照片的矩形。
- **人工檢視**：只在縮小副本上找到的人臉（373 個）與分數較低、高度約 200 像素以上的人（107 個）逐一檢視，保留人臉 10 個、另加頭部矩形 11 個。單目深度估計（Depth Anything V2 Small）判斷與目標樹幹約同樣近的矩形（157 個）及天然林照片的矩形也逐一檢視，移除 13 個既非人臉也非車牌的矩形；部分被樹幹遮住的人臉或車牌保留其矩形，可能碰到樹幹邊緣。最後抽查沒有矩形的車輛與完全沒有矩形的照片。
- **遮蔽方式**：每個矩形縮成長邊最多 6 格的粗略版本再放大並高斯模糊，原內容無法還原（`scripts/apply_privacy_masks.py`）。`metadata/privacy_masks.csv` 以轉正後照片的像素座標列出每個矩形，分析時可據此排除這些區域。
- **檔案的變動**：有遮蔽的照片經解碼、遮蔽後重新存為 HEIC（x265，品質 90）。隨機抽 20 張有遮蔽的照片，矩形以外的像素與原檔平均相差 0.21 個灰階（各張 0.15–0.31）。檔案保留原檔的 EXIF，包括拍攝時間、GPS 與加速度計向量，但以轉正後的方向儲存（HEIF 旋轉 0°、EXIF 方向 1，其餘照片的 HEIF 旋轉為 180°），並且不含原檔的 HEIF 縮圖、HDR 增益圖與 XMP。沒有遮蔽的 1,229 張照片與原檔逐位元組相同。

### 位置與時間

EXIF 保留手機記錄的拍攝時間與 GPS 位置，描述樹木在大學校園與天然林中拍攝的地點與時間，屬於資料的一部分，`photos.csv` 與 `trees.csv` 也以欄位提供。

### 使用規範

- 請勿嘗試辨識照片中的人或車輛，或還原遮蔽的內容。
- 若發現仍可辨識的人臉或車牌，請來信告知，下一版會補上遮蔽，並記錄於[版本](#版本)。
- 使用時請依[授權](#授權)註明出處，引用方式見[引用](#引用)。

## 使用範例

安裝套件：

```bash
pip install pillow pillow-heif pandas numpy
```

讀取照片與後設資料：

```python
import pandas as pd
from PIL import Image
import pillow_heif

pillow_heif.register_heif_opener()
im = Image.open("images/campus/T082/campus_T082_d250_p1_L.HEIC")    # 依 HEIF 的旋轉屬性轉正
print(im.size)                                                        # (4032, 3024)

trees = pd.read_csv("metadata/trees.csv").set_index("tree_id")
photos = pd.read_csv("metadata/photos.csv")
print(trees.loc["T082", "species_sci"], trees.loc["T082", "dbh_gt_cm"])  # Araucaria cunninghamii 43.6
```

列出獨立拍攝的照片對，每列一對，L 與 R 兩欄：

```python
independent = photos[photos["duplicate_of"].isna()]                   # 去掉 6 張編輯副本
pairs = independent.pivot_table(index=["tree_id", "distance_cm", "pair"], columns="side",
                                values="path", aggfunc="first")
print(len(pairs))                                                     # 1662
```

分析時排除遮蔽的矩形：

```python
import numpy as np

masks = pd.read_csv("metadata/privacy_masks.csv")

def valid_pixels(file_name, width, height):
    """照原樣的像素為 True，遮蔽矩形內為 False"""
    ok = np.ones((height, width), bool)
    for r in masks[masks["file_name"] == file_name].itertuples():
        ok[r.y0:r.y1, r.x0:r.x1] = False
    return ok

ok = valid_pixels("campus_T082_d250_p1_L.HEIC", *im.size)
```

以裝置的基線，由一對照片量得的樹幹寬度與視差換算 DBH：

```python
def dbh_cm(width_px, disparity_px, baseline_cm=42.0):
    """樹幹寬度 w 與左右照片間的視差 d 換算 DBH，D = w * B / d"""
    return width_px * baseline_cm / disparity_px
```

依後設資料檢查解壓後的照片：

```bash
python scripts/verify_release.py .                  # 全部 3,330 張
python scripts/verify_release.py . --independent    # 不含 6 張編輯副本
```

## 已知問題與使用注意

1. **編輯副本**：校園樹木有 3 組的其中一對是同組另一對照片經 iPhone 編輯裁切後的副本，畫面高 2,268 像素，寬度不變。這 3 組實際只有兩次獨立拍攝：T008 在 300 cm 的第 1 對複製第 2 對（IMG_E6538、IMG_E6539），T011 在 200 cm 的第 3 對複製第 2 對（IMG_E6616、IMG_E6617），T019 在 250 cm 的第 3 對複製第 2 對（IMG_E6869、IMG_E6870）。本資料集依原始資料夾保留為該組的一對，檔名加上 `_edited`，`duplicate_of` 欄寫出所複製的原始照片。需要獨立重複拍攝時，請排除 `duplicate_of` 不為空白的 6 張。
2. **T093 在 250 與 300 cm 的配對**：這兩個距離的第 1 對左右照片相隔 28.6 s，其餘各對相隔 3 至 6 s。依拍攝時間，左右照片可能錯開了一張，即 250 cm 應為 IMG_9245 與 9246、9247 與 9248、9249 與 9250 三對，300 cm 由 IMG_9251 起，而 300 cm 少一張。本資料集維持原始資料夾的配對，受影響的 12 張在 `note` 欄註明。
3. **拍攝間隔較長的對**：T006 在 300 cm 的第 3 對與 C30 的第 1 對，左右照片相隔 39.9 與 31.3 s，其餘的對都在 20 s 以內。`build_log.txt` 列出這些對，使用時可依 `datetime_original` 自行檢查。
4. **對號與拍攝順序**：對號沿用原始資料夾的 sample1–sample3，T011 在 250 cm 的第 3 對比第 1、2 對早拍。
5. **未收錄的照片**：(a) 校園樹木原 4、5 號為 2026 年 9 月拍攝的兩棵流蘇，拍攝方式不符拍攝程序，2026-11-08 改拍兩棵竹柏作為 T004 與 T005，原 4、5 號的照片未收錄。(b) 天然林第二批另有 6 棵樹的照片模糊，未收錄，野外編號見 `forest_id_map.csv`。(c) 天然林照片中由人工點選的目標位置，本版未收錄。
6. **原始資料夾中的重複檔**：原始資料夾 `tree/8_流蘇_DBH_8.7/300/sample1/right/` 內另有一個巢狀的 `sample3/` 資料夾，存放與 T011 在 200 cm 第 3 對完全相同的兩張照片，不是獨立的照片，本資料集未收錄，記錄於 `build_log.txt`。

## 授權

照片、後設資料與程式以 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 授權，使用時請註明出處。

## 引用

Hsu, Y.-C. (2026). ParallaxDBH dataset: fixed-baseline smartphone stereo photographs of tree stems with tape-measured DBH (Version v1.0.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25232698

`CITATION.cff` 為同一份引用資料，GitHub 的「Cite this repository」即依此顯示。

## 作者與聯絡

許鈺群（Yu-Chun Hsu），國立中興大學森林學系、智慧永續新農業研究發展中心（SMARTer），臺中 402202；bigq@nchu.edu.tw

## 致謝

照片由張家傑（Kar Keat Teoh）拍攝，樹木亦由其量測。本資料集由國家科學及技術委員會經由[智慧永續新農業研究發展中心（SMARTer）](https://smarter.nchu.edu.tw/)支持，計畫編號 NSTC 114-2634-F-005-002 與 NSTC 114-2121-M-005-007-MY2。

## 版本

| 版本 | 日期 | 說明 |
|---|---|---|
| v1.0.0 | 2026-12-14 | 第一版：3,330 張照片、後設資料與隱私遮蔽 |
