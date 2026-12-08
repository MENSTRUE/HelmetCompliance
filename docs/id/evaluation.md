# Evaluasi — HelmetCompliance V4

Semua angka bersumber dari artefak asli; tidak ada angka yang dihitung ulang di luar yang dinyatakan.

## 1. Split dan peran

| Split | Citra | Kotak `helmet` | Kotak `no_helmet` | Peran |
|---|---:|---:|---:|---|
| train | 13.259 | 30.872 | 13.925 | Pelatihan |
| val | 998 | 2.375 | 1.302 | Pemilihan checkpoint (epoch terbaik) |
| test | 474 | 1.174 | 605 | Evaluasi akhir satu kali, **split bawaan sumber** |

Split berasal dari pembagian train/valid/test milik penyedia dataset, bukan dari split acak buatan proyek. Karena itu "held-out" di sini berarti *tidak dipakai untuk training dan pemilihan*, **bukan** blind test independen.

## 2. Metrik

| Metrik | Validation | Held-out test |
|---|---:|---:|
| Precision (rata-rata kelas) | 0,8817 | 0,8766 |
| Recall (rata-rata kelas) | 0,8189 | 0,8218 |
| mAP50 | 0,8849 | 0,8876 |
| mAP50-95 | 0,5823 | 0,5804 |
| AP50-95 `helmet` | 0,5809 | 0,5763 |
| AP50-95 `no_helmet` | 0,5836 | 0,5845 |

Sumber: `reports/v4/original/validation_metrics.json` dan `heldout_test_metrics.json`. Definisi: metrik tingkat-objek (kotak), IoU 0,50 untuk mAP50 dan 0,50–0,95 untuk mAP50-95. **Bukan** metrik tingkat-gambar atau tingkat-piksel.

## 3. Confusion matrix held-out (jumlah, dari gambar)

Baca kolom sebagai kelas nyata:

| Prediksi \ Nyata | `helmet` | `no_helmet` | background |
|---|---:|---:|---:|
| `helmet` | 1.100 | 26 | 6.365 |
| `no_helmet` | 11 | 561 | 4.276 |
| background | 63 | 18 | — |

Total nyata: `helmet` 1.100+11+63 = 1.174 dan `no_helmet` 26+561+18 = 605, cocok dengan jumlah kotak test. Nilai ini dibaca dari gambar [`heldout_final_confusion_matrix.png`](../../assets/plots/v4/heldout_final_confusion_matrix.png), bukan dari berkas data mentah.

![Confusion matrix held-out](../../assets/plots/v4/heldout_final_confusion_matrix.png)

![Confusion matrix held-out ternormalisasi](../../assets/plots/v4/heldout_final_confusion_matrix_normalized.png)

**Cara membaca.** Baris *background* paling besar (6.365 dan 4.276) berarti prediksi tanpa objek nyata. Angka sebesar itu khas evaluasi mAP Ultralytics yang memakai ambang confidence sangat rendah (`conf: null` pada args → default; nilai persisnya tidak tercatat eksplisit di artefak). Jangan menyimpulkan bahwa aplikasi pada ambang 0,25 menghasilkan ribuan false positive; **perilaku pada ambang aplikasi belum diukur**.

## 4. Analisis kesalahan (yang dapat didukung bukti)

- Tertukarnya kelas relatif jarang pada matrix: 26 `no_helmet` nyata diprediksi `helmet` dan 11 `helmet` nyata diprediksi `no_helmet`.
- Objek terlewat (false negative terhadap background): 63 `helmet` dan 18 `no_helmet`.
- Prediksi tanpa objek nyata (false positive) ada pada kolom *background* baris `helmet`/`no_helmet`; jumlahnya besar tetapi bergantung pada ambang confidence evaluasi (lihat catatan di atas).
- Tidak ada analisis kesalahan per-citra, per-kondisi (malam, hujan, jarak), atau per-ukuran objek. **Belum dilakukan.**

## 5. Kurva pendukung

![Kurva PR held-out](../../assets/plots/v4/heldout_final_BoxPR_curve.png)

![Kurva F1 held-out](../../assets/plots/v4/heldout_final_BoxF1_curve.png)

*Kurva F1 terhadap confidence dapat dipakai untuk memilih ambang pada validation (belum dilakukan).*

## 6. Pembanding yang valid dan yang tidak

| Perbandingan | Valid? |
|---|---|
| Val vs test pada checkpoint yang sama dan sumber yang sama | Valid sebagai pemeriksaan konsistensi, **bukan bukti generalisasi** |
| Metrik per-epoch `results.csv` vs `validation_metrics.json` | Boleh dibandingkan hanya dengan label sumber (prosedur evaluasi berbeda) |
| Metrik ini vs paper/model lain | **Tidak valid**: split, pembersihan, dan kelas berbeda |
| Metrik test vs performa di lapangan | **Tidak valid**: domain shift tidak diukur |

## 6a. Bukti inferensi aplikasi (bukan akurasi)

- `gpu_runtime_verification.json`: input **sintetis** 640 px, 5 iterasi, rata-rata 31,20 ms, median 17,09 ms, puncak memori GPU 75,65 MiB pada RTX 3050 Ti Laptop (torch 2.10.0+cu126); `accuracy_verified_by_this_test: false`.
- Screenshot aplikasi: satu citra nyata, 3 deteksi `helmet`, 149 ms pada resolusi 960 (perangkat tidak tercatat).

## 7. Batas klaim

Hasil menunjukkan bahwa pada split bawaan sumber D yang telah dibersihkan, YOLO11n mencapai mAP50 ≈ 0,89 dan mAP50-95 ≈ 0,58. Tidak boleh diklaim: akurasi pada data nyata, kepatuhan hukum, kinerja malam hari, kinerja pada negara/kamera lain, atau kalibrasi confidence.
