"""The model and image preparation, shared by training and (later) prediction."""
from PIL import Image, ImageOps
from torch import nn
from torchvision import models, transforms

import config

SIZE = 224
# The pretrained model expects colours scaled the same way as when it first learned.
normalize = transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])

eval_transform = transforms.Compose([
    transforms.Resize((SIZE, SIZE)),
    transforms.ToTensor(),
    normalize,
])

# Augmentation: random changes so the model does not memorise exact photos.
train_transform = transforms.Compose([
    transforms.RandomResizedCrop(SIZE, scale=(0.7, 1.0)),
    transforms.RandomHorizontalFlip(),
    transforms.RandomRotation(20, fill=128),
    transforms.ColorJitter(brightness=0.3, contrast=0.3, saturation=0.2),
    transforms.ToTensor(),
    normalize,
])


def load_image(path):
    # exif_transpose turns phone photos the right way up
    with Image.open(path) as image:
        return ImageOps.exif_transpose(image).convert("RGB")


def build_model(pretrained=True):
    weights = models.MobileNet_V2_Weights.DEFAULT if pretrained else None
    model = models.mobilenet_v2(weights=weights)
    # replace the 1000-category output layer with our own
    model.classifier[1] = nn.Linear(model.last_channel, len(config.CATEGORIES))
    return model
