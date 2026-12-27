# 💰 Personal Finance Tracker

**Personal Finance Tracker** adalah aplikasi pengelolaan keuangan pribadi berbasis Python yang dirancang untuk membantu pengguna mencatat pemasukan, pengeluaran, mengelola anggaran, dan memantau kondisi keuangan dengan lebih mudah.

Project ini dikembangkan sebagai sarana belajar sekaligus implementasi dasar pengembangan aplikasi menggunakan Python, mulai dari pemrograman berbasis CLI hingga Graphical User Interface (GUI).

## ✨ Fitur Utama

### 1. Dashboard
- Menampilkan ringkasan saldo keuangan.
- Menampilkan total pemasukan.
- Menampilkan total pengeluaran.
- Memberikan gambaran kondisi keuangan pengguna.

### 2. Manajemen Transaksi
- Menambahkan transaksi pemasukan.
- Menambahkan transaksi pengeluaran.
- Mengedit transaksi yang sudah dicatat.
- Menghapus transaksi.
- Menampilkan daftar transaksi.

### 3. Pencarian dan Filter
- Mencari transaksi berdasarkan nama atau kategori.
- Memfilter transaksi berdasarkan jenis transaksi.
- Memudahkan pengguna menemukan transaksi tertentu.

### 4. Budget Management
- Menentukan anggaran berdasarkan kategori.
- Memantau penggunaan anggaran.
- Menampilkan status anggaran.
- Memberikan informasi ketika anggaran habis atau melebihi batas.

### 5. Graphical User Interface (GUI)
- Tampilan desktop menggunakan CustomTkinter.
- Navigasi melalui sidebar.
- Form input transaksi.
- Pilihan kategori dan metode pembayaran melalui dropdown.
- Tampilan daftar transaksi yang lebih mudah dibaca.

### 6. Penyimpanan Data
- Menggunakan JSON untuk menyimpan data aplikasi GUI.
- Data tetap tersedia setelah aplikasi ditutup dan dibuka kembali.

## 🛠️ Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| CustomTkinter | Membangun antarmuka GUI |
| Tkinter | Komponen antarmuka desktop |
| JSON | Penyimpanan data |
| Git & GitHub | Version control dan pengelolaan source code |

## 📁 Struktur Project

```text
personal-finance/
│
├── main.py
│
├── personal_finance_gui.py
│
├── finance_data.json
│
└── README.md
```

**Keterangan:**
- `main.py` — Aplikasi Personal Finance Tracker berbasis CLI.
- `personal_finance_gui.py` — Aplikasi desktop berbasis GUI.
- `finance_data.json` — File penyimpanan transaksi dan anggaran GUI.
- `README.md` — Dokumentasi project.


## 📌 Catatan Project

Saat ini aplikasi CLI dan GUI masih menggunakan mekanisme penyimpanan data yang terpisah.

- CLI menggunakan penyimpanan data di dalam memori program.
- GUI menggunakan file JSON untuk menyimpan transaksi dan anggaran.

Karena itu, transaksi yang dibuat melalui CLI belum otomatis muncul di GUI, begitu juga sebaliknya.

## 🔮 Rencana Pengembangan

Beberapa fitur yang direncanakan untuk pengembangan selanjutnya:

- [ ] Integrasi penyimpanan data CLI dan GUI.
- [ ] Database menggunakan SQLite.
- [ ] Grafik visual pemasukan dan pengeluaran.
- [ ] Laporan keuangan harian, mingguan, dan bulanan.
- [ ] Export laporan keuangan ke Excel atau PDF.
- [ ] Sistem kategori transaksi yang dapat dikustomisasi.
- [ ] Fitur pencarian dan filter yang lebih lengkap.
- [ ] Pengembangan backend dan API.
- [ ] Integrasi AI untuk pencatatan transaksi menggunakan bahasa natural.

## 🎯 Tujuan Project

Project ini dibuat untuk menerapkan dan mengembangkan kemampuan dalam:

- Python Fundamentals.
- Object-Oriented Programming (OOP).
- GUI Development.
- Data Management.
- File Handling.
- Problem Solving.
- Software Development Workflow.

Project ini masih dalam tahap pengembangan dan akan terus diperbarui seiring bertambahnya fitur serta kemampuan teknis.

