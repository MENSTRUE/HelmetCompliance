# Backup dan Disaster Recovery — HelmetCompliance

> Prinsip: **dokumentasi bukan backup.** Repo GitHub hanya menyimpan kode, laporan, plot, dan notebook. Checkpoint dan dataset **tidak** ada di Git (`.gitignore` memblokir `*.pt`, `*.onnx`, `*.zip`). Kehilangan arsip lokal tanpa backup kedua berarti harus memulihkan dari Kaggle atau melatih ulang.

## 1. Inventaris artefak dan status backup

| Artefak | Identitas | Lokasi diketahui | Backup kedua | Status |
|---|---|---|---|---|
| Kode + dokumentasi + laporan + plot | commit `7b19630` | GitHub `MENSTRUE/HelmetCompliance` | GitHub = salinan terpisah dari disk lokal | **PASS** |
| `best.pt` | 5.492.890 B · SHA-256 `09e688d25d9ff7ac85ba85e4f5b06a71b59246cf1cee5779f0463c282b07560f` | Hanya tercatat di laporan impor; **path lokal tidak tercatat** | **UNKNOWN** | **Belum terpulihkan terverifikasi** |
| `best.onnx` | 10.624.999 B · SHA-256 `450400e774961a24e71f56a55f4c45f67e3308d2e769d3e1e4fb0f6765c9baa6` | idem | **UNKNOWN** | idem |
| Arsip riset impor | `Day51_HelmetCompliance_V4_Research_Artifacts.zip` · 44.911.830 B · SHA-256 `007dfdc16f301ecde09787df2284d543ff9bc915a6497771c7df4c93dfab4a53` | Lokal (path **tidak tercatat**) | **UNKNOWN** | **Belum terverifikasi** |
| Notebook asli | Kaggle `wafabila/helmetcompliance`; salinan di repo | Repo (SHA-256 `69c93dac2204b0a702d66aaa3ec4ebba4e12daa730b916dde01efddd273b4304`) | Repo | **PASS** (salinan); akses publik Kaggle belum diperiksa |
| Dataset kerja | Kaggle `wafabila/day-51-dataset`; paket lokal `Day51_KAGGLE_FLAT.zip`/`SHORTPATH.zip` | `D:\porto\100 day\Dataset_Audit_Day51_60\Day51_60_ONE_ZIP_PER_DAY\` | Kaggle (belum dipastikan privat/publik) | **PARSIAL** |
| Dataset sumber asli | Roboflow v3 | `Environment_Datasets\Day51_60_Source_Archives\` (dugaan) | Roboflow Universe | **PARSIAL** |

## 2. Urutan pemulihan

1. **Disk lokal.** Cari `best.pt` dan arsip riset:
   ```powershell
   Get-ChildItem D:\ -Recurse -Include best.pt,champion_best.pt,Day51_HelmetCompliance_V4_Research_Artifacts.zip -ErrorAction SilentlyContinue |
     Select-Object FullName, Length, @{n='SHA256';e={(Get-FileHash $_.FullName -Algorithm SHA256).Hash.ToLower()}}
   ```
   Cocokkan ukuran dan SHA-256 dengan tabel di atas.
2. **Backup kedua** (harus dibuat — lihat bagian 3).
3. **Output notebook Kaggle** `wafabila/helmetcompliance`: notebook menulis `/kaggle/working/helmet_day51_v4/artifacts/best.pt`, `best.onnx`, manifest, dan ZIP kecil. Periksa tab *Output* versi notebook; ketersediaan **belum diverifikasi** pada audit.
4. **Unduh ulang** dataset dari sumber (Roboflow v3) bila data hilang.
5. **Training ulang** (Jalur B di [reproducibility.md](reproducibility.md)) — opsi terakhir; hasil tidak dijamin identik.

## 3. Membuat backup kedua (rekomendasi tindakan)

```powershell
# a) Kumpulkan artefak pada satu folder dan hitung checksum
$dst = 'E:\Backup\HelmetCompliance_V4'   # ganti ke perangkat/layanan LAIN selain disk kerja
New-Item -ItemType Directory -Force $dst | Out-Null
Copy-Item "<LOKASI>\best.pt","<LOKASI>\best.onnx","<LOKASI>\Day51_HelmetCompliance_V4_Research_Artifacts.zip" $dst
Get-ChildItem $dst -File | ForEach-Object { "$((Get-FileHash $_.FullName -Algorithm SHA256).Hash.ToLower())  $($_.Name)" } | Set-Content "$dst\SHA256SUMS.txt"

# b) Bandingkan dengan nilai terdaftar
Get-Content "$dst\SHA256SUMS.txt"
```

Pilihan distribusi model (keputusan pemilik; **belum dilakukan**):

| Opsi | Kapan cocok | Catatan |
|---|---|---|
| Simpan di perangkat/penyimpanan awan privat | Aman dan cepat | Pastikan salinan di ≥2 lokasi dan uji pemulihan |
| GitHub Release | Ingin unduhan resmi versi tertentu | `.pt` 5,5 MB jauh di bawah batas 100 MiB Git; Release terpisah dari riwayat Git. Putuskan lisensi dulu (AGPL-3.0 Ultralytics) |
| Commit ke Git (`git add -f`) | Ingin clone langsung jalan | Perlu mengubah aturan `.gitignore`; pertimbangkan Git LFS; jangan lakukan tanpa persetujuan |

Jangan menulis tautan unduhan di dokumentasi sebelum file benar-benar diunggah dan diuji (`Invoke-WebRequest` + `Get-FileHash`).

## 4. Skenario kegagalan

| Skenario | Dampak | Langkah |
|---|---|---|
| Laptop rusak/ganti | Kehilangan data lokal, termasuk checkpoint dan paket dataset | Clone repo; ambil checkpoint dari backup kedua; bila tidak ada → Kaggle output → latih ulang |
| `best.pt` terhapus | Backend `model_ready:false` | Pulihkan dan verifikasi SHA-256; bila hanya ONNX ada, server belum bisa memakainya (servis ONNX tidak diimplementasikan) |
| Dataset hilang | Tidak bisa melatih ulang; inferensi tetap bisa | Kaggle dataset → Roboflow v3 (YOLOv8) → validasi jumlah 17.742/1.690/855 |
| Akun Kaggle/Roboflow tidak dapat diakses | Jalur unduh terputus | Andalkan backup lokal kedua; catat prosedur akses tanpa menyimpan token |
| Dependency lama tidak dapat dipasang | Backend tidak berjalan | Pasang versi tercatat (ultralytics 8.4.229, torch sesuai OS); buat `requirements.lock.txt` setelah uji berhasil |
| Repo GitHub terhapus | Kehilangan dokumentasi | Salinan lokal git + `git bundle`: `git bundle create HelmetCompliance.bundle --all` |

## 5. Uji pemulihan (lakukan berkala)

1. Salin repo ke folder baru; pasang checkpoint dari backup; cocokkan SHA-256.
2. Buat venv baru; `pip install -r backend\requirements.txt`; `pytest -q`.
3. Jalankan backend; `/health` → `model_ready:true`; unggah satu citra nyata.
4. Catat hasil, tanggal, dan perubahan prosedur pada [quality_gate.md](quality_gate.md). **Uji ini belum pernah dilakukan.**

## 6. Setelah pulih

Perbarui [`REGISTRI_MODEL.csv`](../registri/REGISTRI_MODEL.csv) dan [`REGISTRI_DATASET.csv`](../registri/REGISTRI_DATASET.csv): lokasi backup baru, tanggal uji, dan prosedur yang ternyata tidak bekerja.
