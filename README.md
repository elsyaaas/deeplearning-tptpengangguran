# Pengelompokan Provinsi Berdasarkan TPT 2024–2025 (K-Means)

Mengelompokkan 38 provinsi Indonesia berdasarkan Tingkat Pengangguran Terbuka (TPT)
Februari dan Agustus ke dalam 3 kategori: **Rendah, Sedang, Tinggi**.
Data tahun 2024 dan 2025 digabung dalam satu model.

## Isi folder
| File | Fungsi |
|---|---|
| `colab_data_pert_11_gabungan_2024_2025.ipynb` | Notebook Colab (analisis + pembuatan model), gabungan 2024 dan 2025 |
| `deeplearning.py` | Ekspor kode notebook ke file .py |
| `train_model.py` | Training model di komputer lokal dari file Excel di folder `data/` |
| `app.py` | Aplikasi Streamlit |
| `index.html` | Versi web mandiri (tanpa server), cukup dibuka di browser |
| `requirements.txt` | Dependensi Python |
| `data/` | File Excel TPT (sudah berisi 2024; tambahkan 2025) |

## Cara 1: Colab
1. Buka notebook di Google Colab.
2. Jalankan cell unggah dan pilih **dua file Excel sekaligus** (TPT 2025 dan 2024).
3. Jalankan semua cell. Di akhir, unduh `model_tpt_kmeans.joblib`,
   `hasil_clustering_tpt_2024_2025.csv`, dan `app.py`.

## Cara 2: Lokal (untuk Streamlit)
1. Taruh file Excel TPT 2025 di folder `data/` (di samping file 2024).
   Tahun dibaca otomatis dari isi file atau nama file.
2. `pip install -r requirements.txt`
3. `python train_model.py`
   (atau `python train_model.py "file_2025.xlsx" "file_2024.xlsx"`)
4. `streamlit run app.py`

## Deploy ke Streamlit Community Cloud
Upload ke satu repository GitHub:
`app.py`, `requirements.txt`, `model_tpt_kmeans.joblib`, `hasil_clustering_tpt_2024_2025.csv`.
Lalu pilih repository, branch, dan main file `app.py`.

## Versi web (index.html)
Buka `index.html` di browser (butuh internet untuk memuat pembaca Excel dan font).
Klik **Browse files** untuk mengunggah file Excel 2025 dan/atau 2024, atau
**Pakai data 2024 bawaan**. Model dilatih ulang langsung di browser.
Hasil K-Means di sini dihitung dengan JavaScript, jadi bisa sedikit berbeda dari scikit-learn.

## Format file Excel
Kolom 1 provinsi, kolom 2 TPT Februari, kolom 3 TPT Agustus, data mulai baris ke-5,
dan tahun tercantum di salah satu dari 4 baris pertama (mis. `2024`).
Baris `INDONESIA` diabaikan.
