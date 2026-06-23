# 📚 Sistem Manajemen Perpustakaan (Pustaka Jaya)

Aplikasi desktop manajemen perpustakaan terpadu yang dibangun menggunakan bahasa pemrograman **Python** dengan antarmuka grafis (**GUI**) berbasis **Tkinter** dan sistem basis data relasional lokal **SQLite**.

Aplikasi ini dirancang untuk memudahkan pengelolaan data buku, data anggota, serta transaksi peminjaman dan pengembalian buku di perpustakaan secara efisien dengan tampilan antarmuka yang modern.

---

## 🚀 Panduan Setup Awal (Clone ke Perangkat Baru)

Ikuti langkah-langkah di bawah ini untuk menjalankan proyek ini di perangkat (device) baru Anda:

### 1. Prasyarat Sistem (Prerequisites)
Pastikan perangkat Anda sudah terinstal:
* **Python 3.8 atau versi lebih baru**. Anda dapat mengunduhnya di [python.org](https://www.python.org/).
* **Tkinter** (Pustaka GUI bawaan Python).
  * **Windows & macOS**: Tkinter biasanya sudah terinstal secara otomatis bersama penginstalan Python resmi.
  * **Linux (Ubuntu/Debian)**: Jika belum ada, instal via terminal dengan perintah:
    ```bash
    sudo apt-get install python3-tk
    ```

### 2. Langkah Instalasi & Menjalankan Aplikasi

#### Langkah A: Clone atau Salin Proyek
Silakan clone repositori ini atau salin folder proyek ke komputer Anda, lalu buka terminal/command prompt (CMD) atau PowerShell di folder utama proyek (`Projek UAS`).

#### Langkah B: Membuat Virtual Environment (Opsional tetapi Direkomendasikan)
Untuk menjaga lingkungan Python Anda tetap bersih dan terisolasi, buat virtual environment di folder utama:

* **Windows:**
  ```powershell
  python -m venv venv
  .\venv\Scripts\activate
  ```
* **macOS / Linux:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

#### Langkah C: Masuk ke Folder Aplikasi & Jalankan
1. Masuk ke direktori aplikasi `Sistem Manajemen Perpustakaan`:
   ```bash
   cd "Sistem Manajemen Perpustakaan"
   ```
2. Jalankan aplikasi menggunakan perintah berikut:
   * **Windows / macOS / Linux:**
     ```bash
     python main.py
     ```
     *(atau `python3 main.py` jika perintah `python` merujuk ke Python versi lama)*

> [!NOTE]
> Saat pertama kali dijalankan, sistem akan mendeteksi apakah database SQLite (`library.db`) sudah ada. Jika belum, sistem akan secara otomatis membuat file database baru, menginisialisasi tabel-tabel, serta menambahkan akun admin default ke dalam folder `Sistem Manajemen Perpustakaan/database/`.

---

## 🔑 Informasi Login Default

Untuk masuk ke aplikasi pertama kali, gunakan akun administrator default berikut:

* **Username:** `admin`
* **Password:** `admin123`

---

## 📁 Struktur Folder Proyek

Berikut adalah gambaran struktur folder dari aplikasi ini untuk membantu navigasi kode Anda:

```text
Sistem Manajemen Perpustakaan/
│
├── main.py                 # File utama untuk menjalankan aplikasi
│
├── controllers/            # Berisi logika bisnis dan query database
│   ├── auth.py             # Logika verifikasi login admin
│   ├── anggota.py          # CRUD data anggota
│   ├── buku.py             # CRUD data buku
│   └── peminjaman.py       # Logika transaksi peminjaman & pengembalian
│
├── database/               # Berisi koneksi database dan skema tabel
│   ├── connection.py       # Inisialisasi DB, migrasi, dan fungsi koneksi
│   └── library.db          # File database SQLite (dibuat otomatis jika belum ada)
│
└── views/                  # Berisi antarmuka grafis (GUI) berbasis Tkinter
    ├── style.py            # Konfigurasi tema warna, font, dan custom widgets
    ├── login.py            # Halaman login admin
    ├── dashboard.py        # Halaman utama dashboard (navigasi)
    ├── anggota.py          # Tampilan manajemen data anggota
    ├── buku.py             # Tampilan manajemen data buku
    └── peminjaman.py       # Tampilan transaksi peminjaman/pengembalian
```

---

## ✨ Fitur Utama Aplikasi

1. **Autentikasi Admin**: Secure login untuk mengakses dashboard perpustakaan.
2. **Manajemen Buku (CRUD)**: Menambah, mengubah, mencari, dan menghapus data buku beserta jumlah stok yang tersedia.
3. **Manajemen Anggota (CRUD)**: Menambah, mengubah, mencari, dan menghapus data anggota perpustakaan.
4. **Transaksi Peminjaman & Pengembalian**:
   * Pencatatan peminjaman buku oleh anggota secara real-time.
   * Proses pengembalian buku dengan kalkulasi otomatis untuk update stok buku.
5. **Modern Flat UI**: Tampilan antarmuka yang bersih dengan penyesuaian warna (palette), tombol dengan efek hover, input field rounded, serta tabel data (Treeview) yang rapi.
