# Frontend — Detection Studio

> Status: **ada; build lulus; terhubung ke backend nyata** (screenshot menunjukkan hasil inferensi sungguhan). Belum ada test otomatis.

## Stack

React 18.3, TypeScript 5.7 (strict), Vite 6.4. Tanpa library UI/state eksternal.

## Struktur

```text
frontend/
├── index.html  package.json  package-lock.json  tsconfig.json
└── src/
    ├── main.tsx
    ├── pages/App.tsx          # seluruh UI (studio, detection log, research notes)
    ├── services/api.ts        # health(), predict(); BASE = http://127.0.0.1:8000 (hard-coded)
    ├── types/index.ts         # Detection, Prediction
    └── styles/app.css
```
`components/` dan `hooks/` hanya berisi `.gitkeep` (belum dipakai).

## Fitur yang ada di kode

Unggah/seret citra (JPEG/PNG/WebP ≤ 10 MiB), slider confidence dan IoU, pilihan resolusi 320/640/960, overlay kotak SVG, filter kelas, log deteksi, ekspor JSON dan PNG, mode terang/gelap, indikator "Model ready" (polling `/health` tiap 5 detik), halaman "Research notes" dengan metrik test (88,76% / 58,04% / 82,18%, konsisten dengan `heldout_test_metrics.json`).

## Setup (Windows PowerShell)

```powershell
cd frontend
npm ci
npm run build       # tsc --noEmit + vite build
..\scripts\run_frontend.ps1   # http://127.0.0.1:5173
```

Audit: `npm ci` + `npm run build` sukses (Node v22.23.5, Vite 6.4.6). Backend harus berjalan di `127.0.0.1:8000` (base URL belum dapat dikonfigurasi via env).

## Keterbatasan UX/teknis

Satu berkas komponen besar; tidak ada test; label "Inference wall time" sebenarnya waktu `model.predict` di server; tanpa i18n (UI Inggris); aksesibilitas belum diaudit; hanya melayani satu citra per permintaan.

## Screenshot

Lihat [assets/screenshots/](../assets/README.md#inventaris). Aturan agent: [AGENTS.md](AGENTS.md).
