# Laporan dan Bukti Eksperimen

Seluruh laporan V4 ada di `reports/v4/`. Berkas di `original/` adalah salinan asli keluaran Kaggle (jangan diedit); berkas lain dihasilkan saat impor/verifikasi lokal.

## `reports/v4/original/` (keluaran asli notebook)

| Berkas | Isi |
|---|---|
| `source_audit.json` | 4 sumber: jumlah citra per split, daftar kelas |
| `class_mapping_review.json` | Usulan pemetaan dan status (`NOT_APPROVED`/`SELECTED_EXPLORATORY`) |
| `data_quality_report.json` | Mentah 20.287 → akhir 14.731; duplikat, family lintas split, alasan penolakan, hitungan kotak |
| `split_manifest.json` (9,7 MB) | 14.731 entri beku: path Kaggle, SHA-256, family, jumlah kotak. Memuat path internal |
| `rejected_examples.json` | 500 contoh penolakan (dibatasi) |
| `sampled_exif_warnings.json` | Kosong |
| `selected_run.json`, `baseline_yolo11n_args.yaml`, `baseline_yolo11n_results.csv` | Konfigurasi dan riwayat 50 epoch |
| `validation_metrics.json`, `heldout_test_metrics.json` | Metrik val/test (**jangan dicampur**) |
| `export_verification.json` | Ekspor ONNX + smoke test (bukan paritas) |
| `environment.json` | Versi Python/torch/ultralytics/GPU di Kaggle |
| `artifact_manifest.json` | SHA-256 64 artefak asli |

## Laporan impor/verifikasi lokal (`reports/v4/`)

`import_summary.json`, `import_inventory.{csv,json}`, `import_source_registry.json`, `import_collisions.json`, `import_skipped_files.json`, `archive_inventory.json`, `original_manifest_verification.json` (64 PASS), `notebook_integrity.json`, `model_inventory.json`, `checkpoint_selection.json`, `dataset_provenance.json`, `gpu_runtime_verification.json`.

Catatan: `import_summary.json` mencatat `backend_implemented:false` dan `frontend_implemented:false` **pada saat impor**; kode kini ada. Berkas asli tidak diubah.

## Aturan

- Jangan mencampur metrik dari versi/split berbeda.
- `heldout_test_metrics.json` adalah test split bawaan sumber, **bukan blind independen**.
- `runtime_verification.json` (keluaran `scripts/verify_runtime_v4.py`) belum ada.
- Tinjau isi sebelum membagikan: ada path Kaggle dan hash citra.

Interpretasi: [evaluation.md](../docs/id/evaluation.md) · Provenance: [dataset_provenance.md](../docs/id/dataset_provenance.md).
