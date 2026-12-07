import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

from filesystem import (
    copy_file,
    create_directory,
    create_file,
    delete_file,
    get_current_path,
    get_item_info,
    list_directory,
    move_item,
    read_file,
    remove_directory,
    write_file,
)

from storage import (
    disk_exists,
    format_disk,
    get_disk_info,
)


class VirtualFileSystemGUI:
    def __init__(self, root):

        self.root = root
        self.root.title("Virtual File System")
        self.root.geometry("850x550")
        self.root.minsize(700, 450)

        self.current_dir = 0

        self.create_widgets()
        self.refresh_data()

    # ======================================
    # MENULIS DAN MEMPERBARUI FILE
    # ======================================

    def write_selected_file(self):
        selected = self.file_tree.selection()

        if not selected:
            messagebox.showwarning(
                "Peringatan",
                "Pilih file terlebih dahulu!",
            )
            return

        item = self.file_tree.item(selected[0])
        name = item["values"][0]
        item_type = item["values"][1]

        if item_type != "file":
            messagebox.showwarning(
                "Peringatan",
                "Pilih file, bukan folder!",
            )
            return

        content = simpledialog.askstring(
            "Write File",
            f"Masukkan isi baru untuk {name}:",
            parent=self.root,
        )

        if content is None:
            return

        try:
            write_file(name, content, self.current_dir)

            messagebox.showinfo(
                "Berhasil",
                "Isi file berhasil diperbarui!",
            )

            self.refresh_data()

        except (OSError, ValueError, KeyError) as error:
            messagebox.showerror(
                "Error",
                str(error),
            )

    def show_item_info(self):

        selected = self.file_tree.selection()

        if not selected:
            messagebox.showwarning(
                "Peringatan",
                "Pilih file atau folder terlebih dahulu!",
            )
            return

        item = self.file_tree.item(selected[0])
        name = item["values"][0]

        try:
            info = get_item_info(name, self.current_dir)

            details = (
                "========== OBJECT INFORMATION ==========\n\n"
                f"ID          : {info['id']}\n"
                f"Name        : {info['name']}\n"
                f"Type        : {info['type']}\n"
                f"Size        : {info['size']} Bytes\n"
                f"Location    : {info['location']}\n"
                f"Blocks      : {info['blocks']}\n"
                f"Children    : {info['children']}"
            )

            messagebox.showinfo(
                f"Object Information: {name}",
                details,
            )

        except (OSError, ValueError, KeyError) as error:
            messagebox.showerror("Error", str(error))

    def show_disk_info(self):

        try:
            info = get_disk_info()

            used_space = info["used_space"]
            free_space = info["free_space"]

            details = (
                "========== DISK INFORMATION ==========\n\n"
                f"Disk Name       : {info['disk_name']}\n"
                f"Disk Size       : {info['disk_size'] // (1024 * 1024)} MB\n"
                f"Block Size      : {info['block_size']} Bytes\n\n"
                f"Total Inodes    : {info['total_inodes']}\n"
                f"Used Inodes     : {info['used_inodes']}\n"
                f"Free Inodes     : {info['free_inodes']}\n\n"
                f"Total Blocks    : {info['total_blocks']}\n"
                f"Used Blocks     : {info['used_blocks']}\n"
                f"Free Blocks     : {info['free_blocks']}\n\n"
                f"Used Space      : {used_space} Bytes\n"
                f"Free Space      : {free_space} Bytes\n"
                f"Total Files     : {info['total_files']}\n"
                f"Total Folders   : {info['total_directories']}"
            )

            messagebox.showinfo("Filesystem Information", details)

        except (OSError, ValueError, KeyError) as error:
            messagebox.showerror("Error", str(error))

    def format_virtual_disk(self):

        confirm = messagebox.askyesno(
            "Format Disk",
            "Apakah kamu yakin ingin memformat disk?\n\n"
            "Semua file dan folder virtual akan dihapus!",
        )

        if not confirm:
            return

        try:
            format_disk()

            self.current_dir = 0

            messagebox.showinfo(
                "Berhasil",
                "Disk berhasil diformat!",
            )

            self.refresh_data()

        except (OSError, ValueError, KeyError) as error:
            messagebox.showerror("Error", str(error))

    def move_selected(self):

        selected = self.file_tree.selection()

        if not selected:
            messagebox.showwarning(
                "Peringatan",
                "Pilih file atau folder yang ingin dipindahkan!",
            )
            return

        item = self.file_tree.item(selected[0])
        name = item["values"][0]

        destination = simpledialog.askstring(
            "Move Item",
            "Masukkan path folder tujuan:",
        )

        if not destination:
            return

        try:
            move_item(name, destination, self.current_dir)

            messagebox.showinfo("Berhasil", "Objek berhasil dipindahkan!")
            self.refresh_data()

        except (OSError, ValueError, KeyError) as error:
            messagebox.showerror("Error", str(error))

    def copy_selected(self):

        selected = self.file_tree.selection()

        if not selected:
            messagebox.showwarning(
                "Peringatan",
                "Pilih file yang ingin disalin!",
            )
            return

        item = self.file_tree.item(selected[0])
        name = item["values"][0]
        item_type = item["values"][1]

        if item_type != "file":
            messagebox.showwarning(
                "Peringatan",
                "Hanya file yang dapat disalin!",
            )
            return

        destination = simpledialog.askstring(
            "Copy File",
            "Masukkan path tujuan:",
        )

        if not destination:
            return

        try:
            copy_file(name, destination, self.current_dir)

            messagebox.showinfo("Berhasil", "File berhasil disalin!")
            self.refresh_data()

        except (OSError, ValueError, KeyError) as error:
            messagebox.showerror("Error", str(error))

    def delete_selected(self):

        selected = self.file_tree.selection()

        if not selected:
            messagebox.showwarning(
                "Peringatan",
                "Pilih file atau folder yang ingin dihapus!",
            )
            return

        item = self.file_tree.item(selected[0])
        name = item["values"][0]
        item_type = item["values"][1]

        confirm = messagebox.askyesno(
            "Konfirmasi",
            f"Apakah kamu yakin ingin menghapus {name}?",
        )

        if not confirm:
            return

        try:
            if item_type == "file":
                delete_file(name, self.current_dir)
            else:
                remove_directory(name, self.current_dir)

            messagebox.showinfo("Berhasil", "Objek berhasil dihapus!")
            self.refresh_data()

        except (OSError, ValueError, KeyError) as error:
            messagebox.showerror("Error", str(error))

    # ======================================
    # MEMBUAT FOLDER
    # ======================================

    def create_folder(self):

        name = simpledialog.askstring(
            "New Folder",
            "Masukkan nama folder:",
        )

        if not name:
            return

        try:
            create_directory(name, self.current_dir)

            messagebox.showinfo(
                "Berhasil",
                "Folder berhasil dibuat!",
            )

            self.refresh_data()

        except (OSError, ValueError, KeyError) as error:
            messagebox.showerror("Error", str(error))

    # ======================================
    # MEMBUAT DAN MENULIS FILE
    # ======================================

    def create_new_file(self):

        name = simpledialog.askstring(
            "New File",
            "Masukkan nama file:",
        )

        if not name:
            return

        content = simpledialog.askstring(
            "Write File",
            "Masukkan isi file:",
        )

        if content is None:
            return

        try:
            create_file(name, self.current_dir)

            write_file(
                name,
                content,
                self.current_dir,
            )

            messagebox.showinfo(
                "Berhasil",
                "File berhasil dibuat dan disimpan!",
            )

            self.refresh_data()

        except (OSError, ValueError, KeyError) as error:
            messagebox.showerror("Error", str(error))

    # ======================================
    # MEMBACA FILE
    # ======================================

    def read_selected_file(self):

        selected = self.file_tree.selection()

        if not selected:
            messagebox.showwarning(
                "Peringatan",
                "Pilih file yang ingin dibaca!",
            )
            return

        item = self.file_tree.item(selected[0])
        item_type = item["values"][1]
        item_name = item["values"][0]

        if item_type != "file":
            messagebox.showwarning(
                "Peringatan",
                "Objek yang dipilih bukan file!",
            )
            return

        try:
            content = read_file(
                item_name,
                self.current_dir,
            )

            messagebox.showinfo(
                f"Isi File: {item_name}",
                content if content else "(File kosong)",
            )

        except (OSError, ValueError, KeyError) as error:
            messagebox.showerror("Error", str(error))

    # ======================================
    # MEMBUAT TAMPILAN
    # ======================================

    def create_widgets(self):

        title = tk.Label(
            self.root,
            text="VIRTUAL FILE SYSTEM",
            font=("Arial", 18, "bold"),
            pady=15,
        )
        title.pack()

                # IDENTITAS MAHASISWA
        identity_frame = ttk.LabelFrame(
            self.root,
            text="IDENTITAS MAHASISWA",
            padding=10,
        )
        identity_frame.pack(fill="x", padx=15, pady=5)

        ttk.Label(
            identity_frame,
            text="NAMA : RIDHO ALHAFIDZ",
            font=("Arial", 10, "bold"),
        ).grid(row=0, column=0, sticky="w", padx=10, pady=3)

        ttk.Label(
            identity_frame,
            text="NIM : 251011401221",
            font=("Arial", 10, "bold"),
        ).grid(row=0, column=1, sticky="w", padx=10, pady=3)

        ttk.Label(
            identity_frame,
            text="KELAS : 03TPLP027",
            font=("Arial", 10, "bold"),
        ).grid(row=1, column=0, sticky="w", padx=10, pady=3)

        ttk.Label(
            identity_frame,
            text="MATA KULIAH : SISTEM BERKAS",
            font=("Arial", 10, "bold"),
        ).grid(row=1, column=1, sticky="w", padx=10, pady=3)

        self.disk_label = tk.Label(
            self.root,
            text="Disk Status",
            font=("Arial", 10),
        )
        self.disk_label.pack()

        # INFORMASI DISK

        info_frame = ttk.LabelFrame(
            self.root,
            text="Disk Information",
            padding=10,
        )
        info_frame.pack(fill="x", padx=15, pady=10)

        self.info_label = tk.Label(
            info_frame,
            text="",
            justify="left",
            font=("Arial", 10),
        )
        self.info_label.pack(anchor="w")

        # LOKASI DIREKTORI

        path_frame = ttk.Frame(self.root)
        path_frame.pack(fill="x", padx=15, pady=5)

        self.path_label = ttk.Label(
            path_frame,
            text="Location: /",
            font=("Arial", 10, "bold"),
        )
        self.path_label.pack(side="left")

        self.back_button = ttk.Button(
            path_frame,
            text="Back",
            command=self.go_back,
        )
        self.back_button.pack(side="right")

        # DAFTAR FILE DAN FOLDER

        list_frame = ttk.LabelFrame(
            self.root,
            text="File Explorer",
            padding=10,
        )
        list_frame.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10,
        )

        columns = ("name", "type", "size")

        self.file_tree = ttk.Treeview(
            list_frame,
            columns=columns,
            show="headings",
        )

        self.file_tree.heading("name", text="Name")
        self.file_tree.heading("type", text="Type")
        self.file_tree.heading("size", text="Size (Bytes)")

        self.file_tree.column("name", width=400)
        self.file_tree.column("type", width=150)
        self.file_tree.column("size", width=150)

        self.file_tree.pack(
            fill="both",
            expand=True,
        )

        self.file_tree.bind(
            "<Double-1>",
            self.open_directory,
        )

        # FRAME TOMBOL
        button_frame = ttk.Frame(self.root)
        button_frame.pack(side=tk.BOTTOM, pady=10)

            # FRAME TOMBOL INFORMASI
        info_button_frame = ttk.Frame(self.root)
        info_button_frame.pack(side=tk.BOTTOM, pady=5)

        ttk.Button(
            info_button_frame,
            text="Write File",
            command=self.write_selected_file,
        ).pack(side=tk.LEFT, padx=5)

        ttk.Button(
            info_button_frame,
            text="Format Disk",
            command=self.format_virtual_disk,
        ).pack(side=tk.LEFT, padx=5)

        ttk.Button(
            info_button_frame,
            text="Info",
            command=self.show_disk_info,
        ).pack(side=tk.LEFT, padx=5)

        ttk.Button(
            info_button_frame,
            text="Stat",
            command=self.show_item_info,
        ).pack(side=tk.LEFT, padx=5)

        # TOMBOL OPERASI
        ttk.Button(
            button_frame,
            text="New Folder",
            command=self.create_folder,
        ).pack(side=tk.LEFT, padx=5)

        ttk.Button(
            button_frame,
            text="New File",
            command=self.create_new_file,
        ).pack(side=tk.LEFT, padx=5)

        ttk.Button(
            button_frame,
            text="Read File",
            command=self.read_selected_file,
        ).pack(side=tk.LEFT, padx=5)

        ttk.Button(
            button_frame,
            text="Delete",
            command=self.delete_selected,
        ).pack(side=tk.LEFT, padx=5)

        ttk.Button(
            button_frame,
            text="Copy",
            command=self.copy_selected,
        ).pack(side=tk.LEFT, padx=5)

        ttk.Button(
            button_frame,
            text="Move",
            command=self.move_selected,
        ).pack(side=tk.LEFT, padx=5)

        ttk.Button(
            button_frame,
            text="Refresh",
            command=self.refresh_data,
        ).pack(side=tk.LEFT, padx=5)

    # ======================================
    # MEMPERBARUI INFORMASI
    # ======================================

    def refresh_data(self):

        if not disk_exists():
            self.disk_label.config(text="Disk Status: NOT FORMATTED")

            self.info_label.config(text="Disk belum diformat.")

            self.file_tree.delete(*self.file_tree.get_children())

            return

        self.disk_label.config(text="Disk Status: DISK DITEMUKAN")

        
        # INFORMASI DISK

        info = get_disk_info()

        used_space = info["used_blocks"] * info["block_size"]
        free_space = info["free_blocks"] * info["block_size"]

        self.info_label.config(
            text=(
                f"Disk Name: {info['disk_name']}    "
                f"Disk Size: {info['disk_size'] // (1024 * 1024)} MB\n"
                f"Block Size: {info['block_size']} Bytes    "
                f"Used Space: {used_space} Bytes\n"
                f"Free Space: {free_space} Bytes    "
                f"Used Inodes: {info['used_inodes']}"
            )
        )

        # LOKASI SAAT INI

        current_path = get_current_path(self.current_dir)

        self.path_label.config(text=f"Location: {current_path}")

        # DAFTAR DIREKTORI

        self.file_tree.delete(*self.file_tree.get_children())

        items = list_directory(
            ".",
            self.current_dir,
        )

        for item in items:
            self.file_tree.insert(
                "",
                "end",
                iid=str(item["id"]),
                values=(
                    item["name"],
                    item["type"],
                    item["size"],
                ),
            )

    # ======================================
    # MEMBUKA DIREKTORI
    # ======================================

    def open_directory(self, event):

        selected = self.file_tree.selection()

        if not selected:
            return

        inode_id = int(selected[0])

        item = self.file_tree.item(selected[0])
        item_type = item["values"][1]

        if item_type != "directory":
            return

        self.current_dir = inode_id

        try:
            self.refresh_data()

        except (OSError, ValueError, KeyError) as error:
            messagebox.showerror(
                "Error",
                str(error),
            )

    # ======================================
    # KEMBALI KE DIREKTORI SEBELUMNYA
    # ======================================

    def go_back(self):

        try:
            from filesystem import change_directory

            self.current_dir = change_directory(
                "..",
                self.current_dir,
            )

            self.refresh_data()

        except (OSError, ValueError, KeyError) as error:
            messagebox.showerror(
                "Error",
                str(error),
            )


# ==========================================
# MENJALANKAN APLIKASI
# ==========================================

if __name__ == "__main__":
    root = tk.Tk()

    app = VirtualFileSystemGUI(root)

    root.mainloop()
