# Projek VFS Simulator

Aplikasi ini adalah simulasi Virtual File System (VFS) berbasis Python yang meniru cara kerja sistem penyimpanan komputer di dalam sebuah berkas disk virtual (`disk.vfs`). Pengguna dapat berinteraksi dengan simulasi ini melalui jendela grafis maupun layar terminal.

## Tampilan Aplikasi

![Tampilan Awal GUI](tampilan_awal_gui.png)

## Hal yang Dapat Dilakukan

* Membuat, melihat isi, mengubah, serta menghapus folder dan dokumen di dalam ruang penyimpanan virtual.
* Menyimpan seluruh perubahan data secara permanen ke dalam berkas `disk.vfs` sehingga tidak hilang saat program ditutup.
* Memilih dua mode penggunaan sesuai kebutuhan, yaitu antarmuka visual yang praktis atau mode teks berbasis perintah.

## Susunan Kode dan Catatan

* `gui.py` menjalankan tampilan visual aplikasi.
* `main.py` menjadi pintu masuk utama untuk mode terminal interaktif.
* `commands.py` menerjemahkan setiap perintah yang diketik pengguna agar bisa diproses program.
* `filesystem.py` mengatur logika struktur direktori, metadata, dan pembagian ruang penyimpanan.
* `storage.py` menangani proses baca dan tulis data mentah langsung ke disk virtual.
* `config.py` menyimpan pengaturan dasar seperti kapasitas disk dan ukuran blok data.
* `dokumentasi/` berisi rincian proses analisis, perancangan, hingga tahapan pembuatan program.

## Cara Menjalankan

1. Pastikan Python 3 sudah terpasang di komputer.
2. Unduh atau *clone* repositori ini, lalu buka terminal di dalam folder projek.
3. Jalankan salah satu perintah berikut:

Untuk membuka tampilan grafis:
```bash
python gui.py
