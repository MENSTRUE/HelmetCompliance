# Quality Gate Dokumentasi dan Pemulihan

Status: `PASS`, `FAIL`, `PARSIAL`, `UNKNOWN`. `UNKNOWN` tidak dianggap PASS. Tanggal: 2026-12-08.

| Pemeriksaan | Status | Bukti |
|---|---|---|
| Repo, branch, commit teridentifikasi | PASS | `main` @ `7b196306…`; riwayat penuh belum dicek (klon dangkal) |
| README sesuai implementasi | PASS (setelah pembaruan, **belum di-commit**) | [audit_klaim.md](audit_klaim.md) |
| Semua command instalasi telah dicoba | PARSIAL | Linux: venv + pip + pytest, npm ci + build. **Belum**: PowerShell, `run_*.ps1`, `verify_runtime_v4.py` |
| API/UI memiliki smoke test | PARSIAL | 5 test mock; smoke GPU sintetis; 1 screenshot nyata. Tidak ada test integrasi dengan model, tidak ada test frontend |
| Dataset provenance asli, versi, lisensi | PARSIAL | Sumber D: URL proyek + CC BY 4.0 terverifikasi; versi 3 dan sumber A–C **belum diverifikasi** |
| Dataset tersedia lokal dan di backup kedua | PARSIAL | Paket lokal terlihat pada output PowerShell pengguna (CRC pass); backup kedua UNKNOWN |
| Cleaning, duplicate/leakage, split terdokumentasi | PASS | `data_quality_report.json`, [dataset_card.md](dataset_card.md) |
| Checkpoint ditemukan atau hosting terverifikasi | **FAIL** | Tidak di Git; tidak ada URL; path lokal tidak tercatat |
| Checkpoint SHA-256 dan class mapping/preprocessing benar | PARSIAL | Hash di 3 laporan + `config.py`; kelas diverifikasi di kode dan `gpu_runtime_verification.json`; berkas tidak diperiksa langsung |
| Inferensi dari checkpoint pulih terbukti | PARSIAL | Smoke sintetis + screenshot; belum pada lingkungan bersih |
| Validasi, held-out, dan evaluasi eksternal terpisah | PARSIAL | Val dan test terpisah (PASS); evaluasi eksternal belum ada |
| Batas risiko dan domain shift tertulis | PASS | [limitations.md](limitations.md) |
| Secret/data privat tidak bocor | PASS (pemindaian kata kunci sederhana) | Tidak ada kredensial; privasi citra belum ditinjau |
| Tautan internal dan visual valid | PASS | Diperiksa dengan skrip pada audit ini (lihat bagian bawah) |
| Git diff ditinjau sebelum publikasi | UNKNOWN | Belum ada commit |

## Rilis

- **Documentation ready:** YA, dengan batasan di atas yang tertulis eksplisit.
- **Recoverable:** **BELUM** (checkpoint belum terbukti pulih dari backup).
- **Reproducible:** **BELUM DIUJI.**

## Hasil pemeriksaan tautan dan angka

Pada pohon repo + berkas pembaruan ini (2026-12-08): **143 tautan/gambar relatif diperiksa; 0 rusak** (termasuk anchor antar-dokumen). Angka val/test, jumlah split, dan hash pada dokumen dicocokkan dengan `validation_metrics.json`, `heldout_test_metrics.json`, `data_quality_report.json`, `model_inventory.json`; semuanya konsisten. Tautan eksternal (Roboflow, Kaggle) **tidak** diuji otomatis kecuali halaman proyek sumber D yang dibaca saat audit.
