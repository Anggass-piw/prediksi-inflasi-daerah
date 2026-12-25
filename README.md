# prediksi-inflasi-daerah

Prakiraan inflasi daerah dari IHK bulanan provinsi: uji stasioneritas ADF, model SARIMA musiman, evaluasi MAPE, dan laporan grafik 6 bulan ke depan.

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
