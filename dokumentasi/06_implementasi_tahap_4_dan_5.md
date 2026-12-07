
# IMPLEMENTASI VIRTUAL FILE SYSTEM TAHAP 4 DAN 5

## 1. Tujuan

Tahap keempat dan kelima bertujuan mengembangkan
fitur informasi, visualisasi, validasi, dan
pemeriksaan integritas pada aplikasi Virtual
File System (VFS).

Tahap keempat berfokus pada penyajian informasi
file, direktori, dan struktur filesystem.

Tahap kelima berfokus pada pemeriksaan kondisi
filesystem untuk memastikan metadata, inode,
dan Data Blocks memiliki struktur yang valid.

# TAHAP 4. INFORMASI DAN VISUALISASI FILESYSTEM

## 2. Tujuan Tahap 4

Mengembangkan fitur untuk menampilkan informasi
filesystem secara lebih terperinci.

Pengguna dapat melihat informasi disk,
informasi objek, serta struktur direktori
melalui Command Line Interface (CLI).

## 3. Fitur yang Diimplementasikan

### 3.1 Info

Perintah `info` digunakan untuk menampilkan
informasi filesystem.

Informasi yang ditampilkan meliputi:

- Nama disk.
- Kapasitas disk.
- Ukuran block.
- Ruang penyimpanan terpakai.
- Ruang penyimpanan tersedia.

### 3.2 Stat

Perintah `stat` digunakan untuk menampilkan
informasi terperinci mengenai file atau direktori.

Informasi yang ditampilkan meliputi:

- ID inode.
- Nama objek.
- Jenis objek.
- Ukuran objek.
- Lokasi objek.
- Jumlah block.
- Jumlah child pada direktori.

### 3.3 Tree

Perintah `tree` digunakan untuk menampilkan
struktur direktori dalam bentuk hierarki.

Fitur ini membantu pengguna melihat hubungan
antara direktori dan file yang tersimpan
di dalam filesystem.

## 4. Implementasi Program

Pengembangan fitur dilakukan pada beberapa file:

- `filesystem.py`: Mengelola informasi objek
  dan struktur direktori.
- `commands.py`: Mengatur perintah info, stat,
  dan tree.
- `main.py`: Menjalankan perintah melalui CLI.

## 5. Pengujian Tahap 4

Pengujian dilakukan menggunakan perintah:

1. `info`
2. `stat nama_file`
3. `tree`
4. `tree nama_direktori`

Pengujian bertujuan memastikan informasi
filesystem dapat ditampilkan dengan benar
dan struktur direktori dapat dibaca.

## 6. Hasil Implementasi Tahap 4

Tahap keempat berhasil mengembangkan fitur
informasi dan visualisasi filesystem.

Pengguna dapat melihat informasi disk,
memeriksa detail objek, serta menampilkan
struktur direktori melalui CLI.


# TAHAP 5. VALIDASI DAN PEMERIKSAAN INTEGRITAS FILESYSTEM

## 7. Tujuan Tahap 5

Tahap kelima bertujuan mengembangkan mekanisme
pemeriksaan integritas filesystem.

Pemeriksaan dilakukan untuk mengetahui
kesalahan pada metadata, inode, hubungan
direktori, dan penggunaan Data Blocks.

## 8. Implementasi Pemeriksaan Filesystem

Pemeriksaan integritas dikembangkan melalui
fungsi `check_filesystem()` pada file
`filesystem.py`.

Hasil pemeriksaan ditampilkan melalui perintah
`check` yang dikelola oleh `commands.py`.

### 8.1 Validasi Root Directory

Memeriksa keberadaan direktori utama
dengan ID inode 0.

Root Directory menjadi titik awal
struktur filesystem.

### 8.2 Validasi Inode

Memeriksa struktur dan atribut setiap inode.

Atribut yang diperiksa meliputi:

- ID inode.
- Nama objek.
- Jenis objek.
- Parent.
- Ukuran.
- Daftar Data Blocks.
- Daftar child.

### 8.3 Validasi File dan Direktori

