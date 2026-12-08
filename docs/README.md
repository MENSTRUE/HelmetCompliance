# Indeks Dokumentasi — HelmetCompliance

Bahasa utama: **Indonesia** (`docs/id/`, lengkap). `docs/en/` berisi ringkasan English; dokumen detail English belum setara (lihat [en/README.md](en/README.md)).

## Hierarki sumber kebenaran

1. Notebook terjalankan dan laporan asli (`notebooks/v4/`, `reports/v4/original/`)
2. Manifest hash dan registri ([`registri/`](registri/))
3. Kode dan hasil tes
4. Dokumentasi ini ([README utama](../README.md) → `docs/id/`)

## Peta dokumen (Indonesia)

| Kebutuhan | Dokumen |
|---|---|
| Gambaran umum, hasil, cara jalan | [../README.md](../README.md) |
| Sumber dataset, versi, lisensi, cara mendapatkan ulang | [dataset_provenance.md](id/dataset_provenance.md), [dataset_card.md](id/dataset_card.md) |
| Alur riset dan preprocessing | [methodology.md](id/methodology.md) |
| Eksperimen dan pemilihan champion | [experiments.md](id/experiments.md) |
| Metrik, confusion matrix, batas klaim | [evaluation.md](id/evaluation.md) |
| Model, checksum, kontrak inferensi | [model_card.md](id/model_card.md) |
| Arsitektur, konfigurasi, tes | [architecture.md](id/architecture.md) |
| Menjalankan ulang tanpa/dengan training | [reproducibility.md](id/reproducibility.md) |
| Menjalankan lokal, keamanan, kesiapan | [deployment.md](id/deployment.md) |
| Masalah umum | [troubleshooting.md](id/troubleshooting.md) |
| Keterbatasan, risiko, lisensi | [limitations.md](id/limitations.md) |
| Backup dan pemulihan | [pemulihan_dan_backup.md](id/pemulihan_dan_backup.md) |
| Status gerbang kualitas | [quality_gate.md](id/quality_gate.md) |
| Audit klaim dan ketidaksesuaian | [audit_klaim.md](id/audit_klaim.md) |
| Registri dataset dan model (CSV) | [registri/REGISTRI_DATASET.csv](registri/REGISTRI_DATASET.csv), [registri/REGISTRI_MODEL.csv](registri/REGISTRI_MODEL.csv) |

README komponen: [backend](../backend/README.md) · [frontend](../frontend/README.md) · [models](../models/README.md) · [notebooks](../notebooks/README.md) · [reports](../reports/README.md) · [assets](../assets/README.md) · [scripts](../scripts/README.md). Aturan agent: [../AGENTS.md](../AGENTS.md).
