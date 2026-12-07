# Projek VFS Simulator

Aplikasi ini adalah simulasi Virtual File System (VFS) berbasis Python yang meniru cara kerja sistem penyimpanan pada komputer modern. Seluruh data, folder, dan berkas yang dibuat pengguna tidak disimpan langsung ke hardisk asli, melainkan dikelola di dalam satu berkas disk virtual bernama `disk.vfs`.

Projek ini dibuat untuk mempermudah pemahaman mengenai cara sistem operasi mengatur alokasi ruang, mencatat metadata berkas, serta membaca maupun menulis blok data secara terstruktur tanpa berisiko merusak partisi penyimpanan utama.

## Tampilan Aplikasi

![Tampilan Awal GUI](tampilan_awal_gui.png)

## Fitur Utama

* **Pengelolaan Direktori dan Berkas:** Mendukung pembuatan folder baru, perpindahan lokasi direktori, pembuatan dokumen teks, pengubahan isi berkas, hingga penghapusan data.
* **Penyimpanan Persisten:** Seluruh aktivitas dan perubahan struktur data langsung tersimpan ke dalam `disk.vfs` sehingga isi penyimpanan tetap utuh meskipun aplikasi ditutup.
* **Dua Pilihan Antarmuka:** Menyediakan jendela grafis (`gui.py`) untuk navigasi visual yang praktis dan mode baris perintah (`main.py`) bagi pengguna yang terbiasa dengan lingkungan terminal.
* **Pemantauan Kapasitas:** Menghitung dan menampilkan informasi penggunaan ruang penyimpanan virtual secara langsung berdasarkan jumlah blok yang terpakai.

## Cara Kerja Sistem

Sistem dibagi menjadi tiga lapisan utama agar alur pemrosesan data tetap rapi dan mudah dikembangkan:

1. **Lapisan Antarmuka (`gui.py` dan `main.py`):** Menerima interaksi pengguna, baik melalui klik tombol di layar maupun ketikan teks di terminal, lalu meneruskannya ke pengolah perintah.
2. **Lapisan Logika Berkas (`commands.py` dan `filesystem.py`):** Memvalidasi perintah, mengatur hierarki folder, mencatat informasi kepemilikan maupun ukuran berkas, serta menentukan letak penyimpanan data.
3. **Lapisan Penyimpanan Fisik (`storage.py` dan `config.py`):** Mengubah data menjadi potongan blok biner sesuai ukuran yang ditentukan dan menuliskannya ke dalam berkas `disk.vfs`.

## Daftar Perintah Mode Terminal

Saat menjalankan mode terminal (`main.py`), pengguna dapat memakai sejumlah perintah dasar berikut:

| Perintah | Contoh Penggunaan | Fungsi |
| :--- | :--- | :--- |
| `help` | `help` | Menampilkan panduan singkat seluruh perintah yang tersedia. |
| `ls` | `ls` | Melihat daftar folder dan berkas pada direktori aktif. |
| `mkdir` | `mkdir tugas_kuliah` | Membuat folder baru di dalam lokasi saat ini. |
| `cd` | `cd tugas_kuliah` | Berpindah masuk ke folder tujuan atau kembali ke folder sebelumnya (`cd ..`). |
| `touch` | `touch catatan.txt` | Membuat berkas kosong baru. |
| `write` | `write catatan.txt Isi teks` | Menuliskan atau memperbarui isi teks ke dalam berkas. |
| `cat` | `cat catatan.txt` | Membaca dan menampilkan isi dari sebuah berkas. |
| `rm` | `rm catatan.txt` | Menghapus berkas atau folder yang sudah tidak digunakan. |
| `info` | `info` | Melihat rincian kapasitas total, ruang terpakai, dan sisa ruang disk virtual. |
| `exit` | `exit` | Menyimpan sesi terakhir dan menutup program. |

## Teknologi dan Prasyarat

* **Bahasa Pemrograman:** Python 3 (disarankan versi 3.10 ke atas).
* **Sistem Operasi:** Dapat dijalankan di Windows, Linux, maupun macOS.
* **Pustaka Tambahan:** Tidak memerlukan paket eksternal apa pun. Seluruh fitur—termasuk tampilan grafis menggunakan `tkinter`—memanfaatkan pustaka standar bawaan Python.

## Cara Instalasi dan Menjalankan

1. Pastikan **Python 3** sudah terpasang di komputer.
2. Unduh atau *clone* repositori ini melalui terminal:
   ```bash
   git clone [https://github.com/Rarz15/Projek_VFS_Simulator.git](https://github.com/Rarz15/Projek_VFS_Simulator.git)
3. Masuk Ke Folder Projek 
   cd Projek_VFS_Simulator
4. Jalankan program sesuai mode yang diinginkan:
   Membuka Tampilan Grafis (GUI):
   python gui.py
   Membuka Mode Terminal (CLI):
   python main.py

## Struktur Folder
   Projek_VFS_Simulator/
├── dokumentasi/                  
│   ├── 01_analisis_kebutuhan.md
│   ├── 02_perancangan_sistem.md
│   ├── 03_implementasi_tahap_1.md
│   ├── 04_implementasi_tahap_2.md
│   └── 05_implementasi_tahap_3.md
├── config.py                     
├── storage.py
├── filesystem.py                 
├── commands.py                   
├── gui.py                        
├── main.py                       
├── disk.vfs                      
└── tampilan_awal_gui.png         
