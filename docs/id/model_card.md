# Model Card — `helmetcompliance-yolo11n-v4`

| Bidang | Nilai terverifikasi |
|---|---|
| Tugas | Object detection: `helmet`, `no_helmet` |
| Arsitektur | YOLO11n (Ultralytics), fine-tune dari `yolo11n.pt` |
| Input | Citra RGB; resolusi inferensi 640 (training) — API juga menerima 320/960 (akurasi belum diuji pada keduanya) |
| Preprocessing | Backend: EXIF-transpose + konversi RGB (Pillow); selanjutnya letterbox/normalisasi **oleh Ultralytics** (tidak ada kode preprocessing kustom) |
| Urutan kelas | `{0: helmet, 1: no_helmet}` — diverifikasi saat server start (`dict(model.names)`) |
| Output | Daftar kotak `xyxy` (piksel citra asli), `label`, `confidence`; `max_det=300` |
| Ambang default | confidence 0,25; IoU/NMS 0,45 (belum dikalibrasi) |
| Framework + versi (training) | ultralytics 8.4.229, torch 2.11.0+cu130, Python 3.13.16, Tesla T4 (`environment.json`) |
| Dataset + versi | Roboflow *Helmet and Number Plate Detection for Motorbike Safety* v3, 14.731 citra setelah audit |
| Checkpoint | `best.pt` — 5.492.890 B — SHA-256 `09e688d25d9ff7ac85ba85e4f5b06a71b59246cf1cee5779f0463c282b07560f` |
| Ekspor ONNX | `best.onnx` — 10.624.999 B — SHA-256 `450400e774961a24e71f56a55f4c45f67e3308d2e769d3e1e4fb0f6765c9baa6`; smoke test lulus di Kaggle; paritas **belum diverifikasi** |
| Status hosting | **LOKAL** (arsip impor `Day51_HelmetCompliance_V4_Research_Artifacts.zip`, 44.911.830 B, SHA-256 `007dfdc16f301ecde09787df2284d543ff9bc915a6497771c7df4c93dfab4a53`); **tidak ada di GitHub; tidak ada URL unduhan terverifikasi** |
| Lisensi | Ultralytics: AGPL-3.0 secara default atau Enterprise License; lisensi proyek **belum dipilih** |
| Notebook pelatihan | [`notebooks/v4/helmetcompliance_v4_executed.ipynb`](../../notebooks/v4/helmetcompliance_v4_executed.ipynb) (SHA-256 `69c93dac2204b0a702d66aaa3ec4ebba4e12daa730b916dde01efddd273b4304`), Kaggle: <https://www.kaggle.com/code/wafabila/helmetcompliance> |
| Commit repo saat audit | `7b196306b8cd18249b333ca2d34763a11b3f47e5` |

## Intended use dan non-goals

**Boleh:** eksplorasi riset, demonstrasi portofolio, inspeksi manual citra dengan peninjauan manusia.
**Tidak boleh:** penegakan hukum otomatis, penilaian pelanggaran individu, pemantauan orang tanpa dasar hukum dan persetujuan, keputusan berdampak pada orang. Model tidak mengenali pelat nomor, jenis helm, atau identitas.

## Training dan evaluasi

Satu run baseline, 50 epoch, split bawaan sumber, checkpoint dipilih dari validation. Metrik: lihat [evaluation.md](evaluation.md). Ringkas: test mAP50 0,8876, mAP50-95 0,5804, P 0,8766, R 0,8218 (bukan blind independen).

## Inference contract

```text
GET  /health                 -> {"status":"ok","model_ready":bool,"error":str|null}
GET  /api/v1/model           -> {"name","classes","sha256","ready","scope"}
POST /api/v1/predict         multipart/form-data:
       file        (JPEG|PNG|WebP, 1 B – 10 MiB, ≤ 20 MP)  [wajib]
       confidence  float 0.05–0.95   (default 0.25)
       iou         float 0.10–0.90   (default 0.45)
       image_size  int ∈ {320, 640, 960}  (default 640)
  200 -> {width, height, latency_ms, detections:[{id,label,confidence,xyxy}],
          model, confidence_threshold, iou_threshold, image_size}
  413 ukuran/piksel berlebih · 415 format salah · 422 citra rusak/parameter salah · 503 model belum siap
```

`latency_ms` hanya mengukur pemanggilan `model.predict` di server (tidak termasuk decode, upload, atau render); antarmuka menamainya "Inference wall time" — penamaan lebih luas dari yang diukur.

Menjalankan inferensi tanpa API (skrip minimal, setelah checkpoint terverifikasi):

```python
from ultralytics import YOLO
m = YOLO(r"models/v4/champion_best.pt")          # hanya dari sumber tepercaya (pickle)
assert dict(m.names) == {0: "helmet", 1: "no_helmet"}
r = m.predict("contoh.jpg", conf=0.25, iou=0.45, imgsz=640, verbose=False)[0]
print(r.boxes.xyxy.tolist(), r.boxes.cls.tolist(), r.boxes.conf.tolist())
```

Skrip di atas belum dijalankan pada audit ini (tidak ada checkpoint); strukturnya mengikuti `backend/app/inference/detector.py`.

## Known failure modes

- Ontologi anotasi belum diverifikasi manusia: `no_helmet` bisa mencakup kasus ambigu.
- Domain: satu sumber dataset; kamera, negara, pencahayaan, dan sudut berbeda belum diuji.
- Confidence **tidak terkalibrasi**; jangan dibaca sebagai probabilitas atau akurasi.
- Objek kecil/jauh, oklusi, motion blur, malam: belum dikarakterisasi.
- Resolusi 320/960 tidak dievaluasi.
- Kebocoran near-duplicate/scene antar split mungkin menaikkan metrik.

## Pemulihan checkpoint

1. Cari `best.pt` pada arsip lokal; hitung SHA-256 dan bandingkan dengan nilai di atas.
2. Jika ada, salin sebagai `models/v4/champion_best.pt`.
3. Jika hilang: ambil dari backup kedua → output notebook Kaggle (`/kaggle/working/helmet_day51_v4/artifacts/best.pt`) → training ulang (lihat [pemulihan](pemulihan_dan_backup.md)).
4. Uji muat: jalankan `scripts\verify_runtime_v4.py` atau `/health` harus `model_ready=true`.

## Bukti dan status

| Klaim | Bukti | Status |
|---|---|---|
| Metrik val/test | `reports/v4/original/*_metrics.json` | Terverifikasi |
| Hash checkpoint | `reports/v4/model_inventory.json`, `checkpoint_selection.json`, `export_verification.json` | Terverifikasi dari laporan; **file tidak diperiksa langsung** |
| Smoke inferensi GPU lokal | `gpu_runtime_verification.json` | Terverifikasi (sintetis) |
| Inferensi nyata via UI | Screenshot | Ada (1 citra) |
| Paritas ONNX | — | Belum diverifikasi |
| Hosting publik | — | Tidak ada |
