# Audit Klaim dan Ketidaksesuaian — HelmetCompliance

Tanggal audit: 2026-12-08 · Repo: `MENSTRUE/HelmetCompliance` · `main` @ `7b196306b8cd18249b333ca2d34763a11b3f47e5` (2026-12-07 20:33:56 +0700, pesan "sscreenshoot"). Klon audit **dangkal** (`--depth 1`): riwayat commit sebelumnya **belum diperiksa**.

## 1. Pemeriksaan yang dijalankan pada audit

| Pemeriksaan | Hasil |
|---|---|
| Struktur repo dan 135 berkas terlacak dibaca | Selesai |
| Hash 64 berkas impor (plot, contoh, laporan, notebook) vs `reports/v4/import_inventory.csv` | 64 cocok, 0 berbeda; 4 berkas model tidak ada di repo (sesuai `.gitignore`) |
| Angka val/test, jumlah split, dan audit data dibaca langsung dari JSON/CSV | Konsisten satu sama lain (13.259+998+474 = 14.731 = 19.779 − 429 − 4.619; 20.287 = 17.742+1.690+855) |
| `pytest` backend di venv bersih (Linux, Python 3.12.3) | 5 passed (memakai mock; tanpa model) |
| `npm ci` + `npm run build` frontend (Node v22.23.5) | Sukses (28 modul; `dist/` tidak di-commit) |
| Lisensi dataset sumber D dan lisensi Ultralytics dicek daring | CC BY 4.0; AGPL-3.0 default |
| Pemindaian kata kunci rahasia pada berkas terlacak | Tidak ditemukan kredensial (hanya kata kunci pada `.gitignore`/skrip) |
| Inferensi model nyata, ONNX parity, skrip PowerShell, Windows | **Tidak dapat dijalankan** (checkpoint tidak ada; sandbox Linux) |

## 2. Matriks klaim

| Klaim | Bukti | Status | Risiko |
|---|---|---|---|
| V4 selesai di Kaggle, 0 error output | `notebook_integrity.json` (17 sel, 11 kode, 11 dieksekusi) | Terverifikasi | Rendah |
| Test: mAP50 0,8876; mAP50-95 0,5804; P 0,8766; R 0,8218 | `heldout_test_metrics.json` | Terverifikasi | Sedang: bukan blind |
| UI "Research evidence" 88,76% / 58,04% / 82,18% | `frontend/src/pages/App.tsx` vs JSON | Terverifikasi konsisten | Rendah |
| Hash checkpoint `09e688d2…` | `model_inventory.json`, `export_verification.json`, `config.py` | Terverifikasi di laporan; **berkas tidak diperiksa langsung** | Sedang |
| Backend berfungsi dengan model nyata | `gpu_runtime_verification.json` (sintetis), screenshot | Parsial | Sedang |
| Frontend terhubung ke backend nyata | `api.ts`, screenshot (149 ms, 3 deteksi) | Terverifikasi (1 sampel) | Rendah |
| ONNX setara PyTorch | `checkpoint_selection.json`: `pytorch_parity_verified:false` | **Tidak terbukti** | Sedang |
| Reproducible | Hanya notebook + seed | **Belum diuji** | Sedang |
| Siap produksi / penegakan hukum | — | **Tidak benar**; jangan diklaim | Tinggi |

## 3. Ketidaksesuaian dokumen lama vs implementasi (diperbaiki pada pembaruan ini)

| # | Dokumen lama | Kenyataan | Tindakan |
|---|---|---|---|
| D1 | `README.md`: backend/frontend "planned"; artefak "pending import" | Backend, frontend, artefak impor, metrik ada | README ditulis ulang |
| D2 | `backend/README.md`, `frontend/README.md`: "Planned" | Implementasi ada | Ditulis ulang |
| D3 | `models/README.md`, `reports/README.md`, `notebooks/README.md`, `assets/README.md`: "pending import / empty" | Terisi (23 plot, 26 contoh, 14 laporan asli, notebook 13 MB) | Ditulis ulang |
| D4 | `docs/*/README.md`: hanya placeholder | Dokumentasi rinci kini ada | Diperluas |
| D5 | `scripts/README.md`: "No runtime utility is claimed" | 4 skrip ada | Ditulis ulang |
| D6 | `reports/v4/import_summary.json`: `backend_implemented:false`, `frontend_implemented:false`, `local_model_inference_verified:false` | Benar **saat impor**; kini kode ada | Laporan asli **tidak diubah**; catatan waktu di docs |

## 4. Temuan yang **tidak** diubah (butuh keputusan pemilik)

| # | Temuan | Rekomendasi |
|---|---|---|
| T1 | `.env.example` hanya 2 dari 9 variabel terhubung; CORS, ukuran unggah, base URL frontend hard-coded | Hubungkan ke env atau perjelas komentar |
| T2 | `.env.example`: `HELMET_DEVICE=cpu` sedangkan default kode `auto`; `fullstack_v1_notes.md` menyebut "CPU only" | Samakan |
| T3 | `split_manifest.json` (9,7 MB, memuat path Kaggle dan SHA-256) **terlacak** meski `.gitignore` memuat pola `reports/**/*split_manifest*.json` | Putuskan: tetap terlacak (bukti) atau keluarkan; pola ignore menyesatkan |
| T4 | `scripts/verify_runtime_v4.py` menulis `reports/v4/runtime_verification.json` yang belum ada di repo | Jalankan dan commit hasil bila model tersedia |
| T5 | `onnxruntime` di requirements backend, tidak dipakai server | Pindahkan ke requirements opsional |
| T6 | Label UI "Inference wall time" padahal `latency_ms` hanya waktu `model.predict` | Ganti nama menjadi "Model inference time" |
| T7 | `assets/plots/v4/source_*.png` (≈1,9–4,6 MB) memuat sampel dari sumber dengan lisensi yang belum diverifikasi | Tinjau atau keluarkan sebelum publikasi |
| T8 | Screenshot memuat citra uji dengan orang/kendaraan nyata, sumber tidak tercatat | Catat sumber/hak atau ganti dengan citra berlisensi |
| T9 | `LICENSE` = "NOT YET SELECTED"; Ultralytics AGPL-3.0 | Pilih lisensi |
| T10 | Hanya satu commit terlihat pada klon dangkal | Verifikasi riwayat di GitHub |
| T11 | Tidak ada checkpoint di Git, tidak ada tautan unduhan | Arsipkan dan dokumentasikan |
| T12 | `requirements.txt` tanpa kunci versi | Buat lockfile setelah uji nyata |

## 5. Berkas yang dibuat/diubah oleh pembaruan dokumentasi ini

**Diubah (ditulis ulang, informasi valid dipertahankan):** `README.md`, `AGENTS.md`, `backend/README.md`, `frontend/README.md`, `models/README.md`, `notebooks/README.md`, `reports/README.md`, `assets/README.md`, `scripts/README.md`, `docs/README.md`, `docs/id/README.md`, `docs/en/README.md`.
**Baru:** `docs/id/{dataset_provenance,dataset_card,methodology,experiments,evaluation,model_card,architecture,reproducibility,deployment,troubleshooting,limitations,pemulihan_dan_backup,quality_gate,audit_klaim}.md`, `docs/registri/REGISTRI_DATASET.csv`, `docs/registri/REGISTRI_MODEL.csv`.
**Tidak diubah:** kode backend/frontend, notebook, laporan asli, model, dataset, `.gitignore`, `.env.example`, `LICENSE`.
