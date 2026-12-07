# Projek VFS Simulator

Simulator **Virtual File System (VFS)** berbasis Python yang mendukung antarmuka **Command Line Interface (CLI)** dan **Graphical User Interface (GUI)**. Program ini mensimulasikan cara kerja sistem berkas—mulai dari alokasi blok data, manajemen direktori hierarkis, hingga penyimpanan persisten di atas sebuah file disk virtual biner (`disk.vfs`).

---

## Tampilan Antarmuka (GUI)

> *Catatan: Pastikan file gambar `tampilan_awal_gui.png` sudah diunggah ke folder utama repositori agar gambar di bawah ini tampil otomatis.*

![Tampilan Awal GUI VFS Simulator](tampilan_awal_gui.png)

---

## Fitur Utama

* **Dual Interface (CLI & GUI):** Dapat dijalankan melalui terminal interaktif (`main.py`) maupun antarmuka grafis (`gui.py`).
* **Manajemen Sistem Berkas Lengkap:** Mendukung pembuatan, navigasi, pembacaan, penulisan, pemindahan, dan penghapusan file maupun direktori virtual.
* **Penyimpanan Persisten:** Seluruh struktur metadata dan isi berkas disimpan secara biner ke dalam file `disk.vfs` melalui lapisan manajemen blok (`storage.py`).
* **Arsitektur Modular:** Pemisahan kode yang jelas antara konfigurasi, lapisan penyimpanan fisik, logika sistem berkas, parser perintah, dan antarmuka pengguna.

---

## Struktur Projek

```text
Projek_VFS_Simulator/
├── dokumentasi/                  # Dokumentasi tahapan pengembangan (SDLC)
│   ├── 01_analisis_kebutuhan.md
│   ├── 02_perancangan_sistem.md
│   ├── 03_implementasi_tahap_1.md
│   ├── 04_implementasi_tahap_2.md
│   └── 05_implementasi_tahap_3.md
├── .gitignore                    # Daftar file/folder yang diabaikan oleh Git
├── config.py                     # Konstanta dan pengaturan dasar sistem VFS
├── storage.py                    # Operasi baca/tulis blok biner pada disk.vfs
├── filesystem.py                 # Logika inti struktur inode, direktori, dan berkas
├── commands.py                   # Parser dan eksekutor perintah terminal VFS
├── gui.py                        # Antarmuka grafis (GUI) simulator VFS
├── main.py                       # Entry point program utama (mode CLI)
└── tampilan_awal_gui.png         # Tangkapan layar tampilan awal aplikasi GUI
```

---

## Persyaratan Sistem

* **Python 3.8** atau versi lebih baru.
* Modul standar Python (seperti `tkinter` untuk menjalankan `gui.py` tanpa perlu instalasi pustaka eksternal tambahan).

---

## Cara Menjalankan Program

1. **Clone atau unduh repositori ini:**
   ```bash
   git clone https://github.com/Rarz15/Projek_VFS_Simulator.git
   cd Projek_VFS_Simulator
   ```

2. **Jalankan program sesuai mode yang diinginkan:**
   * **Mode Antarmuka Grafis (GUI):**
     ```bash
     python gui.py
     ```
   * **Mode Terminal Interaktif (CLI):**
     ```bash
     python main.py
     ```

---

## Daftar Perintah Dasar (Mode CLI)

Di dalam terminal simulator (`main.py`), gunakan perintah-perintah berikut untuk mengelola sistem berkas virtual *(sesuaikan dengan daftar perintah pada `commands.py`)*:

| Perintah | Contoh Penggunaan | Fungsi |
| :--- | :--- | :--- |
| `help` | `help` | Menampilkan daftar seluruh perintah yang tersedia |
| `ls` | `ls` | Menampilkan isi file dan folder pada direktori aktif |
| `mkdir` | `mkdir dokumen` | Membuat direktori/folder baru |
| `cd` | `cd dokumen` | Berpindah ke direktori tujuan (`cd ..` untuk kembali) |
| `pwd` | `pwd` | Menampilkan lokasi path direktori saat ini |
| `touch` | `touch catatan.txt` | Membuat file kosong baru |
| `write` | `write catatan.txt "Isi teks"` | Menulis konten teks ke dalam file |
| `cat` | `cat catatan.txt` | Membaca dan menampilkan isi file |
| `rm` | `rm catatan.txt` | Menghapus file atau direktori |
| `info` / `df` | `df` | Menampilkan informasi kapasitas dan penggunaan ruang `disk.vfs` |
| `exit` | `exit` | Menyimpan perubahan dan keluar dari simulator |

---

## Dokumentasi Pengembangan

Proses perancangan hingga implementasi bertahap dapat dibaca secara rinci pada folder [`dokumentasi/`](./dokumentasi/):

1. [01. Analisis Kebutuhan](./dokumentasi/01_analisis_kebutuhan.md)
2. [02. Perancangan Sistem](./dokumentasi/02_perancangan_sistem.md)
3. [03. Implementasi Tahap 1](./dokumentasi/03_implementasi_tahap_1.md)
4. [04. Implementasi Tahap 2](./dokumentasi/04_implementasi_tahap_2.md)
5. [05. Implementasi Tahap 3](./dokumentasi/05_implementasi_tahap_3.md)