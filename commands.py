import shlex

from filesystem import (
    change_directory,
    check_filesystem,
    copy_file,
    create_directory,
    create_file,
    delete_file,
    get_current_path,
    get_directory_tree,
    get_item_info,
    list_directory,
    move_item,
    read_file,
    remove_directory,
    rename_item,
    write_file,
)
from storage import disk_exists, format_disk, get_disk_info

# ==========================================
# MENAMPILKAN DAFTAR PERINTAH
# ==========================================


def show_help():

    print("\n========== DAFTAR PERINTAH ==========")

    print("format                    : Format disk")
    print("mkdir <nama>              : Membuat folder")
    print("create <nama>             : Membuat file")
    print("write <nama>              : Mengisi file")
    print("read <nama>               : Membaca file")
    print("cat <nama>                : Alias read")
    print("ls                        : Melihat isi folder")
    print("cd <folder>               : Berpindah folder")
    print("pwd                       : Melihat lokasi")
    print("delete <file>             : Menghapus file")
    print("rm <file>                 : Alias delete")
    print("rmdir <folder>            : Menghapus folder kosong")
    print("copy <file> <folder>      : Menyalin file")
    print("move <objek> <folder>     : Memindahkan objek")
    print("rename <objek> <nama_baru>: Mengganti nama")
    print("tree [folder]              : Struktur direktori")
    print("stat <file/folder>         : Detail file atau folder")
    print("info                      : Informasi disk")
    print("help                      : Daftar perintah")
    print("exit                      : Keluar")

    print("=====================================")


# ==========================================
# MENAMPILKAN INFORMASI DISK
# ==========================================


def show_info():
    info = get_disk_info()

    print("\n========== FILESYSTEM INFORMATION ==========")

    print(f"Disk Name       : {info['disk_name']}")
    print(f"Disk Size       : {info['disk_size'] // (1024 * 1024)} MB")
    print(f"Block Size      : {info['block_size']} Bytes")

    print("-------------------------------------------")

    print(f"Used Space      : {info['used_space']} Bytes")
    print(f"Free Space      : {info['free_space']} Bytes")

    print("-------------------------------------------")

    print(f"Total Files     : {info['total_files']}")
    print(f"Total Folders   : {info['total_directories']}")

    print("-------------------------------------------")

    print(f"Total Inodes    : {info['total_inodes']}")
    print(f"Used Inodes     : {info['used_inodes']}")
    print(f"Free Inodes     : {info['free_inodes']}")

    print("-------------------------------------------")

    print(f"Total Blocks    : {info['total_blocks']}")
    print(f"Used Blocks     : {info['used_blocks']}")
    print(f"Free Blocks     : {info['free_blocks']}")

    print("===========================================")


# ==========================================
# MENAMPILKAN INFORMASI DETAIL OBJEK
# ==========================================


def show_stat(path, current_dir):
    info = get_item_info(path, current_dir)

    print("\n========== INFORMASI OBJEK ==========")

    for key, value in info.items():
        print(f"{key:<20}: {value}")


# ==========================================
# MENAMPILKAN STRUKTUR DIREKTORI
# ==========================================


def show_tree(path, current_dir):
    items = get_directory_tree(path, current_dir)

    print("\n========== STRUKTUR DIREKTORI ==========")

    for item in items:
        print(item)


# ==========================================
# MENAMPILKAN ISI DIREKTORI
# ==========================================


def show_directory(path, current_dir):

    items = list_directory(path, current_dir)

    print("\n========== DIRECTORY CONTENT ==========")

    if not items:
        print("Folder masih kosong.")

    for item in items:
        if item["type"] == "directory":
            jenis = "[DIR]"
        else:
            jenis = "[FILE]"

        print(f"{jenis:<8} {item['name']:<20} {item['size']} Bytes")

    print("=======================================")


# ==========================================
# MENJALANKAN PERINTAH
# ==========================================
def show_check():
    errors = check_filesystem()

    print("\n========== FILESYSTEM CHECK ==========")

    if not errors:
        print("Status : FILESYSTEM NORMAL")
        print("Tidak ditemukan masalah pada filesystem.")
    else:
        print(f"Status : DITEMUKAN {len(errors)} MASALAH")

        for index, error in enumerate(errors, start=1):
            print(f"{index}. {error}")

    print("======================================")


