# Troubleshooting

| Gejala | Kemungkinan penyebab | Pemeriksaan | Solusi | Verifikasi |
|---|---|---|---|---|
| UI menampilkan "Model unavailable"; `/health` → `model_ready:false` | `models\v4\champion_best.pt` tidak ada, SHA-256 salah, atau urutan kelas berbeda | `(Invoke-RestMethod http://127.0.0.1:8000/health).error`; lihat log server | Pasang checkpoint terverifikasi; periksa `Get-FileHash`; atau set `HELMET_MODEL_PATH` | `model_ready:true` |
| Error `Checkpoint SHA-256 mismatch` di log | File rusak/berbeda versi | Bandingkan dengan `09e688d2…7560f` | Pulihkan dari backup/Kaggle; jangan ubah konstanta `SHA` tanpa verifikasi | Hash cocok |
| `503 Verified model unavailable` | Model belum dimuat | `/health` | Lihat baris pertama | 200 pada predict |
| `415`/`413`/`422` saat unggah | Format bukan JPEG/PNG/WebP, >10 MiB, >20 MP, citra rusak, atau parameter di luar rentang | Pesan `detail` pada respons | Konversi/perkecil citra; confidence 0,05–0,95, IoU 0,1–0,9, size 320/640/960 | 200 |
| Browser: `CORS`/`Failed to fetch` | Backend tidak berjalan, port berbeda, origin bukan 5173 | `Invoke-RestMethod .../health`; alamat UI | Jalankan backend; buka UI di `http://localhost:5173` atau `127.0.0.1:5173` | Request lolos |
| `run_backend.ps1`: `.venv\Scripts\python.exe` tidak ditemukan | venv backend belum dibuat | `Test-Path backend\.venv` | `python -m venv .venv` lalu `pip install -r requirements.txt` di `backend\` | Skrip berjalan |
| `run_frontend.ps1`: port 5173 sibuk | Proses lain memakai port (`--strictPort`) | `Get-NetTCPConnection -LocalPort 5173` | Hentikan proses itu | UI terbuka |
| `CUDA requested but unavailable` | `HELMET_DEVICE=cuda:0` tanpa GPU/driver | `python -c "import torch;print(torch.cuda.is_available())"` | `$env:HELMET_DEVICE='cpu'` | `/health` ok |
| Inferensi lambat | CPU, resolusi 960 | Atur `image_size` 640 | GPU atau resolusi lebih kecil | `latency_ms` turun |
| `pip install` gagal untuk ultralytics/torch | Versi Python tidak didukung wheel | Lihat pesan pip | Gunakan Python yang didukung torch; versi audit tes: 3.12.3 | Impor berhasil |
| Notebook: `Run record already exists` / `Held-out test already recorded` | Perlindungan anti-timpa/anti-ulang | Cek `/kaggle/working/helmet_day51_v4` | Mulai sesi/versi baru (jangan menimpa V4) | Sel jalan |
| Notebook: `Attach Kaggle dataset wafabila/day-51-dataset` | Dataset tidak terlampir | Panel Input | Lampirkan dataset | Sel 1 lolos |
| Gambar README tidak tampil | Spasi pada nama berkas screenshot | Path memakai `%20` | Gunakan path ter-encode (sudah di README) | Pratinjau GitHub |
| `git clone` lambat | `notebooks/v4/*.ipynb` (13 MB), `split_manifest.json` (9,7 MB), plot/contoh | `git count-objects -vH` | Clone dangkal `--depth 1` untuk inferensi | Clone selesai |
