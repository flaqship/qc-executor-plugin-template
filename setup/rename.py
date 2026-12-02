import argparse
from pathlib import Path

# TODO: List of files to rename symbols in. Maybe do a list in a file and read it in here.
FILES_WITH_SYMBOLS = []
FILES_TO_RENAME = []

# TODO: Methods to rename symbols
def rename_type_in_file(file_path: Path) -> None:
    raise NotImplementedError("This function is not yet implemented.")

def rename_doc_string_in_file(file_path: Path) -> None:
    raise NotImplementedError("This function is not yet implemented.")

def rename_symbols_in_filenames(file_path: Path) -> None:
    raise NotImplementedError("This function is not yet implemented.")

def rename_symbols_in_foldernames(file_path: Path) -> None:
    raise NotImplementedError("This function is not yet implemented.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Rename the MyBackend symbols in this qc-executor plugin template.")
    parser.add_argument("registered_backendname", help="The name of the backend with which it gets registered")
    parser.add_argument("backend_typename", help="The backend typename")
    parser.add_argument("backend_alias", help="The backend's alias to get picked up by the registry")

    # parser.add_argument("paths", nargs="+", type=Path)
    
    args = parser.parse_args()
    # TODO: Call methods
    print(f"Renaming symbols in files: {FILES_WITH_SYMBOLS}")

if __name__ == "__main__":
    main()