Memeriksa kesesuaian atribut berdasarkan
jenis objek.

File tidak boleh memiliki child.

Direktori tidak boleh memiliki Data Blocks
dan ukuran file yang tidak sesuai.

### 8.4 Validasi Data Blocks

Memeriksa penggunaan Data Blocks untuk
memastikan setiap block memiliki nomor
dan alokasi yang valid.

Sistem juga memeriksa penggunaan block
yang sama oleh lebih dari satu inode.

### 8.5 Validasi Parent dan Child

Memeriksa hubungan antara direktori induk
dan objek yang berada di dalamnya.

Setiap child harus memiliki parent yang
sesuai dengan struktur direktori.

### 8.6 Validasi Next Inode

Memeriksa nilai `next_inode` agar tidak
menggunakan ID yang sudah terdaftar.

### 8.7 Validasi Superblock

Memeriksa kesesuaian konfigurasi Superblock
dengan konfigurasi filesystem.

Pemeriksaan mencakup ukuran block,
jumlah block, dan jumlah inode.

## 9. Deteksi Siklus dan Orphan Inode

Pemeriksaan integritas dikembangkan untuk
mendeteksi masalah pada hubungan parent
setiap inode.

### 9.1 Deteksi Siklus Direktori

Siklus direktori terjadi ketika hubungan
parent membentuk perulangan.

Sistem menggunakan pencatatan inode yang
telah dikunjungi untuk mendeteksi siklus.

### 9.2 Deteksi Orphan Inode

Orphan inode merupakan inode yang tidak
terhubung dengan Root Directory.

Pemeriksaan dilakukan dengan menelusuri
hubungan parent sampai mencapai Root Directory.

## 10. Perintah Pemeriksaan

Pemeriksaan filesystem dijalankan melalui
perintah berikut:

`check`

Perintah tersebut menampilkan hasil
pemeriksaan integritas filesystem.

Contoh kondisi filesystem normal:

    ========== FILESYSTEM CHECK ==========

    Status : FILESYSTEM NORMAL
    Tidak ditemukan masalah pada filesystem.

    ======================================

## 11. Pengujian Tahap 5

Pengujian dilakukan untuk memastikan
pemeriksaan integritas berjalan sesuai
dengan kondisi filesystem.

Pengujian meliputi:

1. Memeriksa Root Directory.
2. Memeriksa struktur inode.
3. Memeriksa ukuran dan tipe objek.
4. Memeriksa alokasi Data Blocks.
5. Memeriksa hubungan parent dan child.
6. Memeriksa nilai next_inode.
7. Memeriksa konfigurasi Superblock.
8. Memeriksa siklus direktori.
9. Memeriksa orphan inode.

## 12. Pemeriksaan Kualitas Kode

Pemeriksaan kualitas kode dilakukan
menggunakan Ruff.

Perintah yang digunakan:

`python -m ruff check . --fix`

Untuk memformat kode:

`python -m ruff format .`

Untuk memeriksa ulang:

`python -m ruff check .`

Pemeriksaan ini bertujuan menjaga konsistensi
format dan kualitas kode Python.

## 13. Hasil Implementasi Tahap 5

Tahap kelima mengembangkan mekanisme
pemeriksaan integritas filesystem.

Sistem dapat memeriksa struktur metadata,
validitas inode, penggunaan Data Blocks,
hubungan direktori, dan konfigurasi Superblock.

Pengembangan dilanjutkan dengan pengujian
deteksi kerusakan metadata dan struktur
filesystem secara terkontrol.


## 14. Kesimpulan

Tahap keempat dan kelima mengembangkan
kemampuan VFS dalam menyajikan informasi
dan memeriksa integritas filesystem.

Fitur informasi membantu pengguna memahami
kondisi disk dan struktur direktori.

Fitur pemeriksaan integritas membantu
mendeteksi ketidaksesuaian metadata,
inode, dan Data Blocks.

Dengan pengembangan kedua tahap ini,
Virtual File System memiliki kemampuan
pengelolaan dan pemeriksaan filesystem
yang lebih lengkap.
