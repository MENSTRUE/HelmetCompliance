# Aset Visual

Semua aset di bawah berasal dari **eksekusi nyata** (keluaran Ultralytics/notebook Kaggle V4, atau tangkapan layar aplikasi). Tidak ada grafik atau contoh prediksi yang dibuat secara manual. Hash 23 plot dan 26 contoh cocok dengan `reports/v4/import_inventory.csv` (diperiksa 2026-12-08).

## Inventaris

| Lokasi | Jumlah | Isi | Asal |
|---|---:|---|---|
| `plots/v4/baseline_yolo11n_*` | 7 | `results.png` (kurva training), confusion matrix (+normalized), kurva P/R/F1/PR **selama training** (split val) | Keluaran Ultralytics, langkah 08 |
| `plots/v4/validation_*` | 6 | Confusion matrix dan kurva pada split **val** dengan `best.pt` | Langkah 09 |
| `plots/v4/heldout_final_*` | 6 | Confusion matrix dan kurva pada split **test** (sekali) | Langkah 10 |
| `plots/v4/source_*.png` | 4 | Pratinjau kotak per kelas asli untuk tiap sumber dataset (nama berkas = hash sumber) | Langkah 04 |
| `examples/v4/*_labels.jpg` / `*_pred.jpg` | 18 | Batch label nyata dan prediksi model untuk baseline-val, validation, held-out | Ultralytics |
| `examples/v4/baseline_yolo11n_train_batch*.jpg`, `*_labels.jpg` | 7 | Batch training (teraugmentasi mosaic) dan ringkasan label | Ultralytics |
| `examples/v4/prepared_sample_boxes.png` | 1 | Contoh kotak pada data siap latih | Langkah 07 |
| `screenshots/Screenshot 2026-12-07 203023.png` | 1 | Antarmuka kosong, "Model ready" | Aplikasi lokal |
| `screenshots/Screenshot 2026-12-07 203310.png` | 1 | Inferensi nyata `helmet_test_026.jpg`, 3 deteksi `helmet`, 149 ms, 960 px | Aplikasi lokal |
| `diagrams/` | 0 | Hanya `.gitkeep`; diagram arsitektur ada di dokumen (Mermaid) | — |

## Catatan penamaan

Berkas `heldout_final_val_batch*_*.jpg` memakai awalan `val_batch` karena penamaan bawaan Ultralytics untuk batch evaluasi; isinya berasal dari split **test** pada run `heldout_final`. Berkas `validation_val_batch*` berasal dari split val.

## Lisensi dan privasi (perlu keputusan sebelum publikasi)

- Sampel dari sumber D: CC BY 4.0 (atribusi pada [dataset_provenance.md](../docs/id/dataset_provenance.md)).
- `plots/v4/source_*.png` memuat sampel dari **empat** sumber; lisensi tiga sumber lain **belum diverifikasi**. Tinjau atau keluarkan sebelum publikasi.
- Citra dapat memuat orang dan pelat kendaraan; tinjauan privasi belum dilakukan.
- Screenshot kedua memakai citra uji `helmet_test_026.jpg` dengan sumber dan hak penggunaan **belum tercatat**.

## Konvensi

Gunakan path relatif pada README. Nama berkas dengan spasi harus ditulis `%20` pada Markdown. Aset baru: simpan dengan nama deskriptif per versi (`v5/`), catat asal dan hash, dan jangan menimpa aset V4.
