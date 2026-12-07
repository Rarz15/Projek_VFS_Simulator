# Projek VFS Simulator

Aplikasi ini adalah simulasi Virtual File System (VFS) berbasis Python yang meniru cara kerja sistem penyimpanan komputer di dalam satu berkas disk virtual (`disk.vfs`). Program ini hadir untuk membantu pengguna memahami cara sistem operasi mengatur struktur folder, mencatat metadata berkas, serta mengalokasikan blok data tanpa perlu menyentuh atau berisiko merusak partisi hardisk asli.

## Tampilan Aplikasi

![Tampilan Awal GUI](tampilan_awal_gui.png)

## Fitur Utama

* **Manajemen Folder dan Berkas:** Mendukung pembuatan direktori baru, navigasi antarfolder, pembuatan dokumen teks, pengubahan isi berkas, hingga penghapusan data.
* **Penyimpanan Persisten:** Seluruh perubahan data otomatis tersimpan ke dalam `disk.vfs` sehingga isi penyimpanan virtual tetap utuh meskipun aplikasi ditutup.
* **Dua Pilihan Antarmuka:** Menyediakan jendela visual (`gui.py`) yang praktis digunakan serta mode terminal berbasis perintah (`main.py`).
* **Pemantauan Kapasitas Disk:** Menampilkan rincian total kapasitas, jumlah blok yang terpakai, dan sisa ruang kosong secara langsung.

## Teknologi dan Prasyarat

* **Bahasa Pemrograman:** Python 3 (disarankan versi 3.10 atau lebih baru).
* **Sistem Operasi:** Windows, Linux, atau macOS yang mendukung lingkungan Python.
* **Pustaka Tambahan:** Tidak ada. Aplikasi ini sepenuhnya memanfaatkan modul standar bawaan Python (termasuk `tkinter` untuk antarmuka grafis) sehingga tidak membutuhkan instalasi paket eksternal.

## Cara Instalasi dan Menjalankan

1. Pastikan **Python 3** sudah terpasang di komputer.
2. Unduh atau *clone* repositori ini melalui terminal:
   ```bash
   git clone [https://github.com/Rarz15/Projek_VFS_Simulator.git](https://github.com/Rarz15/Projek_VFS_Simulator.git)
