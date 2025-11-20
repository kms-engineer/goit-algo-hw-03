import shutil
import sys
from pathlib import Path


class FileSorter:

    def __init__(self, source_dir: str, destination_dir: str = 'dist'):
        self.source_dir = Path(source_dir)
        self.destination_dir = Path(destination_dir)
        self.copied_files = 0
        self.skipped_files = 0
        self._validate_source()

    def _validate_source(self) -> None:
        if not self.source_dir.exists():
            raise FileNotFoundError(f"Directory '{self.source_dir}' does not exist")

        if not self.source_dir.is_dir():
            raise NotADirectoryError(f"'{self.source_dir}' is not a directory")

    def _copy_file(self, file_path: Path) -> None:
        if not file_path.suffix:
            print(f"Warning: Skipped '{file_path.name}' - no extension")
            self.skipped_files += 1
            return

        extension = file_path.suffix[1:]
        destination_folder = self.destination_dir / extension
        destination_folder.mkdir(parents=True, exist_ok=True)

        shutil.copy(file_path, destination_folder)
        self.copied_files += 1
        print(f"Copied: {file_path.name} to {extension}")

    def _process_directory(self, directory: Path) -> None:
        try:
            for item in directory.iterdir():
                if item.is_file():
                    self._copy_file(item)
                elif item.is_dir():
                    self._process_directory(item)
        except PermissionError as e:
            print(f"Permission denied: {directory} - {e}")

    def run(self) -> None:
        print(f"Copying files from '{self.source_dir}' to '{self.destination_dir}'")
        print(f"Sorting by file extensions.\n")

        self._process_directory(self.source_dir)

        print(f"\nCompleted!")
        print(f"Total files copied: {self.copied_files}")
        if self.skipped_files > 0:
            print(f"Files skipped (no extension): {self.skipped_files}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 task1.py <source_dir> [destination_dir]")
        print("  source_dir      - directory to copy files from")
        print("  destination_dir - directory to copy files to (default: 'dist')")
        sys.exit(1)

    source_dir = sys.argv[1]
    destination_dir = sys.argv[2] if len(sys.argv) > 2 else 'dist'

    try:
        sorter = FileSorter(source_dir, destination_dir)
        sorter.run()
    except (FileNotFoundError, NotADirectoryError, PermissionError) as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()