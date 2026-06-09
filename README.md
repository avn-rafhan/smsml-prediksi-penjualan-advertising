# Proyek Akhir Membangun Sistem Machine Learning

## Dataset
### Prediksi Efektivitas Biaya Iklan terhadap Penjualan
Dataset ini digunakan untuk pembangunan model yang mencoba memahami bagaimana anggaran pemasaran di berbagai media memengaruhi total penjualan produk.

* Tautan Dataset: https://www.kaggle.com/datasets/ashydv/advertising-dataset
* Fitur Utama: Anggaran biaya iklan untuk TV, Radio, dan Newspaper.
* Tujuan: Memprediksi jumlah penjualan (Sales) berdasarkan kombinasi biaya iklan tersebut.

## Struktur Proyek
``SMSML_Nama-siswa.zip
├── Eksperimen_SML_Nama-siswa.txt
├── Membangun_model
    ├── modelling.py
    ├── modelling_tuning.py (skilled/advanced)
    ├── namadataset_preprocessing (bisa berupa file atau folder)
    ├── screenshoot_dashboard.jpg
    ├── screenshoot_artifak.jpg
    ├── requirements.txt
    ├── DagsHub.txt (berisikan tautan DagsHub jika menerapkan advanced)
├── Workflow-CI.txt
├── Monitoring dan Logging
    ├── 1.bukti_serving
    ├── 2.prometheus.yml
    ├── 3.prometheus_exporter.py
    ├── 4.bukti monitoring Prometheus (folder)
        └── 1.monitoring_<metriks>
        └── 2.monitoring_<metriks>
        └── dst (sesuaikan dengan poin yang diraih)
    ├── 5.bukti monitoring Grafana (folder)
        └── 1.monitoring_<metriks>
        └── 2.monitoring_<metriks>
        └── dst (sesuaikan dengan poin yang diraih)
    ├── 6.bukti alerting Grafana (folder)
        └── 1.rules_<metriks>
        └── 2.notifikasi_<metriks>
        └── 3.rules_<metriks>
        └── 4.notifikasi_<metriks>
        └── dst (sesuaikan dengan poin yang diraih)
    ├── 7.Inference.py
    ├── folder/file tambahan``