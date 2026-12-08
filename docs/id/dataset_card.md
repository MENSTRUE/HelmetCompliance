# Dataset Card — Helmet and Number Plate Detection for Motorbike Safety v3 (subset V4)

| Bidang | Isi |
|---|---|
| Penyedia | Roboflow Universe — HELMET AND NUMBER PLATE DETECTION PROJECT |
| URL primer | <https://universe.roboflow.com/helmet-and-number-plate-detection-project/helmet-and-number-plate-detection-for-motorbike-safety-iityz> |
| Versi / tanggal akses | v3 / tanggal akses **belum tercatat** |
| Lisensi / atribusi | CC BY 4.0; atribusi wajib (lihat [provenance](dataset_provenance.md)) |
| Bentuk & jumlah sampel | Mentah: 20.287 citra (YOLOv8). Setelah audit V4: 14.731 citra (13.259 / 998 / 474) |
| Checksum SHA-256 | Paket dataset: **belum dihitung**. Manifest split V4: `5f599b5f81ea9dc1c4e08b143a478a7bc5941c280c81db0ba682ad336703203d` (`reports/v4/original/split_manifest.json`) |
| Lokasi kerja lokal | `D:\porto\100 day\Dataset_Audit_Day51_60\Day51_60_ONE_ZIP_PER_DAY\` (paket Kaggle-ready) |
| Lokasi backup kedua | **Belum tercatat** |
| Status publik/private | Sumber publik (Roboflow Universe); snapshot Kaggle: akses publik belum diperiksa |

## Tujuan dan unit pengamatan

Unit pengamatan: satu citra dengan nol atau lebih kotak pembatas. Label berasal dari **anotasi manual pihak ketiga** (bukan ground truth yang diverifikasi proyek ini). Target V4: `helmet` (kotak pada pengendara/kepala berhelm) dan `no_helmet`. Batas fisik kotak (kepala vs kepala+tubuh) **belum diverifikasi manusia** (`ontology_human_verified: false`).

## Struktur dan persiapan

Struktur sumber: `<split>/images/*.jpg` + `<split>/labels/*.txt` + `data.yaml`. Persiapan (notebook langkah 06, `reports/v4/original/split_manifest.json`):

- Pemetaan kelas `{1→0 helmet, 2→1 no_helmet}`; kotak `bike`/`number-plate` dibuang dari label (tidak dijadikan background).
- Citra yang hanya berisi kelas non-target ditolak (309); label ≠ 5 kolom ditolak (199).
- Salin ke `prepared/` dengan nama `<sha256>.<ext>` dan verifikasi hash setelah salin.

## Audit dan split

| Pemeriksaan | Hasil |
|---|---|
| Duplikat persis (SHA-256) dibuang | 429 |
| Duplikat persis lintas split | 0 grup |
| Konflik anotasi pada citra identik | 0 grup |
| *Filename family* lintas split (heuristik nama Roboflow) | 772 grup; 4.619 citra dibuang |
| Deduplikasi perceptual | **Tidak dilakukan** |
| Split | Split bawaan sumber dipertahankan: train 13.259 / val 998 / test 474 |
| Distribusi kotak (`helmet` / `no_helmet`) | train 30.872 / 13.925 · val 2.375 / 1.302 · test 1.174 / 605 |

## Batasan dan lisensi

- Lisensi CC BY 4.0 mensyaratkan atribusi; sumber lain belum diverifikasi.
- Domain: satu sumber; kondisi kamera, negara, dan pencahayaan tidak dikarakterisasi.
- Frame video dari sumber yang sama dapat muncul di beberapa split (contoh nama `frame_10_577_jpg` ada pada grup lintas split); pembuangan berbasis nama tidak menjamin tidak ada kebocoran scene.
- Citra memuat orang dan pelat kendaraan: pertimbangkan privasi sebelum menayangkan contoh.

## Cara memulihkan dataset

Cek disk lokal → backup kedua → Kaggle `wafabila/day-51-dataset` → Roboflow v3 (YOLOv8). Validasi jumlah 17.742 / 1.690 / 855 dan urutan kelas sebelum training. Detail: [dataset_provenance.md](dataset_provenance.md).
