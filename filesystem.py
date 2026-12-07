from config import BLOCK_SIZE, TOTAL_BLOCKS, TOTAL_INODES
from storage import (
    read_block,
    read_metadata,
    read_superblock,
    save_metadata,
    write_block,
)

# ==========================================
# MENCARI INODE BERDASARKAN PATH
# ==========================================


def resolve_path(path, current_dir):

    metadata = read_metadata()
    inodes = metadata["inodes"]

    if path.startswith("/"):
        current = "0"
    else:
        current = str(current_dir)

    parts = path.split("/")

    for part in parts:
        if part == "" or part == ".":
            continue

        if part == "..":
            parent = inodes[current]["parent"]

            if parent is not None:
                current = str(parent)

            continue

        if inodes[current]["type"] != "directory":
            raise ValueError("Bukan sebuah folder!")

        found = None

        for child_id in inodes[current]["children"]:
            child = inodes[str(child_id)]

            if child["name"] == part:
                found = str(child_id)
                break

        if found is None:
            raise ValueError(f"Path tidak ditemukan: {part}")

        current = found

    return current


# ==========================================
# MEMISAHKAN PATH INDUK DAN NAMA
# ==========================================


def get_parent_path(path, current_dir):

    path = path.rstrip("/")

    if not path:
        raise ValueError("Nama tidak valid!")

    parent_path, name = path.rsplit("/", 1) if "/" in path else ("", path)

    if not name or name in (".", ".."):
        raise ValueError("Nama file atau folder tidak valid!")

    if path.startswith("/"):
        parent_location = parent_path if parent_path else "/"
    else:
        parent_location = parent_path if parent_path else "."

    parent_id = resolve_path(parent_location, current_dir)

    return parent_id, name


# ==========================================
# MEMERIKSA KAPASITAS INODE
# ==========================================


def check_inode_capacity(metadata):

    if len(metadata["inodes"]) >= TOTAL_INODES:
        raise ValueError("Kapasitas inode penuh!")


# ==========================================
# MEMBUAT FOLDER
# ==========================================


def create_directory(path, current_dir):

    metadata = read_metadata()

    parent_id, name = get_parent_path(path, current_dir)

    parent = metadata["inodes"][parent_id]

    if parent["type"] != "directory":
        raise ValueError("Lokasi tujuan bukan folder!")

    for child_id in parent["children"]:
        child = metadata["inodes"][str(child_id)]

        if child["name"] == name:
            raise ValueError("Nama sudah digunakan!")

    check_inode_capacity(metadata)

    inode_id = metadata["next_inode"]

    metadata["next_inode"] += 1

    metadata["inodes"][str(inode_id)] = {
        "name": name,
        "type": "directory",
        "parent": int(parent_id),
        "size": 0,
        "blocks": [],
        "children": [],
    }

    parent["children"].append(inode_id)

    save_metadata(metadata)


# ==========================================
# MEMBUAT FILE
# ==========================================


def create_file(path, current_dir):

    metadata = read_metadata()

    parent_id, name = get_parent_path(path, current_dir)

    parent = metadata["inodes"][parent_id]

    if parent["type"] != "directory":
        raise ValueError("Lokasi tujuan bukan folder!")

    for child_id in parent["children"]:
        child = metadata["inodes"][str(child_id)]

        if child["name"] == name:
            raise ValueError("Nama sudah digunakan!")

    check_inode_capacity(metadata)

    inode_id = metadata["next_inode"]

    metadata["next_inode"] += 1

    metadata["inodes"][str(inode_id)] = {
        "name": name,
        "type": "file",
        "parent": int(parent_id),
        "size": 0,
        "blocks": [],
        "children": [],
    }

    parent["children"].append(inode_id)

    save_metadata(metadata)


# ==========================================
# MENGHITUNG BLOK TERPAKAI
# ==========================================


def get_used_blocks(metadata):

    used = set()

    for inode in metadata["inodes"].values():
        for block in inode["blocks"]:
            used.add(block)

    return used


# ==========================================
# MENULIS FILE
# ==========================================


