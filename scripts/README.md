# Skrip Utilitas

| Skrip | Fungsi | Masukan / keluaran | Status |
|---|---|---|---|
| `run_backend.ps1` | Menjalankan `uvicorn app.main:app` pada 127.0.0.1:8000 dari `backend\.venv` | Butuh venv backend dan (agar model siap) checkpoint | Ada; **belum dijalankan pada audit** (sandbox Linux) |
| `run_frontend.ps1` | Menjalankan Vite dev server di 5173 (`--strictPort`) | Butuh `npm ci` | Ada; belum dijalankan (build produksi sudah diuji) |
| `verify_runtime_v4.py` | Memuat model nyata lewat `TestClient`, memverifikasi SHA-256, mengirim citra **sintetis** 640×480 ke `/api/v1/predict`; bila `champion.onnx` dan `onnxruntime` ada, menjalankan smoke ONNX dan membandingkan keluaran dengan PyTorch pada **input nol** (bukan citra nyata). Menulis `reports/v4/runtime_verification.json` | Butuh `models/v4/champion_best.pt` (+ `champion.onnx` opsional), `ultralytics`, `torch`, `onnxruntime` | Ada; **tidak dijalankan** pada audit; `runtime_verification.json` belum ada di repo. Parity pada input nol bukan bukti paritas pada data nyata |
| `import_research_v4.py` | Mengimpor arsip riset Kaggle ke struktur repo, memverifikasi hash dan mencegah tabrakan | Argumen posisi: `python scripts\import_research_v4.py <ROOT_REPO> <ARSIP.zip> <NOTEBOOK.ipynb>` → `models/`, `reports/`, `assets/`, `notebooks/` | Sudah dipakai sekali (lihat `reports/v4/import_summary.json`); jangan dijalankan ulang tanpa memeriksa tabrakan |
| `fullstack_v1_notes.md` | Catatan awal implementasi fullstack | — | Sebagian usang (menyebut "CPU only") |

## Keamanan

Skrip impor menulis ke `models/`, `reports/`, dan `assets/` dan tidak memiliki `--help`; baca kodenya dan jalankan pada salinan bila ragu. Jangan menjalankan skrip dari sumber tidak tepercaya. Jangan menaruh token pada skrip.

## Contoh (PowerShell)

```powershell
.\scripts\run_backend.ps1
.\scripts\run_frontend.ps1
.\backend\.venv\Scripts\python.exe .\scripts\verify_runtime_v4.py
```
