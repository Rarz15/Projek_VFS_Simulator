
# IMPLEMENTASI VIRTUAL FILE SYSTEM TAHAP 2

## 1. Tujuan

Tahap kedua bertujuan mengembangkan sistem
inode dan pengelolaan file virtual.

## 2. Implementasi Sistem Inode

Sistem menggunakan inode untuk menyimpan
informasi setiap file dan folder.

Setiap inode memiliki:
- ID inode
- Nama file atau folder
- Jenis objek
- ID direktori induk
- Ukuran file
- Daftar blok data
- Daftar isi folder

## 3. Implementasi Data Blocks

Data Blocks digunakan untuk menyimpan
isi file virtual.

Ukuran setiap blok adalah 512 byte.

Sistem menghitung jumlah blok berdasarkan
ukuran isi file.

## 4. Implementasi Fitur

Fitur yang dikembangkan:

1. mkdir: Membuat folder virtual.
2. create: Membuat file virtual.
3. write: Mengisi file virtual.
4. read: Membaca file virtual.
5. cat: Alias perintah read.
6. ls: Melihat isi folder.
7. dir: Alias perintah ls.
8. cd: Berpindah direktori.
9. pwd: Melihat lokasi direktori.

## 5. Pengelolaan Penyimpanan

Sistem menggunakan daftar blok untuk
mencatat blok yang sudah digunakan.

Ketika pengguna menulis file, sistem
mengalokasikan blok yang masih kosong.

Metadata diperbarui setelah operasi
penyimpanan berhasil.

## 6. Hasil Implementasi

Aplikasi dikembangkan agar pengguna dapat
membuat folder, membuat file, mengisi file,
membaca file, dan melihat isi direktori
melalui terminal.

## 7. Kesimpulan

Tahap kedua mengembangkan kemampuan VFS
dalam mengelola file dan folder virtual.

Data file disimpan pada area Data Blocks,
sedangkan informasi file disimpan dalam
metadata dan inode.
