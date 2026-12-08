# HelmetCompliance

> **Day 51 / 100 Days of Projects** · Status: **prototipe riset + aplikasi lokal (belum production)** · Audit dokumentasi: 2026-12-08 pada commit `7b19630` (branch `main`)

Deteksi objek `helmet` dan `no_helmet` pada citra lalu lintas menggunakan **YOLO11n** yang dilatih pada satu sumber dataset Roboflow yang telah diaudit, lengkap dengan API inferensi FastAPI dan antarmuka React untuk inspeksi citra secara lokal.

> **Batas klaim.** Ini adalah detektor objek eksploratori. Ia **bukan** sistem penegakan hukum lalu lintas dan **bukan** verifikasi kepatuhan hukum. Label `no_helmet` adalah prediksi model, bukan pelanggaran yang terbukti.

## Ringkasan eksekutif

| Hal | Nilai (sumber) |
|---|---|
| Tugas | Object detection, 2 kelas: `helmet` (0), `no_helmet` (1) |
| Model | YOLO11n, fine-tune dari `yolo11n.pt`, 50 epoch, 640 px, batch 16, AdamW, seed 42 ([`baseline_yolo11n_args.yaml`](reports/v4/original/baseline_yolo11n_args.yaml)) |
| Dataset dipakai | 1 dari 4 sumber Roboflow: *Helmet and Number Plate Detection for Motorbike Safety* v3, lisensi CC BY 4.0 ([provenance](docs/id/dataset_provenance.md)) |
| Data akhir setelah audit | 14.731 citra: train 13.259 / val 998 / test 474 ([`data_quality_report.json`](reports/v4/original/data_quality_report.json)) |
| Held-out test (split bawaan sumber, **bukan blind test independen**) | mAP50 **0,8876** · mAP50-95 **0,5804** · Precision 0,8766 · Recall 0,8218 ([`heldout_test_metrics.json`](reports/v4/original/heldout_test_metrics.json)) |
| Aplikasi | Backend FastAPI + frontend React/Vite, **lokal**, tanpa autentikasi |
| Checkpoint | `best.pt` (5.492.890 B) dan `best.onnx` (10.624.999 B) **tidak ada di GitHub**; lihat [pemulihan](docs/id/pemulihan_dan_backup.md) |
| Lisensi proyek | **Belum dipilih** ([`LICENSE`](LICENSE)); Ultralytics YOLO berlisensi AGPL-3.0 secara default ([lihat risiko](docs/id/limitations.md)) |

## Masalah dan tujuan

Pemeriksaan helm secara manual pada koleksi citra lalu lintas sulit diskalakan. Proyek ini menguji apakah detektor objek ringan dapat menandai pengendara bertanda `helmet` dan `no_helmet` pada data publik, **dengan audit data yang jujur** (provenance, kualitas label, duplikasi, kebocoran) sebelum angka apa pun dilaporkan.

Pengguna yang dituju: peneliti/mahasiswa computer vision, pembaca portofolio, dan pengembang yang ingin memahami jalur riset → aplikasi. Bukan untuk operasional penegakan hukum.

**Non-goals:** pengenalan pelat nomor, klasifikasi jenis helm, pelacakan antar-frame, deployment publik, bukti hukum.

## Before – Now – Next

