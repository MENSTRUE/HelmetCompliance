# Backend — HelmetCompliance API

> Status: **ada dan berjalan lokal** (FastAPI). Test otomatis memakai mock; inferensi model nyata bergantung pada checkpoint yang dipasang manual. Bukan production-ready.

## Arsitektur

```text
backend/
├── requirements.txt
├── app/
│   ├── main.py                  # FastAPI app, CORS, lifespan (memuat model saat start)
│   ├── api/routes/predict.py    # /health, /api/v1/model, /api/v1/predict
│   ├── core/config.py           # MODEL (env HELMET_MODEL_PATH), SHA, MAX_BYTES=10 MiB, MAX_PIXELS=20 MP
│   ├── inference/detector.py    # Detector: cek SHA-256, cek kelas, pilih perangkat, predict (Lock)
│   ├── schemas/prediction.py    # Pydantic Detection/Prediction
│   └── services/images.py       # decode + validasi citra
└── tests/test_api.py            # 5 test
```

## Endpoint

| Metode | Path | Fungsi |
|---|---|---|
| GET | `/health` | `{status, model_ready, error}` |
| GET | `/api/v1/model` | Info model: nama, kelas, SHA-256 (konstanta), kesiapan, cakupan |
| POST | `/api/v1/predict` | multipart: `file`, `confidence` (0,05–0,95; 0,25), `iou` (0,1–0,9; 0,45), `image_size` (320/640/960; 640) |

Respons/kesalahan: lihat [model_card.md](../docs/id/model_card.md#inference-contract). Kode status: 200, 413, 415, 422, 503.

## Pemuatan model dan inferensi

Saat start: SHA-256 `champion_best.pt` harus `09e688d25d9ff7ac85ba85e4f5b06a71b59246cf1cee5779f0463c282b07560f`, kelas harus `{0:'helmet',1:'no_helmet'}`. Gagal → server tetap hidup, `model_ready:false`, `/predict` → 503. Inferensi serial (`threading.Lock`), `max_det=300`. Perangkat: `HELMET_DEVICE` = `auto` (default) | `cpu` | `cuda:0`.

## Setup dan test (Windows PowerShell)

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Hasil audit (Linux, Python 3.12.3): **5 passed** — `test_health`, `test_bad_image`, `test_invalid_threshold`, `test_unavailable`, `test_contract_mock`. Tidak ada test yang memuat model nyata.

Jalankan: `..\scripts\run_backend.ps1` (127.0.0.1:8000). Pasang checkpoint terlebih dahulu ([pemulihan](../docs/id/pemulihan_dan_backup.md)).

## Keamanan

Validasi format, ukuran, piksel, dan citra rusak; unggahan tidak disimpan sengaja; CORS terbatas localhost; **tanpa autentikasi**. Muat `.pt` hanya dari sumber tepercaya. Lihat [deployment.md](../docs/id/deployment.md).

## Troubleshooting

[troubleshooting.md](../docs/id/troubleshooting.md). Aturan untuk agent: [AGENTS.md](AGENTS.md).
