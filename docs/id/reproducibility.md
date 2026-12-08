# Reproducibility — HelmetCompliance V4

> Status: **belum diuji ulang pada lingkungan bersih.** Notebook tersedia dan terjalankan, tetapi "tersedia" bukan "reproducible". `seed=42` dan `deterministic=True` tidak menjamin hasil identik antar GPU/versi library.

## Inventaris minimum

| Item | Nilai |
|---|---|
| Repo + commit | <https://github.com/MENSTRUE/HelmetCompliance> · `main` · `7b196306b8cd18249b333ca2d34763a11b3f47e5` |
| Notebook | `notebooks/v4/helmetcompliance_v4_executed.ipynb` (SHA-256 `69c93dac2204b0a702d66aaa3ec4ebba4e12daa730b916dde01efddd273b4304`) |
| Dataset kerja | Kaggle `wafabila/day-51-dataset` (folder `day-51-helmet/d_59781e076d6c69cafa`) |
| Environment Kaggle tercatat | Python 3.13.16, torch 2.11.0+cu130, ultralytics 8.4.229, Tesla T4, seed 42 |
| Checkpoint | `best.pt` SHA-256 `09e688d25d9ff7ac85ba85e4f5b06a71b59246cf1cee5779f0463c282b07560f` |
| Bukti hash artefak | `reports/v4/original/artifact_manifest.json` (64 entri; 64 PASS pada `original_manifest_verification.json`) |

## Jalur A — Inferensi tanpa training ulang

Prasyarat: checkpoint terverifikasi (lihat [pemulihan](pemulihan_dan_backup.md)).

```powershell
git clone https://github.com/MENSTRUE/HelmetCompliance.git
cd HelmetCompliance
git checkout 7b196306b8cd18249b333ca2d34763a11b3f47e5

New-Item -ItemType Directory -Force .\models\v4 | Out-Null
Copy-Item "<LOKASI_BACKUP>\best.pt" .\models\v4\champion_best.pt
$h = (Get-FileHash .\models\v4\champion_best.pt -Algorithm SHA256).Hash.ToLower()
if ($h -ne '09e688d25d9ff7ac85ba85e4f5b06a71b59246cf1cee5779f0463c282b07560f') { throw "SHA-256 tidak cocok: $h" }

cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q
cd ..
.\backend\.venv\Scripts\python.exe .\scripts\verify_runtime_v4.py   # lihat catatan di bawah
```

Catatan: `verify_runtime_v4.py` mengimpor `fastapi`, `ultralytics`, dan (opsional) `onnxruntime`/`torch`, jadi jalankan dengan interpreter venv backend (`backend\.venv\Scripts\python.exe .\scripts\verify_runtime_v4.py`). Skrip menulis `reports/v4/runtime_verification.json`; berkas itu **belum ada di repo**.

Kriteria lulus: `pytest` hijau; `/health` → `model_ready: true`; satu citra nyata menghasilkan respons 200 dengan deteksi masuk akal secara visual.

## Jalur B — Training ulang (Kaggle)

1. Pastikan data tersedia: Kaggle dataset `wafabila/day-51-dataset` (atau pulihkan sesuai [dataset_provenance.md](dataset_provenance.md)). Verifikasi struktur `day-51-helmet/d_59781e076d6c69cafa` dengan 17.742 / 1.690 / 855 citra dan kelas `bike, helmet, no-helmet, number-plate`.
2. Buat notebook Kaggle baru dari `helmetcompliance_v4_executed.ipynb`, lampirkan dataset, aktifkan GPU (T4) dan internet (sel 1 memasang `ultralytics` bila belum ada).
3. Hapus output lama bila perlu: notebook **menolak** menimpa `split_manifest.json`, `selected_run.json`, atau `heldout_test_metrics.json` yang sudah ada dan menolak mengulang test.
4. *Run All*. Simpan output, termasuk `artifacts/best.pt`, `best.onnx`, ZIP, dan manifest.
5. Bandingkan dengan nilai referensi: jumlah data 13.259/998/474; metrik val/test pada [evaluation.md](evaluation.md). Toleransi yang wajar **belum ditetapkan**; tetapkan setelah ≥2 run ulang. Jika data akhir tidak 14.731, hentikan dan telusuri versi dataset.
6. Hitung SHA-256 checkpoint baru dan catat di registri; **jangan menimpa** entri model lama (bedakan `v4-rerun-1`).

Risiko: versi Python/torch/ultralytics Kaggle akan berubah; GPU berbeda; `pip install ultralytics` tanpa versi akan mengambil rilis terbaru. Untuk meminimalkan: pin `ultralytics==8.4.229` pada sel 1 **hanya bila** disetujui sebagai perubahan notebook baru (versi baru, bukan menimpa V4).

## Verifikasi integritas artefak laporan

```powershell
# Cocokkan seluruh file laporan/plot dengan manifest asli (contoh untuk satu berkas)
(Get-FileHash .\reports\v4\original\heldout_test_metrics.json -Algorithm SHA256).Hash.ToLower()
# bandingkan dengan entri "heldout_test_metrics.json" pada reports\v4\original\artifact_manifest.json
```

Pada audit, hash 64 berkas yang ada di repo cocok dengan `reports/v4/import_inventory.csv`; 4 berkas model (`.pt`/`.onnx`, dua salinan) memang tidak ada di repo.