| Fase | Status | Bukti |
|---|---|---|
| **Before** | Penemuan 4 sumber dataset; eksperimen V3 bermasalah pada preprocessing multi-sumber dan audit tanpa log progres | Komentar notebook (sel judul); [`class_mapping_review.json`](reports/v4/original/class_mapping_review.json) |
| **Now** | V4 single-source selesai di Kaggle; artefak diimpor dan 64/64 hash cocok; backend dan frontend ada di repo; test backend lulus (5, memakai mock); build frontend sukses | [`import_summary.json`](reports/v4/import_summary.json); [verifikasi audit](docs/id/audit_klaim.md) |
| **Next** | Pulihkan/arsipkan checkpoint secara terverifikasi; pilih lisensi; uji inferensi nyata pada lingkungan bersih; evaluasi eksternal independen; verifikasi ontologi anotasi | [Roadmap](#roadmap) |

## Status fitur

| Fitur | Status | Bukti |
|---|---|---|
| Notebook V4 terjalankan (17 sel, 11 sel kode, 0 error output) | **Terverifikasi** | [`notebook_integrity.json`](reports/v4/notebook_integrity.json) |
| Audit dataset, quarantine duplikat/leakage berbasis nama berkas | **Terverifikasi** (terbatas, lihat [batas](docs/id/limitations.md)) | [`data_quality_report.json`](reports/v4/original/data_quality_report.json) |
| Evaluasi validation dan held-out (sumber-split) | **Terverifikasi** dari artefak | `validation_metrics.json`, `heldout_test_metrics.json` |
| Ekspor ONNX + smoke test (di Kaggle) | **Terverifikasi** (bukan paritas numerik) | [`export_verification.json`](reports/v4/original/export_verification.json) |
| Smoke test GPU lokal, input sintetis | **Terverifikasi** (bukan akurasi) | [`gpu_runtime_verification.json`](reports/v4/gpu_runtime_verification.json) |
| API `GET /health`, `GET /api/v1/model`, `POST /api/v1/predict` | **Ada; test kontrak lulus (mock)**; inferensi model nyata terbukti hanya lewat screenshot | [`backend/`](backend/README.md), [screenshot](#aplikasi) |
| Frontend: unggah, slider, kotak deteksi, log, ekspor JSON/PNG | **Ada; build lulus**; belum ada test otomatis | [`frontend/`](frontend/README.md) |
| Paritas numerik ONNX vs PyTorch | **Belum diverifikasi** | `checkpoint_selection.json` (`false`) |
| Servis berbasis ONNX | **Tidak diimplementasikan** (server memakai `.pt`) | `backend/app/inference/detector.py` |
| Autentikasi, deployment publik, uji beban | **Tidak ada** | |
| Evaluasi eksternal/blind independen | **Belum dilakukan** | |

## Arsitektur

```mermaid
flowchart LR
  U[Pengguna] --> F[Frontend React/Vite :5173]
  F -- "POST /api/v1/predict (multipart)" --> B[FastAPI :8000]
  B --> V[Validasi citra: JPEG/PNG/WebP, ≤10 MiB, ≤20 MP]
  V --> D[Detector YOLO11n .pt]
  D -. "saat start: cek SHA-256 + urutan kelas" .-> M[(models/v4/champion_best.pt)]
  D --> B --> F
```

Detail: [architecture.md](docs/id/architecture.md).

## Dataset dan provenance

Sumber yang **dipakai** pada V4 (sumber D):

| Item | Nilai |
|---|---|
| Nama | Helmet and Number Plate Detection for Motorbike Safety, **versi 3** |
| Penyedia | Roboflow Universe, penulis: HELMET AND NUMBER PLATE DETECTION PROJECT |
| URL | <https://universe.roboflow.com/helmet-and-number-plate-detection-project/helmet-and-number-plate-detection-for-motorbike-safety-iityz> (halaman proyek dan lisensinya terbaca saat audit; URL versi `/dataset/3` tercatat di [`dataset_provenance.json`](reports/v4/dataset_provenance.json) tetapi **belum sempat diverifikasi langsung**) |
| Lisensi | **CC BY 4.0** menurut halaman proyek (perlu atribusi) |
| Snapshot kerja | <https://www.kaggle.com/datasets/wafabila/day-51-dataset> (akses publik belum diperiksa) |

Tiga sumber lain **ditemukan tetapi tidak dipakai** pada V4 karena semantik anotasi tidak disetujui. URL, versi, dan lisensinya: [dataset_provenance.md](docs/id/dataset_provenance.md) dan [dataset_card.md](docs/id/dataset_card.md).

### Audit data (ringkas)

| Tahap | Jumlah | Sumber |
|---|---:|---|
| Citra mentah sumber D (train 17.742 / val 1.690 / test 855) | 20.287 | `source_audit.json` |
| Ditolak: label ≠ 5 kolom (199) dan tanpa objek target (309) | −508 | `data_quality_report.json` |
| Duplikat persis (SHA-256) dibuang | −429 | idem |
| Citra dengan *filename family* lintas-split dibuang (772 grup) | −4.619 | idem |
| **Data akhir** | **14.731** | train 13.259 / val 998 / test 474 |

Anotasi akhir (jumlah kotak): train 30.872 `helmet` / 13.925 `no_helmet`; val 2.375 / 1.302; test 1.174 / 605. Kelas tidak seimbang (≈2,2 : 1 pada train).

Pemetaan kelas: sumber `helmet`(1)→0, `no-helmet`(2)→1; `bike`(0) dan `number-plate`(3) sengaja **tidak** dipakai sebagai label.

## Metodologi, eksperimen, dan pemilihan champion

Hanya **satu** konfigurasi diuji (baseline YOLO11n, tanpa pembanding), sehingga "champion" berarti *checkpoint `best.pt` dari run tunggal ini*, bukan pemenang kompetisi antar-model. `best.pt` dipilih oleh Ultralytics berdasarkan fitness pada **validation** (epoch 38 dari 50 menurut `results.csv`); test **tidak** dipakai untuk memilih model dan hanya dievaluasi sekali (`FINAL_TEST_ACK='ONE_PREREGISTERED_MODEL'`). Detail: [methodology.md](docs/id/methodology.md), [experiments.md](docs/id/experiments.md).

![Kurva training dan validasi](assets/plots/v4/baseline_yolo11n_results.png)

*Kurva loss dan metrik per epoch (50 epoch, dari `results.csv`). mAP50-95 validasi naik cepat hingga sekitar epoch 20 (0,552), lalu bergerak pada pita sempit 0,573–0,581 sejak epoch 33; puncak 0,5809 di epoch 38. Train box loss terus turun (1,066 → 0,995) sedangkan val box loss stagnan di sekitar 1,18–1,19 setelah epoch 38.*

## Hasil

| Split | Citra | Instans (`helmet` / `no_helmet`) | Precision | Recall | mAP50 | mAP50-95 | AP50-95 `helmet` / `no_helmet` |
|---|---:|---|---:|---:|---:|---:|---|
| Validation (dipakai memilih checkpoint) | 998 | 2.375 / 1.302 | 0,8817 | 0,8189 | 0,8849 | 0,5823 | 0,5809 / 0,5836 |
| Held-out test (split bawaan sumber; bukan blind) | 474 | 1.174 / 605 | 0,8766 | 0,8218 | 0,8876 | 0,5804 | 0,5763 / 0,5845 |

Angka berasal dari [`validation_metrics.json`](reports/v4/original/validation_metrics.json) dan [`heldout_test_metrics.json`](reports/v4/original/heldout_test_metrics.json). Precision/recall adalah rata-rata kelas (`box.mp`/`box.mr` Ultralytics), **bukan** nilai pada ambang confidence 0,25 yang menjadi default aplikasi.

![Confusion matrix held-out](assets/plots/v4/heldout_final_confusion_matrix.png)

*Confusion matrix test (jumlah). Dari 1.174 `helmet` nyata: 1.100 benar, 11 tertukar jadi `no_helmet`, 63 terlewat. Dari 605 `no_helmet` nyata: 561 benar, 26 tertukar jadi `helmet`, 18 terlewat. Baris "background" yang besar (6.365 dan 4.276) berasal dari evaluasi pada ambang confidence sangat rendah, **bukan** perilaku pada ambang aplikasi.*

![Kurva Precision-Recall held-out](assets/plots/v4/heldout_final_BoxPR_curve.png)

*Kurva Precision-Recall pada test per kelas.*

![Contoh prediksi held-out](assets/examples/v4/heldout_final_val_batch0_pred.jpg)

*Contoh batch prediksi nyata dari evaluasi held-out (bandingkan dengan [label](assets/examples/v4/heldout_final_val_batch0_labels.jpg)).*

**Interpretasi.** Selisih metrik validation dan test sangat kecil (mAP50-95 0,5823 vs 0,5804), tetapi ini **tidak membuktikan generalisasi**: test berasal dari sumber yang sama, kebocoran near-duplicate/scene tidak dikecualikan, dan citra test pernah mungkin terlihat pada pratinjau V3. mAP50-95 ≈ 0,58 menunjukkan lokalisasi kotak yang masih moderat.

## Aplikasi

![Antarmuka kosong](assets/screenshots/Screenshot%202026-12-07%20203023.png)

*Detection Studio dalam keadaan awal; indikator "Model ready" tampil.*

![Hasil inferensi pada citra uji](assets/screenshots/Screenshot%202026-12-07%20203310.png)

*Inferensi nyata pada `helmet_test_026.jpg` (resolusi 960, confidence 0,25, IoU 0,50): 3 deteksi `helmet`, 149 ms. Sumber dan hak penggunaan citra uji **belum diverifikasi**; citra memuat orang dan kendaraan nyata.*

Fitur UI yang ada di kode: unggah/seret, slider confidence dan IoU, pilihan 320/640/960 px, overlay kotak, filter kelas, log deteksi, ekspor JSON dan PNG, mode terang/gelap, indikator kesiapan model. Satu screenshot bukan bukti akurasi.

## Struktur repository (aktual)

```text
HelmetCompliance/
├── README.md  AGENTS.md  LICENSE  .gitignore  .env.example
├── notebooks/v4/helmetcompliance_v4_executed.ipynb
├── models/            (hanya README; checkpoint TIDAK ada di Git)
├── reports/v4/        (14 laporan asli di original/ + laporan impor/verifikasi)
├── assets/{plots,examples}/v4/  assets/screenshots/  assets/diagrams/(.gitkeep)
├── backend/app/{main.py,api/routes,core,inference,schemas,services}  backend/tests
├── frontend/src/{pages,services,types,styles}
├── docs/{id,en,registri}
└── scripts/{import_research_v4.py,verify_runtime_v4.py,run_backend.ps1,run_frontend.ps1}
```

## Instalasi dan menjalankan (Windows PowerShell)

Prasyarat: Python 3 (audit memakai 3.12.3 untuk test; versi Kaggle tercatat 3.13.16), Node.js (audit memakai v22) dan npm, serta **berkas checkpoint yang sudah diverifikasi** (lihat bawah).

```powershell
git clone https://github.com/MENSTRUE/HelmetCompliance.git
cd HelmetCompliance

# 1. Pasang checkpoint terverifikasi (lihat docs/id/pemulihan_dan_backup.md)
New-Item -ItemType Directory -Force .\models\v4 | Out-Null
Copy-Item "<LOKASI_BACKUP>\best.pt" .\models\v4\champion_best.pt
(Get-FileHash .\models\v4\champion_best.pt -Algorithm SHA256).Hash.ToLower()
# harus: 09e688d25d9ff7ac85ba85e4f5b06a71b59246cf1cee5779f0463c282b07560f

# 2. Backend
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q          # 5 test (mock), tidak butuh model
cd ..
.\scripts\run_backend.ps1                         # http://127.0.0.1:8000

# 3. Frontend (terminal lain)
cd frontend; npm ci; cd ..
.\scripts\run_frontend.ps1                        # http://127.0.0.1:5173
```

Tanpa checkpoint, `/health` tetap `200` tetapi `model_ready=false` dan `/api/v1/predict` mengembalikan `503`.

## Pemulihan tanpa training ulang

Urutan: disk lokal → backup kedua → output notebook Kaggle (`/kaggle/working/helmet_day51_v4/artifacts/`) → unduh ulang dari sumber → training ulang (opsi terakhir). Checksum, runbook, dan skenario kegagalan: [pemulihan_dan_backup.md](docs/id/pemulihan_dan_backup.md). **Tidak ada tautan unduhan model terverifikasi** saat audit; tidak ada yang dikarang di sini.

## Reproducibility

Jalur A (inferensi) dan B (training ulang di Kaggle, GPU T4): [reproducibility.md](docs/id/reproducibility.md). Status: **belum diuji ulang pada lingkungan bersih**; `deterministic=True` dan seed 42 tidak menjamin hasil identik.

## Keamanan dan privasi

Server hanya mengikat `127.0.0.1`, CORS dibatasi ke `localhost:5173`/`127.0.0.1:5173`, unggahan divalidasi (format, 10 MiB, 20 MP) dan tidak sengaja disimpan, tetapi parser multipart dapat memakai berkas sementara. Tanpa autentikasi. Muat hanya checkpoint tepercaya (`.pt` memakai pickle). Detail: [deployment.md](docs/id/deployment.md).

## Keterbatasan utama

Ontologi anotasi belum diverifikasi manusia; tidak ada deduplikasi perceptual; kebocoran near-duplicate/scene mungkin; test bukan blind independen; satu sumber/domain; kelas tidak seimbang; ONNX belum diuji paritas; aplikasi lokal tanpa uji beban/autentikasi. Lengkap: [limitations.md](docs/id/limitations.md).

## Roadmap

| Prioritas | Pekerjaan | Kriteria selesai (dapat diverifikasi) |
|---|---|---|
| P0 | Arsipkan `best.pt`/`best.onnx` + checksum di backup kedua dan/atau GitHub Release | SHA-256 cocok; entri `REGISTRI_MODEL.csv` terisi |
| P0 | Pilih lisensi proyek (pertimbangkan AGPL-3.0 karena Ultralytics) | `LICENSE` terisi, README sinkron |
| P1 | Tes inferensi nyata pada lingkungan bersih + test integrasi | `pytest` + smoke test dengan model, hasil dicatat |
| P1 | Verifikasi visual ontologi `helmet`/`no_helmet` | Laporan tinjauan manusia di `reports/` |
| P2 | Evaluasi eksternal pada data independen | Metrik terpisah, tidak dicampur dengan test sumber |
| P2 | Paritas ONNX vs PyTorch pada citra nyata (skrip yang ada hanya membandingkan input nol) | Laporan perbandingan pada sampel nyata + `runtime_verification.json` |

## FAQ singkat

- **Mengapa `no_helmet` tidak sama dengan pelanggaran?** Karena label berasal dari anotasi pihak ketiga yang belum diverifikasi manusia dan model tidak menilai konteks hukum.
- **Mengapa checkpoint tidak ada di repo?** `.gitignore` memblokir `*.pt`/`*.onnx`; file asli ada pada arsip lokal/Kaggle. Lihat pemulihan.
- **Apakah hasil 0,8876 mAP50 dapat dipakai sebagai klaim performa umum?** Tidak; lihat batas klaim di atas.

## Troubleshooting

Lihat [troubleshooting.md](docs/id/troubleshooting.md).

## Lisensi dan atribusi

Lisensi proyek belum dipilih. Dataset sumber D: CC BY 4.0 (atribusi wajib: *HELMET AND NUMBER PLATE DETECTION PROJECT, Roboflow Universe*). Lisensi tiga sumber lain **belum diverifikasi**. Ultralytics YOLO: AGPL-3.0 secara default atau Enterprise License. Perangkat lunak pihak ketiga mengikuti lisensinya masing-masing.

## Referensi dan dokumentasi

[Indeks docs](docs/README.md) · [Dokumentasi Indonesia](docs/id/README.md) · [English overview](docs/en/README.md) · Notebook Kaggle: <https://www.kaggle.com/code/wafabila/helmetcompliance> · Repo: <https://github.com/MENSTRUE/HelmetCompliance> · Standar dokumentasi: <https://github.com/MENSTRUE/documentation>
