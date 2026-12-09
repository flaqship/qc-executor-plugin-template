import argparse
from pathlib import Path

# TODO: Add more files in here, if necessary.
FILES_WITH_SYMBOLS = [
    Path("src/qc_executor_mybackend/__init__.py"),
    Path("src/qc_executor_mybackend/mybackend_circuit.py"),
    Path("src/qc_executor_mybackend/mybackend_executor.py"),
    Path("src/qc_executor_mybackend/mybackend_operator.py"),
    Path("tests/conftest.py"),
    Path("tests/test_executor.py"),
    Path("tests/test_native_types.py"),
    Path("tests/test_registration.py"),
    Path("examples/basic_usage.ipynb"),
]

FILES_TO_RENAME = [
    Path("src/qc_executor_mybackend/mybackend_circuit.py"),
    Path("src/qc_executor_mybackend/mybackend_executor.py"),
    Path("src/qc_executor_mybackend/mybackend_operator.py"),
]

FOLDERS_TO_RENAME = [
    Path("src/qc_executor_mybackend"),
]

def validate_paths(paths: list[Path]) -> None:
    for path in paths:
        if not path.exists():
            raise FileNotFoundError(f"Path {path} does not exist.")


TYPE_SYMBOLS = [
    "MyBackend",
]

NAME_SYMBOLS = [
    "mybackend",
]


# TODO: Methods to rename symbols
def rename_type_in_file(file_path: Path, TypeName: str) -> None:
    raise NotImplementedError("This function is not yet implemented.")

def rename_doc_string_in_file(file_path: Path, TypeName: str, backend_name: str) -> None:
    raise NotImplementedError("This function is not yet implemented.")

def rename_symbols_in_filenames(file_path: Path, backend_name: str) -> None:
    if (not file_path.is_file()):
        raise FileNotFoundError(f"Path {file_path} is not a file.")
    for name_symbol in NAME_SYMBOLS:
        if name_symbol in file_path.name:
            new_file_name = file_path.name.replace(name_symbol, backend_name)
            new_file_path = file_path.parent / new_file_name
            file_path.rename(new_file_path)

def rename_symbols_in_foldernames(folder_path: Path, backend_name: str) -> None:
    if (not folder_path.is_dir()):
        raise NotADirectoryError(f"Path {folder_path} is not a directory.")
    for name_symbol in NAME_SYMBOLS:
        if name_symbol in folder_path.name:
            new_folder_name = folder_path.name.replace(name_symbol, backend_name)
            new_folder_path = folder_path.parent / new_folder_name
            folder_path.rename(new_folder_path)

    

def main() -> None:
    validate_paths(FILES_WITH_SYMBOLS)
    validate_paths(FILES_TO_RENAME)
    validate_paths(FOLDERS_TO_RENAME)
    print("All paths validated. Proceeding with renaming...")

    parser = argparse.ArgumentParser(description="Rename the MyBackend symbols in this qc-executor plugin template.")
    parser.add_argument("TypeName", help="The backend typename")
    parser.add_argument("backend_name", help="The name of the backend with which it gets registered")
    # parser.add_argument("backend_alias", help="The backend's alias to get picked up by the registry")

    # parser.add_argument("paths", nargs="+", type=Path)
    
    args = parser.parse_args()
    # for file_path in FILES_WITH_SYMBOLS:
    #     rename_type_in_file(file_path, args.TypeName)
    #     rename_doc_string_in_file(file_path, args.TypeName, args.backend_name)
    for file_path in FILES_TO_RENAME:
        rename_symbols_in_filenames(file_path, args.backend_name)
    for folder_path in FOLDERS_TO_RENAME:
        rename_symbols_in_foldernames(folder_path, args.backend_name)

    print("Renaming complete. Please check the files and folders to ensure everything is correct - also in the git history.")

if __name__ == "__main__":
    main()
