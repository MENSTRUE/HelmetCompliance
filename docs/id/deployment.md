# Deployment — HelmetCompliance

> Status: **hanya pengembangan lokal.** Tidak ada deployment publik, tidak ada autentikasi, tidak ada uji beban. Dokumen ini menjelaskan cara menjalankan lokal dan apa yang harus dibenahi sebelum eksposur jaringan.

## 1. Menjalankan lokal (Windows PowerShell)

Lihat langkah lengkap di [README](../../README.md#instalasi-dan-menjalankan-windows-powershell). Ringkas:

```powershell
.\scripts\run_backend.ps1     # uvicorn app.main:app --host 127.0.0.1 --port 8000 (butuh backend\.venv)
.\scripts\run_frontend.ps1    # npm run dev -- --port 5173 --strictPort
```

Health check:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
Invoke-RestMethod http://127.0.0.1:8000/api/v1/model
```

Uji prediksi dengan citra nyata (Windows 10/11 memiliki `curl.exe`):

```powershell
curl.exe -s -X POST http://127.0.0.1:8000/api/v1/predict -F "file=@contoh.jpg" -F "confidence=0.25" -F "iou=0.45" -F "image_size=640"
```

## 2. Variabel lingkungan

Hanya dua yang berpengaruh pada kode saat audit: `HELMET_MODEL_PATH` dan `HELMET_DEVICE` (`auto` | `cpu` | `cuda:0`). Atur di sesi PowerShell sebelum menjalankan backend:

```powershell
$env:HELMET_DEVICE = 'cpu'
$env:HELMET_MODEL_PATH = (Resolve-Path .\models\v4\champion_best.pt).Path
```

Variabel lain pada `.env.example` belum terhubung (lihat [architecture.md](architecture.md#4-konfigurasi-yang-benar-benar-terhubung)). Jangan menaruh secret di `.env.example`.

## 3. Keamanan

| Aspek | Kondisi |
|---|---|
| Binding | 127.0.0.1 saja (skrip). Mengubah ke `0.0.0.0` akan mengekspos API tanpa autentikasi |
| CORS | Hanya `localhost:5173` dan `127.0.0.1:5173` (GET, POST) |
| Validasi unggahan | Format JPEG/PNG/WebP, ≤ 10 MiB, ≤ 20 MP, deteksi citra rusak |
| Penyimpanan unggahan | Tidak disimpan sengaja; multipart dapat memakai berkas sementara |
| Autentikasi / rate limit | **Tidak ada** |
| Model | Pickle `.pt`: hanya muat dari sumber tepercaya; server memverifikasi SHA-256 sebelum memuat |
| Privasi | Citra dapat memuat wajah/pelat; jangan unggah data orang tanpa dasar hukum |

## 4. Checklist kesiapan

| Item | Status |
|---|---|
| Jalan di mesin pengembang | PASS (screenshot + smoke GPU) |
| Test API otomatis | PARSIAL (mock saja) |
| Test integrasi dengan model | UNKNOWN |
| Dependensi dibekukan | FAIL |
| Autentikasi, TLS, rate limit | FAIL (tidak ada) |
| Batas body di proxy | FAIL (tidak ada) |
| Logging/monitoring | FAIL (hanya `print`) |
| Lisensi proyek dan kepatuhan AGPL | FAIL (belum dipilih) |
| Tinjauan privasi | FAIL (belum) |
| Model di hosting terverifikasi | FAIL |

**Kesimpulan:** prototipe lokal; bukan production-ready.

## 5. Jika suatu saat dipublikasikan

Minimal: autentikasi, batas ukuran di reverse proxy, TLS, rate limiting, konfigurasi CORS dari env, antrian/worker bila banyak pengguna, log terstruktur tanpa menyimpan citra, kebijakan retensi, keputusan lisensi (AGPL-3.0 atau Enterprise), dan evaluasi eksternal sebelum klaim apa pun.
