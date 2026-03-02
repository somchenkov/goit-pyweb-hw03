import os
import sys
import shutil
from multiprocessing import Pool, cpu_count


def validate_arguments():
    if len(sys.argv) != 3:
        print("Usage: python main.py <source_folder> <destination_folder>")
        sys.exit(1)

    source = sys.argv[1]
    destination = sys.argv[2]

    if not os.path.isdir(source):
        print("Source folder does not exist.")
        sys.exit(1)

    os.makedirs(destination, exist_ok=True)

    return source, destination


def get_all_files(source_folder):
    all_files = []
    for root, _, files in os.walk(source_folder):
        for file in files:
            full_path = os.path.join(root, file)
            all_files.append(full_path)
    return all_files


def get_file_extension(file_path):
    _, ext = os.path.splitext(file_path)
    return ext.lower().replace('.', '') or "no_extension"


def copy_file(args):
    file_path, destination_folder = args
    extension = get_file_extension(file_path)

    target_folder = os.path.join(destination_folder, extension)
    os.makedirs(target_folder, exist_ok=True)

    shutil.copy2(file_path, target_folder)


def sort_files_parallel(source_folder, destination_folder):
    files = get_all_files(source_folder)

    # Prepare arguments for workers
    tasks = [(file_path, destination_folder) for file_path in files]

    # Use number of CPU cores
    with Pool(cpu_count()) as pool:
        pool.map(copy_file, tasks)


def main():
    source, destination = validate_arguments()
    sort_files_parallel(source, destination)
    print("Files sorted successfully.")


if __name__ == "__main__":
    main()