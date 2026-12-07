# ==========================================
# KONFIGURASI VIRTUAL FILE SYSTEM
# ==========================================

import math

# ==========================================
# IDENTITAS DISK
# ==========================================

DISK_NAME = "disk.vfs"

# Kapasitas disk: 10 MB
DISK_SIZE = 10 * 1024 * 1024

# ==========================================
# KONFIGURASI BLOK
# ==========================================

# Ukuran setiap blok: 512 byte
BLOCK_SIZE = 512

# ==========================================
# KONFIGURASI INODE
# ==========================================

TOTAL_INODES = 128

# ==========================================
# PEMBAGIAN AREA DISK
# ==========================================

# Area Superblock
SUPERBLOCK_SIZE = 512

# Area Metadata
METADATA_SIZE = 64 * 1024

# Posisi awal Data Blocks
DATA_START = SUPERBLOCK_SIZE + METADATA_SIZE

# Kapasitas area Data Blocks
DATA_SIZE = DISK_SIZE - DATA_START

# Jumlah blok yang tersedia
TOTAL_BLOCKS = DATA_SIZE // BLOCK_SIZE

# Memastikan tidak ada sisa blok yang digunakan
TOTAL_BLOCKS = math.floor(TOTAL_BLOCKS)
