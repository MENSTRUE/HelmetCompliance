# Metodologi — HelmetCompliance V4

Sumber kebenaran: notebook terjalankan [`helmetcompliance_v4_executed.ipynb`](../../notebooks/v4/helmetcompliance_v4_executed.ipynb) (17 sel; 11 sel kode, semuanya terjalankan, 0 error output — [`notebook_integrity.json`](../../reports/v4/notebook_integrity.json)) dan artefak di `reports/v4/original/`.

## 1. Prinsip desain V4

- **Satu sumber saja** (sumber D). Sumber yang ontologinya berbeda tidak digabung (`APPROVED_SOURCES={SOURCE_D}`).
- **Eksploratori**: `ONTOLOGY_REVIEW_ACK='EXPLORATORY_SINGLE_SOURCE'` menandakan eksekusi atas permintaan pengguna, **bukan** persetujuan visual.
- **Satu model pra-terdaftar**, satu evaluasi test (`FINAL_TEST_ACK='ONE_PREREGISTERED_MODEL'`); langkah 10 menolak berjalan dua kali.
- Pemilihan model hanya berdasarkan validation.

## 2. Alur (sel notebook)

Catatan penomoran: "langkah 01–11" mengikuti judul sel di notebook; "sel N" pada dokumen ini berarti indeks sel 0-based.

| Langkah (indeks sel) | Tahap | Keluaran |
|---|---|---|
| 01 (1) | Setup, seed 42 (`random`, `numpy`, `torch`), pencatatan lingkungan | `environment.json` |
| 02–03 (3–4) | Kontrol (`APPROVED_SOURCES`, acknowledgement) dan penemuan sumber serta nama kelas dari `data.yaml` | `source_audit.json` |
| 04 (5) | Pratinjau kotak per kelas asli (audit ontologi visual) | `assets/plots/v4/source_*.png` |
| 05 (6) | Pemetaan kelas eksplisit dan status persetujuan | `class_mapping_review.json` |
| 06 (8) | Audit citra/label, dedup, quarantine, salin ke `prepared/`, bekukan manifest | `data_quality_report.json`, `split_manifest.json`, `rejected_examples.json` |
| 07 (9) | Tinjau jumlah kelas, pastikan tidak ada kebocoran hash persis, contoh kotak | `prepared_sample_boxes.png` |
| 08 (11) | Training YOLO11n | `selected_run.json`, `baseline_yolo11n_*` |
| 09 (12) | Evaluasi **val** (tanpa test) | `validation_metrics.json` |
| 10 (14) | Evaluasi **test** (sekali, terkunci) | `heldout_test_metrics.json` |
| 11 (15) | Ekspor ONNX + smoke test + manifest + ZIP kecil | `export_verification.json`, `artifact_manifest.json` |

## 3. Pra-pemrosesan dan pembersihan data

Per citra (langkah 06; fungsi `parse_label`, `audit_one`):

1. Label harus ada; label kosong dianggap *negative* nyata.
2. Setiap baris label harus 5 kolom (`wrong_column_count` → ditolak), numerik, hingga, dan kotak dalam batas citra (toleransi 0,001).
3. Kelas sumber dipetakan `{1→0, 2→1}`. Kelas lain (`bike`, `number-plate`) **dibuang dari label**; citra tanpa objek target ditolak (`no_target_objects`), bukan dijadikan background.
4. Citra dibaca dengan `verify()` lalu di-`load()`; EXIF orientasi non-default dikarantina (`nondefault_exif`); hasil sampel EXIF: kosong (`sampled_exif_warnings.json`).
5. SHA-256 per citra. Duplikat persis di dalam split yang sama: satu dipertahankan. Hash sama lintas split: dikeluarkan.
6. **Filename family**: nama berkas tanpa akhiran `.rf.<hash>` Roboflow. Jika satu family muncul di >1 split, **semua** citra family itu dibuang (heuristik; bukan deduplikasi perceptual).
7. Pemeriksaan keselamatan: bila split <20 citra atau salah satu kelas nol, notebook menghentikan eksekusi.

Hasil: lihat tabel pada [README](../../README.md#audit-data-ringkas) dan [dataset_card.md](dataset_card.md).

## 4. Arsitektur dan training

| Parameter | Nilai | Sumber |
|---|---|---|
| Model | YOLO11n, bobot awal `yolo11n.pt` (pretrained) | `baseline_yolo11n_args.yaml` |
| Tugas | detect, 2 kelas (`nc: 2`) | `prepared/data.yaml` dalam notebook |
| Epoch / patience | 50 / 12 (early stopping tidak aktif; 50 epoch selesai) | args + `results.csv` (50 baris) |
| Ukuran / batch | 640 / 16 | args |
| Optimizer / LR | AdamW, `lr0=0.001`, `lrf=0.01`, `cos_lr=true`, warmup 3 epoch | args |
| Augmentasi | bawaan Ultralytics: mosaic 1,0 (dimatikan 10 epoch terakhir), fliplr 0,5, hsv 0,015/0,7/0,4, translate 0,1, scale 0,5, erasing 0,4, auto_augment `randaugment` | args |
| Presisi/determinisme | `amp=true`, `deterministic=true`, `seed=42`, `workers=2` | args |
| Perangkat | 1 GPU (Tesla T4), Python 3.13.16 (tercatat), torch 2.11.0+cu130, ultralytics 8.4.229 | `environment.json` |
| Durasi | 5.251,26 s (≈ 87,5 menit) kumulatif | `results.csv` kolom `time` |

## 5. Pemilihan checkpoint dan evaluasi

- `best.pt` ditentukan Ultralytics dari metrik validasi per epoch (fitness bawaan). Dari `results.csv`, epoch dengan `0,1·mAP50 + 0,9·mAP50-95` tertinggi adalah **38** (mAP50 0,88466; mAP50-95 0,58093). Nomor epoch di dalam berkas checkpoint **belum diverifikasi** karena checkpoint tidak tersedia pada audit.
- Validation: `model.val(split='val')`. Test: `model.val(split='test')`, sekali.
- Metrik: precision/recall rata-rata kelas, mAP50, mAP50-95 (kotak), dan AP50-95 per kelas. Tidak ada metrik tingkat-gambar, tingkat-piksel, atau kalibrasi confidence.

## 6. Ekspor

ONNX (`imgsz=640`, `dynamic=False`, `simplify=False`) diekspor dan di-smoke-test dengan satu citra validasi (`len(prediction)==1`). Ini **bukan** paritas numerik.

## 7. Yang tidak dilakukan

Tidak ada baseline pembanding, pencarian hyperparameter, validasi silang, deduplikasi perceptual, verifikasi manusia atas ontologi, evaluasi eksternal, atau analisis kesalahan per-citra.