def execute_command(command_line, current_dir):

    try:
        parts = shlex.split(command_line)

        if not parts:
            return current_dir, False

        command = parts[0].lower()
        arguments = parts[1:]

        # FORMAT
        if command == "format":
            if disk_exists():
                confirm = input("Disk sudah ada. Format ulang? (y/n): ").strip().lower()

                if confirm != "y":
                    print("Format dibatalkan.")
                    return current_dir, False

            format_disk()

            print("Disk berhasil diformat!")
            print("Nama Disk : disk.vfs")
            print("Ukuran    : 10 MB")

            return 0, False

        # CHECK FILESYSTEM
        elif command == "check":
            if arguments:
                print("Penggunaan: check")
                return current_dir, False

            show_check()
            return current_dir, False

        # MEMERIKSA DISK
        if not disk_exists():
            print("Disk belum diformat!")
            return current_dir, False

        # MKDIR
        elif command == "mkdir":
            if len(arguments) != 1:
                print("Penggunaan: mkdir <nama_folder>")
                return current_dir, False

            create_directory(arguments[0], current_dir)

            print("Folder berhasil dibuat!")

        # CREATE
        elif command == "create":
            if len(arguments) != 1:
                print("Penggunaan: create <nama_file>")
                return current_dir, False

            create_file(arguments[0], current_dir)

            print("File berhasil dibuat!")

        # WRITE
        elif command == "write":
            if len(arguments) != 1:
                print("Penggunaan: write <nama_file>")
                return current_dir, False

            content = input("Masukkan isi file: ")

            write_file(arguments[0], content, current_dir)

            print("Isi file berhasil disimpan!")

        # READ / CAT
        elif command in ("read", "cat"):
            if len(arguments) != 1:
                print("Penggunaan: read <nama_file>")
                return current_dir, False

            content = read_file(arguments[0], current_dir)

            print("\n========== ISI FILE ==========")
            print(content)
            print("==============================")

        # LS / DIR
        elif command in ("ls", "dir"):
            if len(arguments) > 1:
                print("Penggunaan: ls [path]")
                return current_dir, False

            path = arguments[0] if arguments else "."

            show_directory(path, current_dir)

        # CD
        elif command == "cd":
            if len(arguments) > 1:
                print("Penggunaan: cd <folder>")
                return current_dir, False

            path = arguments[0] if arguments else "/"

            current_dir = change_directory(path, current_dir)

            print("Lokasi saat ini:", get_current_path(current_dir))

        # PWD
        elif command == "pwd":
            print("Lokasi saat ini:", get_current_path(current_dir))

        # INFO / STAT

        # INFO
        elif command == "info":
            if arguments:
                print("Penggunaan: info")
                return current_dir, False

            show_info()

        # STAT
        elif command == "stat":
            if len(arguments) != 1:
                print("Penggunaan: stat <file/folder>")
                return current_dir, False

            show_stat(arguments[0], current_dir)

        # TREE
        elif command == "tree":
            if len(arguments) > 1:
                print("Penggunaan: tree [folder]")
                return current_dir, False

            path = arguments[0] if arguments else "."

            show_tree(path, current_dir)

        # DELETE / RM
        elif command in ("delete", "rm"):
            if len(arguments) != 1:
                print("Penggunaan: delete <nama_file>")
                return current_dir, False

            delete_file(arguments[0], current_dir)

            print("File berhasil dihapus!")

        # RMDIR
        elif command == "rmdir":
            if len(arguments) != 1:
                print("Penggunaan: rmdir <nama_folder>")
                return current_dir, False

            remove_directory(arguments[0], current_dir)

            print("Folder berhasil dihapus!")

        # COPY

        # COPY
        elif command == "copy":
            if len(arguments) != 2:
                print("Penggunaan: copy <file> <tujuan>")
                return current_dir, False

            copy_file(arguments[0], arguments[1], current_dir)

            print("File berhasil disalin!")

        # MOVE
        elif command == "move":
            if len(arguments) != 2:
                print("Penggunaan: move <objek> <folder_tujuan>")
                return current_dir, False

            move_item(arguments[0], arguments[1], current_dir)

            print("Objek berhasil dipindahkan!")

        # RENAME
        elif command == "rename":
            if len(arguments) != 2:
                print("Penggunaan: rename <objek> <nama_baru>")
                return current_dir, False

            rename_item(arguments[0], arguments[1], current_dir)

            print("Nama berhasil diubah!")

        # HELP
        elif command == "help":
            show_help()
            print("check                     : Memeriksa integritas filesystem")

        # EXIT
        elif command == "exit":
            print("Keluar dari Virtual File System.")
            return current_dir, True

        else:
            print("Perintah tidak dikenal.")
            print("Ketik 'help' untuk bantuan.")

    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Terjadi kesalahan: {error}")

    return current_dir, False
