"""All project settings live here. Edit, save, then restart the notebook."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TRASHNET_DIR = ROOT / "data" / "trashnet"
OUR_PHOTOS_DIR = ROOT / "data" / "our_photos"
MODELS_DIR = ROOT / "models"

# Change the tips freely. The six names must match the folder names.
CATEGORY_INFO = {
    "cardboard": {"recyclable": True,  "tip": "Flatten it. Only if clean and dry."},
    "paper":     {"recyclable": True,  "tip": "Only if clean and dry."},
    "metal":     {"recyclable": True,  "tip": "Empty and rinse cans and tins."},
    "plastic":   {"recyclable": True,  "tip": "Empty and rinse it first."},
    "glass":     {"recyclable": True,  "tip": "Rinse it and handle with care."},
    "trash":     {"recyclable": False, "tip": "Put it in general waste."},
}
CATEGORIES = list(CATEGORY_INFO)

OUR_PHOTO_WEIGHT = 3           # our photos are picked 3x as often in training
OUR_PHOTO_TARGET = 500
CONFIDENCE_THRESHOLD = 0.70    # below this the answer is "Not sure" (tuned later)
RANDOM_SEED = 42               # same seed = same random choices every run
IMAGE_TYPES = {".jpg", ".jpeg", ".png"}


def recyclable_label(category):
    return "Usually recyclable" if CATEGORY_INFO[category]["recyclable"] else "Not recyclable"

# TrashNet files that are exact copies of another file under a different label.
# We checked them by eye and skip the wrongly labelled copy.
WRONG_LABELS = {"metal91.jpg", "glass176.jpg", "plastic332.jpg"}
