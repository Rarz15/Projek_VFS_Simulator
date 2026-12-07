
# IMPLEMENTASI VFS TAHAP 1

## 1. Persiapan

Pembuatan aplikasi menggunakan Python
dan Visual Studio Code.

## 2. Implementasi Konfigurasi

File config.py digunakan untuk menentukan
kapasitas disk, ukuran blok, ukuran
Superblock, dan area metadata.

## 3. Implementasi Storage

File storage.py digunakan untuk:

- Membuat Superblock.
- Membuat metadata awal.
- Melakukan format disk.
- Membaca informasi disk.
- Menyimpan metadata.

## 4. Implementasi Program Utama

File main.py digunakan untuk menerima
perintah pengguna melalui terminal.

Perintah yang sudah tersedia:

- format
- info
- stat
- help
- exit

## 5. Hasil Implementasi

Aplikasi berhasil membuat disk virtual
bernama disk.vfs dengan kapasitas 10 MB.

Disk memiliki Superblock, metadata,
dan area Data Blocks.

## 6. Kesimpulan

Tahap pertama berhasil membangun fondasi
sistem penyimpanan virtual.

Tahap selanjutnya akan mengembangkan
pengelolaan inode, file, folder, dan
Data Blocks.