def write_file(path, content, current_dir):

    metadata = read_metadata()

    inode_id = resolve_path(path, current_dir)

    inode = metadata["inodes"][inode_id]

    if inode["type"] != "file":
        raise ValueError("Path bukan file!")

    data = content.encode("utf-8")

    required_blocks = (len(data) + BLOCK_SIZE - 1) // BLOCK_SIZE

    used_blocks = get_used_blocks(metadata)

    old_blocks = set(inode["blocks"])

    available_blocks = [
        block
        for block in range(TOTAL_BLOCKS)
        if block not in used_blocks or block in old_blocks
    ]

    if len(available_blocks) < required_blocks:
        raise ValueError("Ruang disk tidak mencukupi!")

    new_blocks = available_blocks[:required_blocks]

    for index, block in enumerate(new_blocks):
        start = index * BLOCK_SIZE
        end = start + BLOCK_SIZE

        write_block(block, data[start:end])

    inode["size"] = len(data)
    inode["blocks"] = new_blocks

    save_metadata(metadata)


# ==========================================
# MEMBACA FILE
# ==========================================


def read_file(path, current_dir):

    metadata = read_metadata()

    inode_id = resolve_path(path, current_dir)

    inode = metadata["inodes"][inode_id]

    if inode["type"] != "file":
        raise ValueError("Path bukan file!")

    data = bytearray()

    for block in inode["blocks"]:
        data.extend(read_block(block))

    content = bytes(data[: inode["size"]])

    return content.decode("utf-8")


# ==========================================
# MELIHAT ISI FOLDER
# ==========================================


def list_directory(path, current_dir):

    metadata = read_metadata()

    inode_id = resolve_path(path, current_dir)

    inode = metadata["inodes"][inode_id]

    if inode["type"] != "directory":
        raise ValueError("Path bukan folder!")

    result = []

    for child_id in inode["children"]:
        child = metadata["inodes"][str(child_id)]

        result.append(
            {
                "id": child_id,
                "name": child["name"],
                "type": child["type"],
                "size": child["size"],
            }
        )

    return result


# ==========================================
# BERPINDAH DIREKTORI
# ==========================================


def change_directory(path, current_dir):

    inode_id = resolve_path(path, current_dir)

    metadata = read_metadata()

    if metadata["inodes"][inode_id]["type"] != "directory":
        raise ValueError("Tujuan bukan folder!")

    return int(inode_id)


# ==========================================
# MENAMPILKAN LOKASI SAAT INI
# ==========================================


def get_current_path(current_dir):

    metadata = read_metadata()

    inodes = metadata["inodes"]

    current = str(current_dir)

    parts = []

    while current != "0":
        inode = inodes[current]

        parts.append(inode["name"])

        current = str(inode["parent"])

    return "/" + "/".join(reversed(parts))


# ==========================================
# MENGHAPUS FILE
# ==========================================


def delete_file(path, current_dir):

    metadata = read_metadata()

    inode_id = resolve_path(path, current_dir)
    inode = metadata["inodes"][inode_id]

    if inode["type"] != "file":
        raise ValueError("Objek tersebut bukan file!")

    parent_id = str(inode["parent"])

    metadata["inodes"][parent_id]["children"].remove(int(inode_id))

    del metadata["inodes"][inode_id]

    save_metadata(metadata)


# ==========================================
# MENGHAPUS FOLDER KOSONG
# ==========================================


def remove_directory(path, current_dir):

    metadata = read_metadata()

    inode_id = resolve_path(path, current_dir)
    inode = metadata["inodes"][inode_id]

    if inode_id == "0":
        raise ValueError("Root directory tidak boleh dihapus!")

    if inode["type"] != "directory":
        raise ValueError("Objek tersebut bukan folder!")

    if inode["children"]:
        raise ValueError("Folder tidak kosong!")

    parent_id = str(inode["parent"])

    metadata["inodes"][parent_id]["children"].remove(int(inode_id))

    del metadata["inodes"][inode_id]

    save_metadata(metadata)


# ==========================================
# MENGGANTI NAMA FILE ATAU FOLDER
# ==========================================


