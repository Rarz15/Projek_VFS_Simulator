
# IMPLEMENTASI VIRTUAL FILE SYSTEM TAHAP 3

## 1. Tujuan

Mengembangkan fitur manipulasi file dan folder
pada aplikasi Virtual File System.

## 2. Fitur yang Diimplementasikan

1. Delete: Menghapus file.
2. RM: Alias perintah delete.
3. Rmdir: Menghapus folder kosong.
4. Copy: Menyalin file.
5. Move: Memindahkan file atau folder.
6. Rename: Mengubah nama file atau folder.

## 3. Pengelolaan Inode

Ketika file atau folder dihapus, sistem
menghapus inode dari metadata dan memperbarui
daftar anak pada direktori induknya.

## 4. Pengelolaan Data Blocks

Blok yang sebelumnya digunakan file akan
dibebaskan dengan menghapus referensinya
dari inode.

Blok tersebut dapat digunakan kembali
oleh file lain.

## 5. Pengujian

Pengujian dilakukan terhadap proses
penghapusan, penyalinan, pemindahan,
dan penggantian nama file.

## 6. Kesimpulan

Tahap ketiga mengembangkan kemampuan
pengelolaan file dan folder pada VFS.

Pengguna dapat memanipulasi objek virtual
melalui perintah CLI.
