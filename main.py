from commands import execute_command
from filesystem import get_current_path
from storage import disk_exists

# ==========================================
# TAMPILAN AWAL
# ==========================================


def tampilkan_header():

    print("\n" + "=" * 45)
    print("          VIRTUAL FILE SYSTEM")
    print("=" * 45)


# ==========================================
# PROGRAM UTAMA
# ==========================================


def main():

    tampilkan_header()

    if disk_exists():
        print("Disk Status : DISK DITEMUKAN")

    else:
        print("Disk Status : NOT FORMATTED")

    print("\nKetik 'help' untuk melihat perintah.")

    current_dir = 0

    while True:
        if disk_exists():
            try:
                path = get_current_path(current_dir)
            except (OSError, ValueError, KeyError, TypeError):
                current_dir = 0
                path = "/"
        else:
            current_dir = 0
            path = "/"

        command = input(f"\nvfs:{path}> ").strip()

        current_dir, should_exit = execute_command(command, current_dir)

        if should_exit:
            break


# ==========================================
# MENJALANKAN PROGRAM
# ==========================================

if __name__ == "__main__":
    main()