def rename_item(path, new_name, current_dir):

    if not new_name or "/" in new_name or new_name in (".", ".."):
        raise ValueError("Nama baru tidak valid!")

    metadata = read_metadata()

    inode_id = resolve_path(path, current_dir)
    inode = metadata["inodes"][inode_id]

    if inode_id == "0":
        raise ValueError("Nama root tidak boleh diubah!")

    parent_id = str(inode["parent"])
    parent = metadata["inodes"][parent_id]

    for child_id in parent["children"]:
        child = metadata["inodes"][str(child_id)]

        if child["name"] == new_name:
            raise ValueError("Nama sudah digunakan!")

    inode["name"] = new_name

    save_metadata(metadata)


# ==========================================
# MENYALIN FILE
# ==========================================


def copy_file(source, destination, current_dir):
    source_id = resolve_path(source, current_dir)

    metadata = read_metadata()
    source_inode = metadata["inodes"][source_id]

    if source_inode["type"] != "file":
        raise ValueError("Hanya file yang dapat disalin!")

    content = read_file(source, current_dir)

    try:
        destination_id = resolve_path(destination, current_dir)
        destination_inode = metadata["inodes"][destination_id]

        if destination_id == source_id:
            raise ValueError("Sumber dan tujuan tidak boleh sama!")

        if destination_inode["type"] == "directory":
            destination_path = destination.rstrip("/") + "/" + source_inode["name"]

            try:
                existing_id = resolve_path(destination_path, current_dir)

                if metadata["inodes"][existing_id]["type"] != "file":
                    raise ValueError("Nama tujuan sudah digunakan!")

                write_file(destination_path, content, current_dir)

            except ValueError as error:
                if not str(error).startswith("Path tidak ditemukan:"):
                    raise

                create_file(destination_path, current_dir)
                write_file(destination_path, content, current_dir)

        elif destination_inode["type"] == "file":
            write_file(destination, content, current_dir)

        else:
            raise ValueError("Tujuan tidak valid!")

    except ValueError as error:
        if not str(error).startswith("Path tidak ditemukan:"):
            raise

        create_file(destination, current_dir)
        write_file(destination, content, current_dir)


# ==========================================
# MEMINDAHKAN FILE ATAU FOLDER
# ==========================================


def move_item(source, destination, current_dir):

    metadata = read_metadata()

    source_id = resolve_path(source, current_dir)
    destination_id = resolve_path(destination, current_dir)

    if source_id == "0":
        raise ValueError("Root directory tidak dapat dipindahkan!")

    source_inode = metadata["inodes"][source_id]
    destination_inode = metadata["inodes"][destination_id]

    if destination_inode["type"] != "directory":
        raise ValueError("Tujuan harus berupa folder!")

    if source_inode["parent"] == int(destination_id):
        raise ValueError("Objek sudah berada di folder tujuan!")

    if source_inode["type"] == "directory":
        current = destination_id

        while current != "0":
            if current == source_id:
                raise ValueError(
                    "Folder tidak dapat dipindahkan ke dalam dirinya sendiri!"
                )

            parent = metadata["inodes"][current]["parent"]
            current = str(parent)

    for child_id in destination_inode["children"]:
        child = metadata["inodes"][str(child_id)]

        if child["name"] == source_inode["name"]:
            raise ValueError("Nama sudah digunakan di folder tujuan!")

    old_parent_id = str(source_inode["parent"])

    metadata["inodes"][old_parent_id]["children"].remove(int(source_id))

    destination_inode["children"].append(int(source_id))

    source_inode["parent"] = int(destination_id)

    save_metadata(metadata)


# ==========================================
# MEMERIKSA INTEGRITAS FILESYSTEM
# ==========================================


# ==========================================
# MEMERIKSA INTEGRITAS FILESYSTEM
# ==========================================


