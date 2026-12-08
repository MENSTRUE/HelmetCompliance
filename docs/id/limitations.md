# Keterbatasan, Risiko, dan Batas Klaim

## 1. Data dan label

| # | Keterbatasan | Dampak | Bukti |
|---|---|---|---|
| L1 | Ontologi anotasi `helmet`/`no_helmet` belum diverifikasi manusia | Label ambigu dapat membatasi validitas metrik | `ontology_human_verified: false` |
| L2 | Tidak ada deduplikasi perceptual; hanya SHA-256 dan heuristik nama berkas | Near-duplicate/scene yang sama di train dan test mungkin menggelembungkan metrik | `perceptual_duplicate_audit: false`, catatan `heldout_test_metrics.json` |
| L3 | 4.619 citra (≈23% dari 19.779 yang lolos validasi awal) dibuang karena *filename family* lintas split | Test menyusut dari 855 menjadi 474 akibat seluruh tahap pembersihan (kontribusi per split tidak dipecah di laporan); komposisi split bergeser | `data_quality_report.json` |
| L4 | Kelas tidak seimbang (≈2,2:1 pada train) | Metrik per-kelas dapat berbeda; ambang perlu dikalibrasi | `class_counts` |
| L5 | Satu sumber/domain; tidak ada karakterisasi kamera, lokasi, waktu | Domain shift tidak terukur | — |
| L6 | Pratinjau V3 mengambil sampel dari semua split | Test tidak dapat disebut blind | Notebook (bagian *Source-provided test evaluation*) |
| L7 | Kotak `bike` dan `number-plate` dibuang | Model tidak dilatih mengasosiasikan helm dengan pengendara/kendaraan | `class_mapping_review.json` |

## 2. Model dan evaluasi

- Satu baseline tanpa pembanding; "champion" hanya checkpoint terbaik dari satu run.
- mAP50-95 ≈ 0,58 → ketepatan lokalisasi moderat.
- Confidence tidak terkalibrasi; ambang 0,25/0,45 default belum dioptimalkan.
- Resolusi 320 dan 960 tersedia di API tetapi tidak dievaluasi.
- Tidak ada evaluasi eksternal, per-kondisi, atau uji ketahanan.
- Paritas ONNX dan servis ONNX: belum ada.
- Metrik pada ambang aplikasi (precision/recall pada confidence 0,25) belum dihitung.

## 3. Aplikasi dan operasional

- Hanya lokal, tanpa autentikasi, tanpa rate limiting, tanpa batas body di tingkat proxy; inferensi serial (satu `Lock`).
- Parser multipart dapat memakai berkas sementara; klaim "no image persistence" pada footer UI berarti *tidak disimpan sengaja oleh kode aplikasi*.
- Konfigurasi sebagian hard-coded (lihat [architecture.md](architecture.md#4-konfigurasi-yang-benar-benar-terhubung)).
- Dependensi tidak dibekukan (`>=`).
- Tes backend memakai mock; tidak ada test integrasi dengan model, tidak ada test frontend.
- `scripts/fullstack_v1_notes.md` menyebut "CPU inference only", sedangkan kode memilih CUDA otomatis jika tersedia (`HELMET_DEVICE=auto`); smoke GPU tercatat hanya untuk model, bukan backend (`backend_gpu_verified_by_this_test: false`).

## 4. Hukum, lisensi, privasi

- **Lisensi proyek belum dipilih** (`LICENSE`). Ultralytics menyatakan model YOLO yang dilatih berlisensi **AGPL-3.0 secara default** (halaman lisensi Ultralytics), atau memerlukan Enterprise License untuk penggunaan tanpa membuka seluruh proyek. Keputusan lisensi ada pada pemilik repo; belum diputuskan.
- Lisensi sumber dataset A, B, C belum diverifikasi; `assets/plots/v4/source_*.png` kemungkinan memuat sampel dari semua sumber.
- Dataset sumber D: CC BY 4.0, atribusi wajib.
- Citra lalu lintas dapat memuat wajah dan pelat nomor. Screenshot dengan citra uji `helmet_test_026.jpg` memuat orang/kendaraan nyata dan **hak penggunaannya belum diverifikasi**.
- Penggunaan untuk menilai pelanggaran individu dapat berdampak hukum; di luar cakupan.

## 5. Batas klaim (ringkas)

| Boleh diklaim | Tidak boleh diklaim |
|---|---|
| Prototipe riset deteksi helm dengan audit data dan metrik pada split bawaan sumber D | Sistem penegakan/kepatuhan hukum |
| Metrik val/test seperti pada [evaluation.md](evaluation.md) dengan catatan batasnya | Akurasi di dunia nyata, generalisasi lintas-domain |
| Aplikasi lokal berfungsi pada mesin pengembang (bukti screenshot + smoke GPU sintetis) | Siap produksi, aman diekspos publik |
| ONNX diekspor dan lulus smoke test | ONNX setara numerik dengan PyTorch |
| Seluruh artefak laporan cocok hash (64/64) | Reproducible 100% |

## 6. Prioritas perbaikan

P0 arsip checkpoint + checksum, lisensi; P1 tes inferensi nyata + lock dependensi, verifikasi ontologi; P2 evaluasi eksternal, dedup perceptual, kalibrasi ambang, konfigurasi via env.
