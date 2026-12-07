import json
import os

from config import (
    BLOCK_SIZE,
    DATA_START,
    DISK_NAME,
    DISK_SIZE,
    METADATA_SIZE,
    SUPERBLOCK_SIZE,
    TOTAL_BLOCKS,
    TOTAL_INODES,
)


def disk_exists():
    return os.path.exists(DISK_NAME)


def create_superblock():
    return {
        "magic": "PYVFS",
        "version": 1,
        "disk_name": DISK_NAME,
        "disk_size": DISK_SIZE,
        "block_size": BLOCK_SIZE,
        "superblock_size": SUPERBLOCK_SIZE,
        "metadata_size": METADATA_SIZE,
        "data_start": DATA_START,
        "total_inodes": TOTAL_INODES,
        "total_blocks": TOTAL_BLOCKS,
    }


def create_metadata():
    return {
        "next_inode": 1,
        "inodes": {
            "0": {
                "name": "/",
                "type": "directory",
                "parent": None,
                "size": 0,
                "blocks": [],
                "children": [],
            }
        },
    }


def format_disk():
    superblock = create_superblock()
    metadata = create_metadata()

    superblock_data = json.dumps(superblock).encode("utf-8")

    metadata_data = json.dumps(metadata).encode("utf-8")

    if len(superblock_data) > SUPERBLOCK_SIZE:
        raise ValueError("Superblock terlalu besar!")

    if len(metadata_data) > METADATA_SIZE:
        raise ValueError("Metadata terlalu besar!")

    with open(DISK_NAME, "wb") as disk:
        disk.truncate(DISK_SIZE)

        disk.seek(0)
        disk.write(superblock_data)

        disk.seek(SUPERBLOCK_SIZE)
        disk.write(metadata_data)


def read_superblock():
    with open(DISK_NAME, "rb") as disk:
        data = disk.read(SUPERBLOCK_SIZE)

    superblock = json.loads(data.decode("utf-8").rstrip("\x00"))

    if superblock.get("magic") != "PYVFS":
        raise ValueError("Format disk tidak valid!")

    return superblock


def read_metadata():
    with open(DISK_NAME, "rb") as disk:
        disk.seek(SUPERBLOCK_SIZE)
        data = disk.read(METADATA_SIZE)

    return json.loads(data.decode("utf-8").rstrip("\x00"))


def save_metadata(metadata):
    metadata_data = json.dumps(metadata).encode("utf-8")

    if len(metadata_data) > METADATA_SIZE:
        raise ValueError("Kapasitas metadata penuh!")

    with open(DISK_NAME, "r+b") as disk:
        disk.seek(SUPERBLOCK_SIZE)
        disk.write(metadata_data)

        remaining = METADATA_SIZE - len(metadata_data)
        disk.write(b"\x00" * remaining)


# ==========================================
# MENULIS DATA BLOCK
# ==========================================


def write_block(block_number, data):

    if not 0 <= block_number < TOTAL_BLOCKS:
        raise ValueError("Nomor blok tidak valid!")

    if len(data) > BLOCK_SIZE:
        raise ValueError("Data melebihi ukuran blok!")

    block_position = DATA_START + block_number * BLOCK_SIZE

    block_data = data.ljust(BLOCK_SIZE, b"\x00")

    with open(DISK_NAME, "r+b") as disk:
        disk.seek(block_position)
        disk.write(block_data)


# ==========================================
# MEMBACA DATA BLOCK
# ==========================================


def read_block(block_number):

    if not 0 <= block_number < TOTAL_BLOCKS:
        raise ValueError("Nomor blok tidak valid!")

    block_position = DATA_START + block_number * BLOCK_SIZE

    with open(DISK_NAME, "rb") as disk:
        disk.seek(block_position)
        return disk.read(BLOCK_SIZE)


# ==========================================
# INFORMASI DISK
# ==========================================


def get_disk_info():
    superblock = read_superblock()
    metadata = read_metadata()

    inodes = metadata["inodes"]

    used_inodes = len(inodes)

    used_blocks = sum(len(inode["blocks"]) for inode in inodes.values())

    total_files = sum(1 for inode in inodes.values() if inode["type"] == "file")

    total_directories = (
        sum(1 for inode in inodes.values() if inode["type"] == "directory") - 1
    )

    total_blocks = superblock["total_blocks"]
    block_size = superblock["block_size"]

    return {
        "disk_name": superblock["disk_name"],
        "disk_size": superblock["disk_size"],
        "block_size": block_size,
        "total_inodes": superblock["total_inodes"],
        "used_inodes": used_inodes,
        "free_inodes": superblock["total_inodes"] - used_inodes,
        "total_blocks": total_blocks,
        "used_blocks": used_blocks,
        "free_blocks": total_blocks - used_blocks,
        "total_files": total_files,
        "total_directories": total_directories,
        "used_space": used_blocks * block_size,
        "free_space": (total_blocks - used_blocks) * block_size,
    }
