# Model Registry

> **Peringatan:** direktori ini **tidak berisi checkpoint** pada Git. `.gitignore` memblokir `*.pt`, `*.onnx`, dan sejenisnya. Berkas model yang valid ada pada arsip riset lokal; lokasi dan backup kedua belum tercatat. Lihat [pemulihan_dan_backup.md](../docs/id/pemulihan_dan_backup.md).

## Model

| Bidang | Nilai |
|---|---|
| ID | `helmetcompliance-yolo11n-v4` |
| Tugas / arsitektur | Object detection 2 kelas / YOLO11n (fine-tune dari `yolo11n.pt`) |
| Kelas (urutan asli) | `0: helmet`, `1: no_helmet` |
| Resolusi | 640 |
| Checkpoint serving yang diharapkan | `models/v4/champion_best.pt` |
| `best.pt` | 5.492.890 B · SHA-256 `09e688d25d9ff7ac85ba85e4f5b06a71b59246cf1cee5779f0463c282b07560f` |
| `best.onnx` | 10.624.999 B · SHA-256 `450400e774961a24e71f56a55f4c45f67e3308d2e769d3e1e4fb0f6765c9baa6` |
| Metrik test | mAP50 0,8876 · mAP50-95 0,5804 (bukan blind independen) |
| Preprocessing | Letterbox/normalisasi oleh Ultralytics; EXIF + RGB di backend |
| Status | PyTorch: smoke GPU sintetis + 1 inferensi UI nyata. ONNX: smoke di Kaggle, paritas **belum** |

Dokumen lengkap: [model_card.md](../docs/id/model_card.md) · [registri CSV](../docs/registri/REGISTRI_MODEL.csv).

## Memasang checkpoint

```powershell
New-Item -ItemType Directory -Force .\models\v4 | Out-Null
Copy-Item "<LOKASI_BACKUP>\best.pt" .\models\v4\champion_best.pt
(Get-FileHash .\models\v4\champion_best.pt -Algorithm SHA256).Hash.ToLower()   # harus 09e688d2…7560f
```

Jangan menimpa berkas yang sudah ada tanpa memeriksa hash. Muat checkpoint hanya dari sumber tepercaya (pickle). Jangan mengklaim paritas ONNX sebelum `scripts\verify_runtime_v4.py` membuktikannya.

## Distribusi

Tidak ada tautan unduhan terverifikasi. Opsi (Release/LFS/penyimpanan privat) dan syaratnya ada pada panduan pemulihan; putuskan lisensi (Ultralytics AGPL-3.0) sebelum publikasi.
