"""Photo in, answer out.

Command line:  python predict.py path/to/photo.jpg
In Python:     from predict import predict; predict("photo.jpg")
"""
import sys
from functools import lru_cache

import torch
from PIL import Image, ImageOps

import config
from model import build_model, eval_transform, load_image

MODEL_PATH = config.MODELS_DIR / "green_guide.pt"


@lru_cache(maxsize=1)
def _load_model():
    """Loaded once, then reused, so later photos are fast."""
    checkpoint = torch.load(MODEL_PATH, map_location="cpu", weights_only=True)
    model = build_model(pretrained=False)
    model.load_state_dict(checkpoint["state_dict"])
    return model.eval(), checkpoint["categories"]


def predict(photo):
    """photo: a file path or a PIL image."""
    if isinstance(photo, Image.Image):
        image = ImageOps.exif_transpose(photo).convert("RGB")
    else:
        image = load_image(photo)

    model, categories = _load_model()
    with torch.no_grad():
        scores = torch.softmax(model(eval_transform(image).unsqueeze(0)), dim=1)[0]

    top = scores.argsort(descending=True)[:3].tolist()
    best = categories[top[0]]
    confidence = float(scores[top[0]])
    sure = confidence >= config.CONFIDENCE_THRESHOLD
    return {
        "category": best,
        "confidence": confidence,
        "sure": sure,
        "recyclable": config.recyclable_label(best),
        "bin": config.CATEGORY_INFO[best]["bin"],
        "tip": config.CATEGORY_INFO[best]["tip"],
        "top3": {categories[i]: float(scores[i]) for i in top},
        "message": None if sure else "Not sure, try another photo.",
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python predict.py path/to/photo.jpg")
    result = predict(sys.argv[1])
    if result["sure"]:
        print(f"{result['category'].upper()} ({result['confidence']:.0%} sure)")
        print("Bin:", result["bin"])
        print(result["recyclable"])
        print("Tip:", result["tip"])
    else:
        print(result["message"])
        print(f"Best guess: {result['category']} ({result['confidence']:.0%})")
    print("Top 3:", {k: f"{v:.0%}" for k, v in result["top3"].items()})