def check_filesystem():

    errors = []

    # MEMBACA METADATA
    try:
        metadata = read_metadata()
    except (OSError, ValueError, KeyError) as error:
        return [f"Metadata tidak dapat dibaca: {error}"]

    # MEMERIKSA STRUKTUR METADATA
    if not isinstance(metadata, dict):
        return ["Struktur metadata tidak valid!"]

    if "inodes" not in metadata:
        return ["Data inode tidak ditemukan!"]

    inodes = metadata["inodes"]

    if not isinstance(inodes, dict):
        return ["Struktur inode tidak valid!"]

    # MEMERIKSA ROOT DIRECTORY
    root = inodes.get("0")

    if root is None:
        errors.append("Root directory tidak ditemukan!")

    # MEMERIKSA INODE
    required_fields = [
        "name",
        "type",
        "parent",
        "size",
        "blocks",
        "children",
    ]

    for inode_id, inode in inodes.items():
        if not isinstance(inode, dict):
            errors.append(f"Inode {inode_id}: struktur tidak valid!")
            continue

        # MEMERIKSA ATRIBUT INODE
        for field in required_fields:
            if field not in inode:
                errors.append(f"Inode {inode_id}: atribut {field} tidak ditemukan!")

        if any(field not in inode for field in required_fields):
            continue

        # MEMERIKSA ID INODE
        if not str(inode_id).isdigit():
            errors.append(f"ID inode {inode_id} tidak valid!")

        # MEMERIKSA NAMA
        if not isinstance(inode["name"], str) or not inode["name"]:
            errors.append(f"Inode {inode_id}: nama tidak valid!")

        # MEMERIKSA TIPE
        if inode["type"] not in ("file", "directory"):
            errors.append(f"Inode {inode_id}: tipe tidak valid!")
            continue

        # MEMERIKSA UKURAN
        if not isinstance(inode["size"], int) or inode["size"] < 0:
            errors.append(f"Inode {inode_id}: ukuran tidak valid!")
            continue

        # MEMERIKSA BLOCK
        if not isinstance(inode["blocks"], list):
            errors.append(f"Inode {inode_id}: struktur block tidak valid!")
            continue

        # MEMERIKSA CHILD
        if not isinstance(inode["children"], list):
            errors.append(f"Inode {inode_id}: struktur child tidak valid!")
            continue

        # DIRECTORY TIDAK BOLEH MEMILIKI BLOCK
        if inode["type"] == "directory":
            if inode["blocks"]:
                errors.append(f"Inode {inode_id}: folder memiliki block!")

            if inode["size"] != 0:
                errors.append(f"Inode {inode_id}: ukuran folder tidak valid!")

        # FILE TIDAK BOLEH MEMILIKI CHILD
        if inode["type"] == "file":
            if inode["children"]:
                errors.append(f"Inode {inode_id}: file memiliki child!")

            required_blocks = (inode["size"] + BLOCK_SIZE - 1) // BLOCK_SIZE

            if len(inode["blocks"]) != required_blocks:
                errors.append(f"Inode {inode_id}: jumlah block tidak sesuai!")

        # MEMERIKSA ALOKASI BLOCK
        for block in inode["blocks"]:
            if not isinstance(block, int) or isinstance(block, bool):
                errors.append(f"Inode {inode_id}: nomor block tidak valid!")
                continue

            if not 0 <= block < TOTAL_BLOCKS:
                errors.append(f"Inode {inode_id}: block di luar kapasitas!")
                continue

            for other_id, other_inode in inodes.items():
                if other_id == inode_id:
                    continue

                if not isinstance(other_inode, dict):
                    continue

                other_blocks = other_inode.get("blocks", [])

                if not isinstance(other_blocks, list):
                    continue

                if block in other_blocks:
                    errors.append(f"Block {block} digunakan lebih dari satu inode!")
                    break

        # MEMERIKSA PARENT
        if inode_id == "0":
            if inode["parent"] is not None:
                errors.append("Parent root directory tidak valid!")

        else:
            parent_id = str(inode["parent"])

            if parent_id not in inodes:
                errors.append(f"Inode {inode_id}: parent tidak ditemukan!")

            elif isinstance(inodes[parent_id], dict):
                parent = inodes[parent_id]

                if parent.get("type") != "directory":
                    errors.append(f"Inode {inode_id}: parent bukan folder!")

                elif isinstance(parent.get("children"), list):
                    try:
                        if int(inode_id) not in parent["children"]:
                            errors.append(
                                f"Inode {inode_id}: tidak terdaftar di parent!"
                            )
                    except ValueError:
                        errors.append(f"Inode {inode_id}: ID inode tidak valid!")

                # MEMERIKSA CHILD
        if inode["type"] == "directory":
            if len(inode["children"]) != len(
                {str(child_id) for child_id in inode["children"]}
            ):
                errors.append(
                    f"Inode {inode_id}: terdapat child duplikat!"
                )

            for child_id in inode["children"]:
                child_id = str(child_id)

                if child_id not in inodes:
                    errors.append(
                        f"Inode {inode_id}: child tidak ditemukan!"
                    )

                elif (
                    isinstance(inodes[child_id], dict)
                    and str(inodes[child_id].get("parent")) != inode_id
                ):
                    errors.append(
                        f"Inode {child_id}: parent tidak sesuai!"
                    )

    # MEMERIKSA SIKLUS DAN ORPHAN INODE
    reported_cycles = set()

    for inode_id in inodes:
        current_id = str(inode_id)
        visited = {}
        chain = []

        while current_id != "0":
            if current_id in visited:
                cycle = chain[visited[current_id] :]
                cycle_key = frozenset(cycle)

                if cycle_key not in reported_cycles:
                    reported_cycles.add(cycle_key)

                    cycle_path = " -> ".join(cycle + [current_id])

                    errors.append(f"Siklus direktori terdeteksi: {cycle_path}")

                break

            if current_id not in inodes:
                break

            current_inode = inodes[current_id]

            if not isinstance(current_inode, dict):
                break

            visited[current_id] = len(chain)
            chain.append(current_id)

            parent_id = current_inode.get("parent")

            if parent_id is None:
                errors.append(f"Inode {inode_id}: tidak terhubung ke root directory!")
                break

            current_id = str(parent_id)

            if current_id not in inodes:
                break

    # MEMERIKSA NEXT INODE
    next_inode = metadata.get("next_inode")

    if not isinstance(next_inode, int) or isinstance(next_inode, bool):
        errors.append("Next inode tidak valid!")

    else:
        numeric_ids = [int(inode_id) for inode_id in inodes if str(inode_id).isdigit()]

        if numeric_ids and next_inode <= max(numeric_ids):
            errors.append("Next inode tidak valid!")

    # MEMERIKSA SUPERBLOCK
    try:
        superblock = read_superblock()

        if superblock.get("block_size") != BLOCK_SIZE:
            errors.append("Block size tidak sesuai konfigurasi!")

        if superblock.get("total_blocks") != TOTAL_BLOCKS:
            errors.append("Total block tidak sesuai konfigurasi!")

        if superblock.get("total_inodes") != TOTAL_INODES:
            errors.append("Total inode tidak sesuai konfigurasi!")

    except (OSError, ValueError, KeyError) as error:
        errors.append(f"Superblock tidak valid: {error}")

    return errors


