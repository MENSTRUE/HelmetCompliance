# Provenance Dataset — HelmetCompliance V4

> Status bukti: URL tercatat dari discovery sebelumnya (`reports/v4/dataset_provenance.json` menyatakan `external_url_verification: false`, `license_verification: false`). Audit dokumentasi 2026-12-08 memverifikasi **sebagian** secara daring; sisanya ditandai **Belum diverifikasi**.

## 1. Sumber yang benar-benar dipakai pada V4

| Bidang | Nilai | Status |
|---|---|---|
| Kode sumber di notebook | `SOURCE_D` = `day-51-helmet/d_59781e076d6c69cafa` | Terverifikasi (notebook, langkah 02) |
| Nama | Helmet and Number Plate Detection for Motorbike Safety | Terverifikasi |
| Versi | 3 (`dataset/3`) | Dari `dataset_provenance.json`; tidak diverifikasi daring |
| Penyedia / penulis | Roboflow Universe — *HELMET AND NUMBER PLATE DETECTION PROJECT* | Terverifikasi (halaman proyek) |
| URL proyek | <https://universe.roboflow.com/helmet-and-number-plate-detection-project/helmet-and-number-plate-detection-for-motorbike-safety-iityz> | Terverifikasi dapat dibuka |
| URL versi | <https://universe.roboflow.com/helmet-and-number-plate-detection-project/helmet-and-number-plate-detection-for-motorbike-safety-iityz/dataset/3> | Tercatat; **belum diverifikasi** |
| Lisensi | **CC BY 4.0** (halaman proyek) | Terverifikasi dari salinan halaman; tanggal retrieval salinan tidak diketahui |
| Atribusi minimum | "Helmet and Number Plate Detection for Motorbike Safety Dataset", HELMET AND NUMBER PLATE DETECTION PROJECT, Roboflow Universe, 2024 | Dari BibTeX halaman proyek |
| Format | YOLOv8 (gambar + label `.txt`), split bawaan `train/valid/test` | Terverifikasi (`README.dataset.txt`/`data.yaml` terlihat di isi ZIP lokal) |
| Kelas sumber | `bike`(0), `helmet`(1), `no-helmet`(2), `number-plate`(3) | Terverifikasi (`source_audit.json`) |
| Jumlah citra mentah | train 17.742 · val 1.690 · test 855 = **20.287** | Terverifikasi (`source_audit.json`) |
| Klaim penyedia | "20.000 citra" (halaman proyek) | Konsisten dengan 20.287; klaim penyedia, bukan bukti kualitas |
| Tanggal akses | **Belum diverifikasi** (tidak tercatat di artefak) | — |

**Cara memperoleh ulang:** buka halaman proyek → pilih versi 3 → *Download Dataset* → format *YOLOv8* (memerlukan akun Roboflow). Jangan mengandalkan tautan unduhan langsung.

## 2. Sumber lain yang ditemukan tetapi tidak dipakai

Pemetaan folder `d_...` ke nama sumber di bawah **disimpulkan** dari nama kelas dan ukuran berkas pada audit lokal; belum diverifikasi.

| Kode | Folder dataset Kaggle | Nama (dugaan) | Versi | URL (tercatat, belum diverifikasi) | Citra train/val/test | Kelas | Status V4 |
|---|---|---|---|---|---|---|---|
| A | `Motorcycle Riders.v1-v1.yolov8__unzipped` | Motorcycle Riders | 1 | <https://universe.roboflow.com/object-detection-bf2ne/motorcycle-riders/dataset/1> | 2.193 / 175 / 100 | Full-Faced-Helmet, Half-Faced-Helmet, Invalid-Helmet, Motorcycle-Rider, Not-Wearing-Helmet | `NOT_APPROVED` |
| B | `d_17453e5c60ac577a97` | Motorcycle Riders and Helmets | 15 | <https://universe.roboflow.com/mapua-ljzew/motorcycle-riders-and-helmets/dataset/15> | 381 / 36 / 18 | Full-Faced, Half-Faced, Invalid, Rider, not-wearing-helmet | `NOT_APPROVED` |
| C | `d_1926990307db6d3173` | Helmet and No Helmet Rider Detection | 1 | <https://universe.roboflow.com/heenas-workspace/helmet-and-no-helmet-rider-detection-a8ath/dataset/1> | 1.070 / 309 / 154 | With Helmet, Without Helmet, licence | `NOT_APPROVED` |
| D | `d_59781e076d6c69cafa` | Helmet and Number Plate Detection… | 3 | (lihat bagian 1) | 17.742 / 1.690 / 855 | bike, helmet, no-helmet, number-plate | **`SELECTED_EXPLORATORY`** |

