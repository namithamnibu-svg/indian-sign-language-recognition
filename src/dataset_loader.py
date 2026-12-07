from pathlib import Path

# Find the main project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Dataset location
DATASET_DIR = PROJECT_DIR / "dataset"

# Supported image formats
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}

def load_dataset():

    classes = sorted(
        folder for folder in DATASET_DIR.iterdir()
        if folder.is_dir()
    )

    total_images = 0

    print("INDIAN SIGN LANGUAGE DATASET")
    print("----------------------------")

    for folder in classes:

        images = [
            file for file in folder.iterdir()
            if file.suffix.lower() in IMAGE_EXTENSIONS
        ]

        print(f"Class {folder.name}: {len(images)} images")

        total_images += len(images)

    print("----------------------------")
    print("Total classes:", len(classes))
    print("Total images:", total_images)


if __name__ == "__main__":
    load_dataset()
