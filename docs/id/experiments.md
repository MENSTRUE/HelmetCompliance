# Eksperimen — HelmetCompliance V4

## Daftar eksperimen

| ID | Konfigurasi | Tujuan | Status | Bukti |
|---|---|---|---|---|
| `baseline_yolo11n` | YOLO11n pretrained, 50 epoch, 640, batch 16, AdamW, seed 42 | Baseline tunggal pra-terdaftar | **Selesai** | `selected_run.json`, `baseline_yolo11n_args.yaml`, `baseline_yolo11n_results.csv` |
| V3 (pendahulu) | Multi-sumber | Dikesampingkan karena preprocessing multi-sumber dan audit tanpa log | Tidak ada artefak V3 di repo | Komentar notebook (sel judul dan bagian *Source-provided test evaluation*) |

Hanya satu model dilatih; tidak ada perbandingan antar-arsitektur, ukuran, atau hyperparameter. Karena itu istilah **champion** pada repo ini berarti *checkpoint terbaik dari satu run*, bukan hasil kompetisi.

## Logika pemilihan champion

1. Latih 50 epoch dan validasi setiap epoch pada split `val`.
2. Ultralytics menyimpan `best.pt` pada epoch dengan fitness validasi tertinggi (menurut `results.csv`: epoch 38).
3. Evaluasi `val` ulang dengan `best.pt` (`validation_metrics.json`).
4. Evaluasi `test` **satu kali** dengan checkpoint yang sama (`heldout_test_metrics.json`).
5. Test tidak dipakai untuk tuning, pemilihan, atau ambang.

`checkpoint_selection.json` mencatat bahwa `models/v4/champion_best.pt` adalah *unique eligible best checkpoint* dari arsip impor (SHA-256 `09e688d2…7560f`); `best.pt` yang sama juga disimpan sebagai `models/v4/original/best.pt` pada saat impor.

## Riwayat training (dari `results.csv`)

| Epoch | mAP50 (val) | mAP50-95 (val) | train box loss | val box loss |
|---:|---:|---:|---:|---:|
| 1 | 0,6653 | 0,3421 | 1,732 | 1,592 |
| 10 | 0,8181 | 0,4940 | 1,354 | 1,329 |
| 20 | 0,8702 | 0,5518 | 1,230 | 1,259 |
| 30 | 0,8791 | 0,5698 | 1,131 | 1,208 |
| **38** | **0,8847** | **0,5809** | 1,066 | 1,180 |
| 50 | 0,8810 | 0,5774 | 0,995 | 1,186 |

Catatan: nilai epoch (mis. mAP50-95 0,58093) sedikit berbeda dari `validation_metrics.json` (0,58227) karena evaluasi ulang dengan `best.pt` memakai prosedur `val` terpisah; keduanya sah tetapi **tidak boleh dicampur dalam satu tabel tanpa label sumber**.

## Interpretasi

- Model sudah konvergen pada resolusi dan data ini; menambah epoch tampaknya tidak memberi keuntungan besar (plateau sejak epoch ≈ 33).
- Gap train–val loss yang melebar setelah epoch 38 sesuai pola mulai overfit ringan; ini **pengamatan** dari kurva, bukan diagnosis terverifikasi.

## Kurva dan visual yang tersedia

![Hasil training](../../assets/plots/v4/baseline_yolo11n_results.png)

*Kurva training/val per epoch.*

![Confusion matrix validasi](../../assets/plots/v4/validation_confusion_matrix.png)

*Confusion matrix validasi (`best.pt`).*

## Eksperimen yang direkomendasikan berikutnya (belum dilakukan)

1. Bandingkan YOLO11s/m dengan seed dan split yang sama (validation saja untuk pemilihan).
2. Uji dedup perceptual dan split berbasis grup/scene.
3. Evaluasi pada data eksternal independen yang tidak pernah dilihat saat pengembangan.
4. Kalibrasi ambang confidence berdasarkan kurva PR/F1 pada validation.
