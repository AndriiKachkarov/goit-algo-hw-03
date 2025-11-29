import argparse
import shutil
from pathlib import Path

def recursive_copy_file_and_sort(source_path: Path, destination_path: Path):
    """
    Recursively iterates through the source directory, copies files to the
    destination directory, and sorts them into subdirectories based on their
    file extension.

    Args:
        source_path (Path): The path to the source directory.
        destination_path (Path): The path to the destination directory.
    """
    print(f"Entering directory: {source_path}")
    try:
        for item in source_path.iterdir():
            if item.is_dir():
                recursive_copy_file_and_sort(item, destination_path)
            elif item.is_file():
                copy_file_and_sort(item, destination_path)
            else:
                print(f"Skipping unsupported item type: {item}")

    except PermissionError:
        print(f"Error: Permission denied to access: {source_path}")
    except OSError as e:
        print(f"Error: An OS error occurred while processing {source_path}: {e}")
    except Exception as e:
        print(f"Error: An unexpected error occurred while processing {source_path}: {e}")

def copy_file_and_sort(file_path: Path, destination_root: Path):
    """
    Copies a file to a subdirectory within the destination root. The subdirectory
    name is determined by the file's extension.

    Args:
        file_path (Path): The path to the file to be copied.
        destination_root (Path): The root path of the destination directory.
    """
    file_extension = file_path.suffix.lstrip('.')
    if not file_extension:
        file_extension = "no_extension" # Handle files without an extension

    target_dir = destination_root / file_extension

    try:
        target_dir.mkdir(parents=True, exist_ok=True)
        print(f"Created directory: {target_dir}")

        target_file_path = target_dir / file_path.name

        shutil.copy2(file_path, target_file_path)
        print(f"Copied: '{file_path.name}' to '{target_dir}'")

    except PermissionError:
        print(f"Error: Permission denied to copy file or create directory for: {file_path.name}")
    except shutil.Error as e:
        print(f"Error: Copying error for file {file_path.name}: {e}")
    except OSError as e:
        print(f"Error: An OS error occurred (e.g., disk full) for {file_path.name}: {e}")
    except Exception as e:
        print(f"Error: An unexpected error occurred while copying {file_path.name}: {e}")


def main():
    """
    Parses command-line arguments and initiates the recursive copy and sort process.
    """
    parser = argparse.ArgumentParser(
        description="Recursively copies files from a source directory to a destination directory, sorting them into subdirectories based on file extension.",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument(
        "source_dir",
        type=str,
        help="Path to the source directory."
    )
    parser.add_argument(
        "destination_dir",
        type=str,
        nargs='?',
        default="dist",
        help="Path to the destination directory (default: 'dist')."
    )

    args = parser.parse_args()

    source_path = Path(args.source_dir)
    destination_path = Path(args.destination_dir)

    print("-" * 50)
    print(f"Starting file sorting utility...")
    print(f"Source Directory: {source_path.resolve()}")
    print(f"Destination Directory: {destination_path.resolve()}")
    print("-" * 50)

    if not source_path.is_dir():
        print(f"Error: Source path is not a valid directory or does not exist: {source_path}")
        return

    try:
        destination_path.mkdir(parents=True, exist_ok=True)
        print(f"Destination directory ensured: {destination_path}")
    except Exception as e:
        print(f"Error creating destination directory {destination_path}: {e}")
        return

    recursive_copy_file_and_sort(source_path, destination_path)

    print("-" * 50)
    print("File sorting and copying complete.")

if __name__ == "__main__":
    main()
