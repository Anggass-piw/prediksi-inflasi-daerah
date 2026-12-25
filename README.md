# prediksi-inflasi-daerah

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Ekonomi%20%26%20UMKM-EC4899?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Prakiraan inflasi daerah dari IHK bulanan provinsi: uji stasioneritas ADF, model SARIMA musiman, evaluasi MAPE, dan laporan grafik 6 bulan ke depan.

![Preview prediksi-inflasi-daerah](assets/preview.png)

## Struktur Proyek

```
prediksi-inflasi-daerah/
├── .gitignore
├── requirements.txt
├── data/
│   ├── ihk_provinsi.csv
├── src/
│   ├── forecast_report.py
│   ├── sarima_model.py
│   ├── stationarity_test.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/stationarity_test.py
python src/sarima_model.py
python src/forecast_report.py
```

Grafik prakiraan tersimpan di `inflasi_forecast.png`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
