
# PERANCANGAN SISTEM VFS

## 1. Arsitektur Sistem

Aplikasi Virtual File System terdiri dari
beberapa komponen:

- main.py: Program utama.
- config.py: Konfigurasi disk.
- storage.py: Pengelolaan media penyimpanan.
- disk.vfs: File disk virtual.

## 2. Struktur Disk

Disk virtual memiliki kapasitas 10 MB.

Pembagian ruang:

| Komponen | Ukuran |
|---|---:|
| Superblock | 512 Bytes |
| Metadata | 64 KB |
| Data Blocks | Sisa kapasitas |

## 3. Superblock

Superblock menyimpan informasi utama disk,
seperti nama disk, kapasitas, ukuran blok,
jumlah inode, dan jumlah blok.

## 4. Inode

Inode digunakan untuk menyimpan informasi
file dan folder.

Setiap inode memiliki identitas, nama,
jenis objek, ukuran, dan informasi blok.

## 5. Data Blocks

Data Blocks merupakan area untuk menyimpan
isi file virtual.

Ukuran setiap blok adalah 512 Bytes.

## 6. Root Directory

Saat disk diformat, sistem membuat satu
direktori utama dengan nama "/".

Direktori utama menggunakan inode ID 0.
