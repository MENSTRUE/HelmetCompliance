# Notebook Riset

## Isi

| Berkas | Keterangan |
|---|---|
| `v4/helmetcompliance_v4_executed.ipynb` | Notebook Kaggle V4 **terjalankan** dengan output asli (13.533.062 B, SHA-256 `69c93dac2204b0a702d66aaa3ec4ebba4e12daa730b916dde01efddd273b4304`). 17 sel (6 markdown, 11 kode), 11 sel kode dieksekusi, 0 error output |

Sumber Kaggle: <https://www.kaggle.com/code/wafabila/helmetcompliance> (akses publik belum diperiksa). **Jangan** menimpa notebook ini; buat versi baru (`v5/`) untuk eksperimen berikutnya.

## Urutan eksekusi (Run All di Kaggle)

Langkah 01 setup & seed → 02 kontrol → 03 sumber & kelas → 04 pratinjau ontologi → 05 pemetaan kelas → 06 persiapan & split beku → 07 tinjau data → 08 training → 09 validasi → 10 test (sekali, terkunci) → 11 ekspor & manifest. Rincian: [methodology.md](../docs/id/methodology.md).

## Lingkungan tercatat

Kaggle, GPU Tesla T4; Python 3.13.16; torch 2.11.0+cu130; ultralytics 8.4.229; seed 42. Notebook memasang `ultralytics` tanpa versi bila belum ada (risiko drift versi).

## Jalur data

Input: `/kaggle/input/datasets/wafabila/day-51-dataset` (fallback `/kaggle/input/day-51-dataset`), sumber D di `day-51-helmet/d_59781e076d6c69cafa`. Output kerja: `/kaggle/working/helmet_day51_v4/`.

## Keluaran yang diharapkan

`class_mapping_review.json`, `data_quality_report.json`, `split_manifest.json`, `selected_run.json`, `validation_metrics.json`, `heldout_test_metrics.json`, `export_verification.json`, `artifact_manifest.json`, plot, contoh, `artifacts/best.pt`, `best.onnx`, ZIP. Semuanya sudah ada (kecuali model) di [`reports/v4/`](../reports/README.md) dan `assets/`.

## Perlindungan bawaan

Sel menolak: training ulang bila `selected_run.json` ada; evaluasi test dua kali; persiapan ulang bila `prepared/` ada. Untuk eksperimen baru gunakan direktori kerja/versi notebook baru.

Reproduksi: [reproducibility.md](../docs/id/reproducibility.md) (Jalur B).
