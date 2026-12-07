# PENGUJIAN AKHIR DAN DOKUMENTASI VIRTUAL FILE SYSTEM

## 1. Tujuan

Tahap ketujuh bertujuan melakukan pengujian
akhir terhadap seluruh fitur aplikasi Virtual
File System (VFS).

Pengujian dilakukan untuk memastikan fitur
pengelolaan disk, direktori, file, informasi,
dan antarmuka GUI berjalan sesuai kebutuhan
sistem.

Tahap ini juga bertujuan mendokumentasikan
hasil implementasi melalui tangkapan layar
sebagai bukti pengujian aplikasi.

## 2. Ruang Lingkup Pengujian

Pengujian akhir mencakup fitur utama yang
telah dikembangkan pada aplikasi VFS.

Fitur yang diuji meliputi:

- Format Disk.
- Membuat direktori.
- Membuat dan menulis file.
- Membaca file.
- Menampilkan isi direktori.
- Menghapus file dan direktori.
- Menyalin dan memindahkan objek.
- Menampilkan informasi filesystem.
- Menampilkan informasi objek.
- Memastikan data tetap tersimpan setelah
  aplikasi dijalankan kembali.

# 3. PENGUJIAN FUNGSIONAL

## 3.1 Pengujian Format Disk

Pengujian dilakukan dengan menjalankan
fitur Format Disk untuk membuat ulang
disk virtual.

Sistem harus menampilkan konfirmasi sebelum
proses format dilakukan.

Setelah proses format berhasil, filesystem
kembali ke kondisi awal dengan Root Directory
sebagai direktori utama.

## 3.2 Pengujian Membuat Direktori

Pengujian dilakukan dengan menggunakan
fitur New Folder.

Pengguna memasukkan nama direktori yang
akan dibuat.

Sistem harus membuat direktori baru dan
menampilkannya pada daftar isi direktori.

## 3.3 Pengujian Membuat dan Menulis File

Pengujian dilakukan dengan menggunakan
fitur New File.

Pengguna memasukkan nama file dan isi
konten yang akan disimpan.

Sistem harus membuat file virtual