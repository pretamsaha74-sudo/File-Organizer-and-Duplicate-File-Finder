from pathlib import Path
import hashlib
import shutil
from collections import defaultdict

def get_folder():
    """Ask the user for a folder path and validate it."""
    folder_text = input("Enter folder path: ").strip().strip('"')
    folder = Path(folder_text).expanduser()

    if not folder.exists():
        print("Error: This folder does not exist.")
        return None
    if not folder.is_dir():
        print("Error: The given path is not a folder.")
        return None

    return folder.resolve()


def get_category(file_path):
    """Return a category based on the file extension."""
    extension = file_path.suffix.lower()

    categories = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg"],
        "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".odt"],
        "Spreadsheets": [".xls", ".xlsx", ".csv", ".ods"],
        "Videos": [".mp4", ".mkv", ".mov", ".avi", ".webm"],
        "Audio": [".mp3", ".wav", ".aac", ".flac", ".ogg"],
        "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
        "Code": [".py", ".c", ".cpp", ".java", ".html", ".css", ".js"],
    }

    for category, extensions in categories.items():
        if extension in extensions:
            return category

    return "Others"


def unique_destination(destination):
    """Avoid overwriting a file with the same name."""
    if not destination.exists():
        return destination

    parent = destination.parent
    stem = destination.stem
    suffix = destination.suffix
    counter = 1

    while True:
        candidate = parent / f"{stem}_{counter}{suffix}"
        if not candidate.exists():
            return candidate
        counter += 1


def organize_files():
    """Move files in the selected folder into category folders."""
    folder = get_folder()
    if folder is None:
        return

    files = [item for item in folder.iterdir() if item.is_file()]
    if not files:
        print("No files found in this folder.")
        return

    moved_count = 0
    for file_path in files:
        category = get_category(file_path)
        category_folder = folder / category
        category_folder.mkdir(exist_ok=True)

        destination = unique_destination(category_folder / file_path.name)

        try:
            shutil.move(str(file_path), str(destination))
            print(f"Moved: {file_path.name} -> {category}/")
            moved_count += 1
        except OSError as error:
            print(f"Could not move {file_path.name}: {error}")

    print(f"\nOrganization complete. Files moved: {moved_count}")


def calculate_hash(file_path):
    """Create a SHA-256 hash by reading a file in small blocks."""
    sha256 = hashlib.sha256()

    try:
        with file_path.open("rb") as file:
            for block in iter(lambda: file.read(1024 * 1024), b""):
                sha256.update(block)
        return sha256.hexdigest()
    except OSError as error:
        print(f"Could not read {file_path.name}: {error}")
        return None


def find_duplicate_files():
    """Find files with identical content using size and SHA-256 hash."""
    folder = get_folder()
    if folder is None:
        return

    hash_groups = defaultdict(list)
    scanned_count = 0

   
    for file_path in folder.rglob("*"):
        if file_path.is_file():
            scanned_count += 1
            try:
                file_size = file_path.stat().st_size
            except OSError:
                continue

            key_hash = calculate_hash(file_path)
            if key_hash:
                hash_groups[(file_size, key_hash)].append(file_path)

    duplicate_groups = [
        paths for paths in hash_groups.values() if len(paths) > 1
    ]

    print(f"\nFiles scanned: {scanned_count}")
    if not duplicate_groups:
        print("No duplicate files found.")
        return

    print(f"Duplicate groups found: {len(duplicate_groups)}")
    for group_number, paths in enumerate(duplicate_groups, start=1):
        print(f"\nDuplicate Group {group_number}:")
        for path in paths:
            print(f"  {path}")

    print("\nNote: No files were deleted or changed.")


def search_file():
    """Search for a file by full or partial name."""
    folder = get_folder()
    if folder is None:
        return

    search_text = input("Enter file name or part of name: ").strip().lower()
    if not search_text:
        print("Please enter a search name.")
        return

    matches = [
        path for path in folder.rglob("*")
        if path.is_file() and search_text in path.name.lower()
    ]

    if matches:
        print(f"\nFound {len(matches)} matching file(s):")
        for path in matches:
            print(path)
    else:
        print("No matching file found.")


def display_file_report():
    """Display file counts and total storage size by category."""
    folder = get_folder()
    if folder is None:
        return

    counts = defaultdict(int)
    sizes = defaultdict(int)
    total_files = 0
    total_size = 0

    for file_path in folder.rglob("*"):
        if file_path.is_file():
            try:
                size = file_path.stat().st_size
            except OSError:
                continue

            category = get_category(file_path)
            counts[category] += 1
            sizes[category] += size
            total_files += 1
            total_size += size

    print("\n========== FILE REPORT ==========")
    print(f"Total files: {total_files}")
    print(f"Total size: {total_size / (1024 * 1024):.2f} MB")
    print("\nCategory-wise details:")

    for category in sorted(counts):
        size_mb = sizes[category] / (1024 * 1024)
        print(f"{category:15} {counts[category]:5} file(s)  {size_mb:.2f} MB")

def main():
    while True:
        print("\n========================================")
        print(" FILE ORGANIZER AND DUPLICATE FILE FINDER")
        print("========================================")
        print("1. Organize Files")
        print("2. Find Duplicate Files")
        print("3. Search File")
        print("4. Display File Report")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            organize_files()
        elif choice == "2":
            find_duplicate_files()
        elif choice == "3":
            search_file()
        elif choice == "4":
            display_file_report()
        elif choice == "5":
            print("Thank you for using the File Organizer.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")

if __name__ == "__main__":
    main()