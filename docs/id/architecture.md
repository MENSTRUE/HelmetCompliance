# Arsitektur — HelmetCompliance

Sumber: kode di `backend/` dan `frontend/` pada commit `7b19630`.

## 1. Komponen

```mermaid
flowchart TB
  subgraph Browser
    UI["React 18 + Vite 6 + TypeScript<br/>frontend/src/pages/App.tsx"]
  end
  subgraph Backend["FastAPI (uvicorn 127.0.0.1:8000)"]
    R["api/routes/predict.py<br/>/health · /api/v1/model · /api/v1/predict"]
    S["services/images.py<br/>decode + validasi"]
    D["inference/detector.py<br/>Detector (lock, load, predict)"]
    C["core/config.py<br/>MODEL, SHA, MAX_BYTES, MAX_PIXELS"]
    SC["schemas/prediction.py<br/>Prediction, Detection"]
  end
  CK[("models/v4/champion_best.pt<br/>(di luar Git)")]
  UI -- "fetch http://127.0.0.1:8000" --> R
  R --> S --> D
  D --> CK
  C --> D
  R --> SC
```

| Komponen | Teknologi | Berkas |
|---|---|---|
| Frontend | React 18.3, Vite 6.4, TypeScript 5.7 | `frontend/package.json` |
| Backend | FastAPI ≥0.115, uvicorn ≥0.30, python-multipart, Pillow ≥10, ultralytics ≥8.3,<9 | `backend/requirements.txt` |
| Test | pytest ≥8, httpx ≥0.27 | idem |
| ONNX runtime | `onnxruntime` ada di requirements, **dipakai hanya oleh `scripts/verify_runtime_v4.py`**, bukan oleh server | idem |

## 2. Alur data inferensi

1. Pengguna memilih citra; frontend memvalidasi tipe (JPEG/PNG/WebP) dan ukuran ≤ 10 MiB.
2. `POST /api/v1/predict` (multipart) dengan `confidence`, `iou`, `image_size`.
3. Backend membaca ≤ 10 MiB + 1 byte, memvalidasi format via Pillow, batas 20 MP, `exif_transpose`, `convert('RGB')`.
4. `Detector.predict` memanggil `model.predict(...)` di dalam `threading.Lock` (inferensi serial), mengukur waktu, dan mengembalikan kotak `xyxy`.
5. Frontend menggambar kotak SVG di atas citra, mengisi log, dan menyediakan ekspor JSON/PNG.

## 3. Pemuatan model (startup)

`lifespan` memanggil `detector.load()` pada threadpool: (1) hitung SHA-256 seluruh `champion_best.pt` dan bandingkan dengan konstanta `SHA` di `core/config.py`; (2) muat dengan `YOLO(...)`; (3) pastikan `model.names == {0:'helmet',1:'no_helmet'}`; (4) pilih perangkat (`HELMET_DEVICE`: `auto` default → `cuda:0` bila tersedia, atau `cpu`, `cuda:0`). Kegagalan tidak menghentikan server: `/health` mengembalikan `model_ready=false` dan `error`, `/predict` → 503.

## 4. Konfigurasi: yang benar-benar terhubung

| Variabel `.env.example` | Dibaca kode? | Perilaku aktual |
|---|---|---|
| `HELMET_MODEL_PATH` | **Ya** (`core/config.py`) | Default `models/v4/champion_best.pt` relatif root repo |
| `HELMET_DEVICE` | **Ya** (`inference/detector.py`) | Default kode `auto` (contoh `.env.example` menulis `cpu`) |
| `HELMET_IMAGE_SIZE`, `HELMET_CONFIDENCE_THRESHOLD` | Tidak | Default ada di parameter form endpoint (640, 0,25) |
| `HELMET_MAX_UPLOAD_MB` | Tidak | Hard-coded `MAX_BYTES = 10 MiB` |
| `BACKEND_HOST`, `BACKEND_PORT` | Tidak | `scripts/run_backend.ps1`: 127.0.0.1:8000 |
| `FRONTEND_ORIGIN` | Tidak | CORS hard-coded: `http://localhost:5173`, `http://127.0.0.1:5173` |
| `VITE_API_BASE_URL` | Tidak | `frontend/src/services/api.ts`: `http://127.0.0.1:8000` hard-coded |

Tidak ada pemuat `.env` (tidak ada `python-dotenv`); variabel harus diset di shell (`$env:HELMET_DEVICE='cpu'`). `.env.example` sendiri menyatakan variabel itu "belum terhubung".

## 5. Kontrak API

Lihat [model_card.md](model_card.md#inference-contract). Skema Pydantic: `Detection{id,label,confidence,xyxy}` dan `Prediction{width,height,latency_ms,detections,model,confidence_threshold,iou_threshold,image_size}`.

## 6. Pengujian

| Tes | Cakupan | Hasil audit (sandbox Linux, Python 3.12.3, fastapi 0.165.2, pytest 9.2.0) |
|---|---|---|
| `test_health` | `/health` 200 | PASS |
| `test_bad_image` | berkas rusak → 422 | PASS |
| `test_invalid_threshold` | confidence=2 → 422 | PASS |
| `test_unavailable` | model `None` → 503 | PASS |
| `test_contract_mock` | kontrak respons dengan detector palsu | PASS |

5 passed. Tes **tidak memuat model nyata** dan tidak mengukur akurasi. Frontend: `npm ci` + `npm run build` (tsc + vite) sukses pada Node v22.23.5; tidak ada test frontend otomatis. `scripts/verify_runtime_v4.py` (smoke model nyata + ONNX) belum dijalankan pada audit karena checkpoint tidak ada di repo.

## 7. Dependensi dan risiko rantai pasok

Rentang versi longgar (`>=`) pada requirements dan tanpa lock Python: instalasi di masa depan dapat menghasilkan versi berbeda. Rekomendasi: bekukan dengan `pip freeze > backend/requirements.lock.txt` setelah tes inferensi nyata berhasil (belum dilakukan).
