"""Download the photos and write them in the layout PictoBlox uses."""
import collections
import csv
import io
import os
import urllib.request
from concurrent.futures import ThreadPoolExecutor

from PIL import Image

URL = "https://open-images-dataset.s3.amazonaws.com/{split}/{id}.jpg"
os.makedirs("dataset/images", exist_ok=True)
os.makedirs("dataset/labels", exist_ok=True)

photos = collections.defaultdict(list)
with open("annotations.csv", newline="") as f:
    for row in csv.DictReader(f):
        photos[row["photo"], row["open_images_id"], row["split"]].append(row)


def build(item):
    (name, photo_id, split), boxes = item
    try:
        with urllib.request.urlopen(URL.format(split=split, id=photo_id), timeout=60) as r:
            image = Image.open(io.BytesIO(r.read())).convert("RGB")
    except Exception as error:
        print(f"Skipped {name}: {error}")
        return []
    image.resize((640, 480), Image.LANCZOS).save(f"dataset/images/{name}.jpg", quality=88)
    keys = ["min_x", "min_y", "max_x", "max_y", "label"]
    with open(f"dataset/labels/{name}.csv", "w", newline="") as f:
        f.write(",".join(keys) + "\n")
        for box in boxes:
            f.write(",".join(box[k] for k in keys) + "\n")
    return [box["label"] for box in boxes]


with ThreadPoolExecutor(12) as pool:
    results = list(pool.map(build, photos.items()))

counts = collections.Counter(label for labels in results for label in labels)
with open("dataset/class_list.csv", "w", newline="") as f:
    f.write("className,count\n")
    for name in open("classes.txt").read().split("\n"):
        if name:
            f.write(f"{name},{counts[name]}\n")
print(f"Built {sum(bool(r) for r in results)} of {len(photos)} photos")
