import argparse
import shutil
from pathlib import Path
import sys

# Global State for All/Skip Actions
USER_ACTION = {
    "replace_all": False,
    "skip_all": False
}


def get_user_conflict_action(filename: str):
    """
    Prompts the user for action when a file conflict is detected.
    Returns: 'r' (replace), 's' (skip), 'ra' (replace-all), 'sa' (skip-all)
    """
    prompt = (
        f"Conflict detected for file '{filename}'. Choose an action:\n"
        f"[r]eplace, [s]kip, replace-[a]ll, skip-[A]ll: "
    )

    while True:
        try:
            choice = input(prompt).strip()
            if choice in ('r', 's', 'a', 'A'):
                if choice == 'a':
                    return 'ra'  # Replace-all
                elif choice == 'A':
                    return 'sa'  # Skip-all
                return choice
            else:
                print("Invalid input. Please enter r, s, a, or A.")
        except EOFError:
            # Handle Ctrl+D/Ctrl+Z case (non-interactive session)
            print("\nNon-interactive session detected. Skipping file.")
            return 's'
        except KeyboardInterrupt:
            # Handle Ctrl+C (exit)
            print("\nOperation interrupted by user. Exiting.")
            sys.exit(1)


def recursive_copy_file_and_sort(source_path: Path, destination_path: Path):
    """
    Recursively iterates through the source directory.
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
        print(
            f"Error: An OS error occurred while processing {source_path}: {e}")
    except Exception as e:
        print(
            f"Error: An unexpected error occurred while processing {source_path}: {e}")


def copy_file_and_sort(file_path: Path, destination_root: Path):
    """
    Copies a file to a subdirectory within the destination root, handling
    name conflicts based on user input (replace, skip, replace-all, skip-all).
    """
    file_extension = file_path.suffix.lstrip('.')
    if not file_extension:
        file_extension = "no_extension"  # Handle files without an extension

    target_dir = destination_root / file_extension
    target_file_path = target_dir / file_path.name

    try:
        target_dir.mkdir(parents=True, exist_ok=True)

        if target_file_path.exists():
            action = None

            if USER_ACTION["skip_all"]:
                action = 's'
            elif USER_ACTION["replace_all"]:
                action = 'r'
            else:
                # Ask user if no 'all' action is set
                action = get_user_conflict_action(file_path.name)

            if action == 's':
                print(f"Skipped: '{file_path.name}' (already exists)")
                return

            elif action == 'sa':
                USER_ACTION["skip_all"] = True
                print(f"Skipped: '{file_path.name}' (Skip-All activated)")
                return

            elif action == 'ra':
                USER_ACTION["replace_all"] = True
                # Fall through to the copy operation below

            elif action == 'r':
                # Fall through to the copy operation below
                pass

        shutil.copy2(file_path, target_file_path)

        if USER_ACTION["replace_all"]:
            print(f"Replaced: '{file_path.name}' (Replace-All)")
        else:
            print(f"Copied: '{file_path.name}' to '{target_dir}'")

    except PermissionError:
        print(
            f"Error: Permission denied to copy file or create directory for: {file_path.name}")
    except shutil.Error as e:
        print(f"Error: Copying error for file {file_path.name}: {e}")
    except OSError as e:
        print(
            f"Error: An OS error occurred (e.g., disk full) for {file_path.name}: {e}")
    except Exception as e:
        print(
            f"Error: An unexpected error occurred while copying {file_path.name}: {e}")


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
        print(
            f"Error: Source path is not a valid directory or does not exist: {source_path}")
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
