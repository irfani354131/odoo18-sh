## Odoo 18 — x_productivity Module
Module ini mencatat produktivitas harian karyawan dan otomatis menghitung total per hari & bulan dalam satuan kilogram (kg).

### Odoo Version
- Developed & tested on Odoo 18.0 Community

### Key Features
- CRUD record produktivitas harian
- Auto aggregate `productivity_today` dan `productivity_this_month`
- Konversi total otomatis ke kg
- Pivot view untuk analisis data
- Akses user normal: create/read/update/delete

### Design Notes
Menggunakan computed stored field di `hr.employee` untuk efisiensi performa dan sinkronisasi otomatis saat record productivity berubah.