# ==========================================
# INFORMASI DETAIL FILE ATAU FOLDER
# ==========================================


def get_item_info(path, current_dir):
    metadata = read_metadata()

    inode_id = resolve_path(path, current_dir)
    inode = metadata["inodes"][inode_id]

    if inode["parent"] is None:
        location = "/"
    else:
        location = get_current_path(inode["parent"])

    return {
        "id": inode_id,
        "name": inode["name"],
        "type": inode["type"],
        "size": inode["size"],
        "location": location,
        "blocks": len(inode["blocks"]),
        "children": len(inode["children"]),
    }


# ==========================================
# MENAMPILKAN STRUKTUR DIREKTORI
# ==========================================


def get_directory_tree(path, current_dir):
    metadata = read_metadata()

    root_id = resolve_path(path, current_dir)
    root_inode = metadata["inodes"][root_id]

    if root_inode["type"] != "directory":
        raise ValueError("Path bukan folder!")

    result = [root_inode["name"]]

    def build_tree(directory_id, prefix):
        directory = metadata["inodes"][str(directory_id)]
        children = directory["children"]

        for index, child_id in enumerate(children):
            child = metadata["inodes"][str(child_id)]

            is_last = index == len(children) - 1

            if is_last:
                connector = "└── "
                next_prefix = prefix + "    "
            else:
                connector = "├── "
                next_prefix = prefix + "│   "

            result.append(prefix + connector + child["name"])

            if child["type"] == "directory":
                build_tree(child_id, next_prefix)

    build_tree(root_id, "")

    return result
