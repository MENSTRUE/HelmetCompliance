# AGENTS.md — Aturan Operasional untuk Coding Agent

Aturan ini bersifat operasional. Aturan khusus komponen ([backend](backend/AGENTS.md), [frontend](frontend/AGENTS.md)) melengkapi, bukan menggantikan, dokumen ini.

## 1. Konteks proyek

HelmetCompliance adalah Day 51 dari 100 Days of Projects: detektor `helmet`/`no_helmet` (YOLO11n V4) + API FastAPI + antarmuka React. Status: **prototipe riset lokal**. Tujuan: portofolio yang dapat diaudit dan dijalankan ulang. Eksperimen V4 **harus dipertahankan**; jangan melatih ulang tanpa alasan teknis terdokumentasi.

## 2. Prioritas sumber kebenaran

1. Notebook V4 terjalankan (`notebooks/v4/`).
2. Laporan asli (`reports/v4/original/`) dan manifest hash.
3. Checkpoint terverifikasi dan SHA-256-nya (`docs/registri/REGISTRI_MODEL.csv`).
4. Implementasi nyata dan hasil tes.
5. Dokumentasi (termasuk `docs/id/audit_klaim.md`).

Bila ada pertentangan, tuliskan secara eksplisit; jangan menyelaraskan dengan mengarang bukti.

## 3. Invarian sistem berkas

Pertahankan direktori root: `notebooks/`, `models/`, `reports/`, `assets/`, `backend/`, `frontend/`, `docs/`, `scripts/`. Jangan membuat `datasets/`. Jangan mengganti nama/menghapus direktori tanpa persetujuan. Jangan menimpa artefak tanpa memeriksa isinya. Jangan membuat kode/notebook kosong. Laporan di `reports/v4/original/` bersifat **hanya-baca** (bukti).

## 4. Before–Now–Next

- **Before:** V3 multi-sumber dikesampingkan; sumber dataset diaudit.
- **Now:** V4 single-source selesai; artefak diimpor (64/64 hash); backend + frontend ada; test backend (mock) lulus; build frontend lulus; checkpoint **tidak ada di Git**.
- **Next:** arsip checkpoint terverifikasi, pilih lisensi, tes inferensi nyata di lingkungan bersih, verifikasi ontologi, evaluasi eksternal (lihat [roadmap](README.md#roadmap)).

## 5. Dataset dan provenance

Catat URL asli, versi tepat, lisensi, atribusi, tanggal akses (bila ada), checksum. Jangan meng-commit dataset mentah atau citra sumber yang belum ditinjau. Jangan menggabungkan ontologi yang tidak kompatibel. Dokumentasikan keterbatasan audit duplikat. Sumber yang dipakai V4 hanya sumber D (lihat [dataset_provenance.md](docs/id/dataset_provenance.md)). Isi `docs/registri/REGISTRI_DATASET.csv` setiap ada perubahan.

## 6. Model dan checkpoint

Pertahankan urutan kelas `{0: helmet, 1: no_helmet}` dan garis keturunan checkpoint. Verifikasi input, preprocessing, output, dan SHA-256 (`09e688d25d9ff7ac85ba85e4f5b06a71b59246cf1cee5779f0463c282b07560f`) sebelum memakainya. Jangan mengklaim paritas ONNX tanpa verifikasi nyata. Jangan meng-commit `.pt`/`.onnx` tanpa persetujuan eksplisit (lisensi AGPL-3.0 Ultralytics dan keputusan distribusi pending). Muat model hanya dari sumber tepercaya (pickle).

## 7. Reproducibility dan kebocoran

Jangan memakai hasil test untuk memilih model, ambang, atau hyperparameter. Jangan mencampur metrik val dan test. Jangan mengklaim test sebagai blind independen. Catat seed dan versi library. Jangan mengubah split beku (`split_manifest.json`).

## 8. Integritas ilmiah

Bedakan: implemented / planned, verified / assumed, validation / test, inferensi berhasil / prediksi benar, prototipe / production. Jangan menyatakan label `no_helmet` sebagai pelanggaran hukum. Jangan menulis angka yang tidak ada di artefak (`Belum dievaluasi` bila belum ada).

## 9. Backend, frontend, API

- FastAPI modular, validasi citra dan dimensi, kontrak inferensi eksplisit, latensi nyata, penanganan error, tes API.
- Frontend harus terhubung ke backend nyata; tampilkan loading/error/empty state; jangan memalsukan hasil inferensi; tetap responsif dan dapat diakses.
- **Kontrak API** (`/health`, `/api/v1/model`, `/api/v1/predict`) adalah publik: ubah bersama `backend/app/schemas`, `frontend/src/types`, tes, [model_card.md](docs/id/model_card.md), dan README dalam satu perubahan.

## 10. Keamanan dan privasi

Jangan commit secret, kredensial, data privat, atau `.env`. Tinjau privasi citra unggahan dan metadata. Jangan mengikat server ke `0.0.0.0` tanpa autentikasi, batas ukuran, dan rate limit. Tidak ada penyimpanan citra unggahan.

## 11. Pengujian

Backend: `cd backend; .\.venv\Scripts\python.exe -m pytest -q` (saat ini 5 test, mock). Frontend: `npm ci; npm run build`. Perubahan perilaku harus disertai tes. Tes tidak boleh mengklaim inferensi nyata bila memakai mock. Tulis hasil tes yang **benar-benar dijalankan**.

## 12. Sinkronisasi dokumentasi

Setiap perubahan kode/kontrak/metrik/struktur memperbarui: `README.md`, `docs/id/*`, komponen terkait, `docs/registri/*`, dan `docs/id/audit_klaim.md`. Bahasa utama: **Indonesia** (`docs/id/` lengkap). `docs/en/` saat ini ringkasan; bila diperluas, cakupannya harus setara. Gambar memakai path relatif yang valid; periksa seluruh tautan sebelum commit.

## 13. Aturan bukti aset

Hanya aset dari eksekusi nyata. Jangan membuat grafik/prediksi/screenshot palsu atau placeholder sebagai bukti. Catat asal dan lisensi sebelum menayangkan sampel dataset pihak ketiga.

## 14. Definition of Done

- Artefak asli terverifikasi (hash).
- Kontrak model terverifikasi.
- Tes backend dijalankan; build frontend dijalankan.
- Inferensi nyata diuji pada lingkungan bersih (atau ditandai belum).
- Keterbatasan terdokumentasi; dokumentasi sinkron.
- Registri diperbarui; backup kedua tercatat.
- Git diff ditinjau; tidak ada secret/biner besar tak ditinjau.

## 15. Git hygiene

Commit terfokus, pesan profesional (mis. `docs: ...`, `fix: ...`). Jangan force push tanpa otorisasi. Jangan membuang perubahan yang ada secara diam-diam. `.gitignore` memblokir `*.pt`, `*.onnx`, `*.zip`; jangan melonggarkannya tanpa keputusan.

## 16. Tindakan terlarang

Mengarang metrik/dataset/URL/tautan unduhan; menimpa `reports/v4/original/`; melatih ulang diam-diam; mengganti urutan kelas; menyimpan secret; mengklaim "production-ready"; menghapus dokumen lama tanpa memindahkan informasi valid.

## 17. Daftar periksa perubahan

- [ ] Struktur root tidak berubah
- [ ] Kontrak API dan skema sinkron
- [ ] Tes relevan dijalankan dan hasil dicatat
- [ ] README/docs/registri diperbarui
- [ ] Tautan dan gambar valid
- [ ] Klaim tidak melebihi bukti
- [ ] Tidak ada secret/model/dataset yang ter-stage