Lisensi sumber A, B, C: **Belum diverifikasi**. Pencarian daring saat audit menemukan proyek dengan judul serupa pada workspace berbeda (mis. judul "Helmet and no helmet rider detection" oleh workspace lain), sehingga URL sumber C pada catatan lama **perlu dicek langsung di Roboflow** sebelum dikutip. Karena tidak dipakai untuk training V4, risiko lisensinya terbatas pada citra contoh yang ikut tersimpan di `assets/plots/v4/source_*.png` (lihat [assets/README.md](../../assets/README.md)).

Alasan tidak dipakai: ontologi anotasi tidak sama (mis. `Invalid helmet`, `Rider`, `licence`) dan tidak ada persetujuan visual manusia (`class_mapping_review.json`).

## 3. Snapshot kerja (Kaggle) dan lokasi lokal

| Lokasi | Nilai | Status |
|---|---|---|
| Kaggle dataset | <https://www.kaggle.com/datasets/wafabila/day-51-dataset> (mount: `/kaggle/input/datasets/wafabila/day-51-dataset`) | Dipakai notebook; **akses publik belum diperiksa** |
| Paket lokal (Kaggle-ready) | `D:\porto\100 day\Dataset_Audit_Day51_60\Day51_60_ONE_ZIP_PER_DAY\Day51_KAGGLE_FLAT.zip` (1.373,1 MB) dan `Day51_KAGGLE_SHORTPATH.zip` (1.365,48 MB) | Dari output PowerShell pengguna; status `PACKAGE_CRC_PASS`, 4 berkas, 1,34 GB total (`Day51_60_PACKAGE_SUMMARY.csv`, `Day51_60_DAY_SUMMARY.csv`) |
| Arsip sumber asli | Kemungkinan `D:\porto\100 day\Environment_Datasets\Day51_60_Source_Archives\` | **Belum diverifikasi** untuk Day 51 |
| Backup kedua (perangkat/layanan berbeda) | — | **UNKNOWN: belum tercatat** |
| SHA-256 paket dataset | — | **Belum dihitung** |

Notebook mencari data di `…/day-51-dataset/day-51-helmet/<folder>`; layout `d_<hash>` sesuai paket `SHORTPATH` (dugaan; belum diverifikasi apakah Kaggle dataset dibuat dari `FLAT` atau `SHORTPATH`).

Hitung checksum (PowerShell):

```powershell
Get-FileHash -LiteralPath 'D:\porto\100 day\Dataset_Audit_Day51_60\Day51_60_ONE_ZIP_PER_DAY\Day51_KAGGLE_SHORTPATH.zip' -Algorithm SHA256
```

## 4. Redistribusi

Repo ini **tidak** menyertakan dataset mentah (`.gitignore`: `datasets/`, `data/`, `*.zip`). CC BY 4.0 mengizinkan penggunaan dengan atribusi, tetapi gambar contoh dan `split_manifest.json` (memuat path Kaggle dan hash) tetap perlu ditinjau sebelum publikasi. Status privasi: citra lalu lintas dapat memuat wajah dan pelat nomor; tinjauan privasi **belum dilakukan**.

## 5. Daftar periksa pemulihan dataset

1. Cek disk lokal (path di atas) dan hitung SHA-256.
2. Cek backup kedua (belum ada, lihat [pemulihan](pemulihan_dan_backup.md)).
3. Cek Kaggle dataset `wafabila/day-51-dataset`.
4. Unduh ulang dari Roboflow versi 3, YOLOv8.
5. Validasi: jumlah citra mentah harus 17.742 / 1.690 / 855 dan kelas `['bike','helmet','no-helmet','number-plate']`.
