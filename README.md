<<<<<<< HEAD
# Green Guide: waste classifier

Photo of one item in; category, confidence, recyclability and a tip out.

## Setup (once)
1. Install Python 3.12, VS Code, and the VS Code extensions **Python** and **Jupyter**.
2. Unzip this folder, then in VS Code choose File > Open Folder > `green-guide`.
3. Open a terminal (Terminal > New Terminal) and run:

   Windows:

       py -3.12 -m venv .venv
       .venv\Scripts\python -m pip install -r requirements.txt

   Mac:

       python3.12 -m venv .venv
       .venv/bin/python -m pip install -r requirements.txt

4. Open `notebooks/1_explore_data.ipynb`, click **Select Kernel** (top right),
   pick the `.venv` Python, then click **Run All**.

## What is here
| Path | Purpose |
|---|---|
| `config.py` | Categories, tips and settings |
| `data/trashnet/` | TrashNet photos (MIT licence, by Gary Thung and Mindy Yang) |
| `data/our_photos/` | Team photos, one folder per category (empty for now) |
| `notebooks/` | Step by step work |
| `models/` | The trained model will be saved here |

## Team photos
- One item per photo, filling most of the frame. Vary background, light and angle.
- Name them `object_shot`, for example `bottle01_a.jpg`, `bottle01_b.jpg`.
  Give every object its own number, so its photos stay together when we split the data.
- Use JPG or PNG. On iPhone, set Camera > Formats > Most Compatible.
- Food wrappers and greasy boxes go in `trash`.

## Words to know
- **Class / category:** one of the six answers.
- **Dataset:** the labelled photos the model learns from.
- **Imbalance:** some categories have far fewer photos than others.
- **Transfer learning:** reusing a pretrained model and replacing its last layer.
=======
# Green_Guide
>>>>>>> 8f1953abd1a9a99e947e9445dcbe6108aeba48b4
