from pathlib import Path
import argparse
import logging

# Maps file extensions to their destination folder
FOLDER_MAP = {
    ".jpg": "Images", ".jpeg": "Images", ".png": "Images", ".gif": "Images",
    ".pdf": "Documents", ".docx": "Documents", ".txt": "Documents", ".xlsx": "Documents",
    ".mp3": "Audio", ".wav": "Audio", ".aac": "Audio",
    ".mp4": "Video", ".mov": "Video", ".avi": "Video",
}


def setup_logging():
    """
    Sets up logging to write to both the terminal and a log file.
    """
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler("organizer.log"),  # saves to a file
            logging.StreamHandler()                 # still prints to terminal
        ]
    )


def scan_folder(folder_path):
    """
    Scans a folder and returns a list of all files in it.

    Args:
        folder_path (str): Path to the folder to scan.

    Returns:
        list: A list of Path objects for each file found.
    """
    path = Path(folder_path)

    # Check the folder actually exists
    if not path.exists():
        logging.info(f"Folder '{folder_path}' does not exist.")
        return []

    # Make sure it's a folder, not a file
    if not path.is_dir():
        logging.info(f"'{folder_path}' is not a folder.")
        return []

    # Only grab files, skip any subfolders
    files = [f for f in path.iterdir() if f.is_file()]

    logging.info(f"Found {len(files)} file(s) in '{folder_path}'")
    for file in files:
        logging.info(f"  {file.name}")

    return files


def organize_files(files, folder_path):
    """
    Moves files into subfolders based on their file extension.

    Args:
        files (list): List of Path objects to organize.
        folder_path (str): Path to the root folder being organized.
    """
    import shutil

    for file in files:
        # Look up which folder this extension belongs to
        # If not found in the map, send it to 'Others'
        destination_folder = FOLDER_MAP.get(file.suffix.lower(), "Others")

        # Build the full path to the destination folder
        destination_path = Path(folder_path) / destination_folder

        # Create the folder if it doesn't already exist
        destination_path.mkdir(exist_ok=True)

        # Move the file
        shutil.move(str(file), str(destination_path / file.name))
        logging.info(f"Moved '{file.name}' → {destination_folder}/")


# --- Entry point ---
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Organize files in a folder by type.")
    parser.add_argument("folder", help="Path to the folder you want to organize")
    args = parser.parse_args()

    setup_logging()

    files = scan_folder(args.folder)

    if files:
        logging.info("Organizing files...")
        organize_files(files, args.folder)
        logging.info("Done! ✓")