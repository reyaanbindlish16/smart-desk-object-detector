# Smart Desk Object Detector

An object detection project made in [PictoBlox](https://thestempedia.com/product/pictoblox/). It is designed to help kids learn how a computer recognises everyday desk and classroom objects.

**Status:** the first model (SmartDesk1) is training. Accuracy results will be added after it has been tested.

## Objects

768 photos, 1000 labelled boxes, 20 objects.

| Object | Boxes |
|---|---|
| Mouse | 48 |
| Keyboard | 94 |
| Laptop | 67 |
| Book | 53 |
| Pen | 42 |
| Pencil Case | 72 |
| Ruler | 43 |
| Scissors | 43 |
| Water Bottle | 40 |
| Mobile Phone | 61 |
| Headphones | 38 |
| Calculator | 42 |
| School Bag | 54 |
| Glasses | 38 |
| Watch | 42 |
| Mug | 43 |
| Remote | 46 |
| Stapler | 44 |
| Monitor | 50 |
| Tablet | 40 |

## Training settings

| Setting | Value |
|---|---|
| Tool | PictoBlox 9.2.15, Machine Learning Environment, Object Detection |
| Base model | SSD MobileNet V2 FPN, 320 x 320 |
| Batch size | 8 |
| Steps | 3000 |

## Rebuild the dataset

The photos are not stored here. This script downloads them and writes the photo and label files in the layout PictoBlox uses:

```
pip install pillow
python build_dataset.py
```

1. In PictoBlox, create an Object Detection project in the Machine Learning Environment.
2. Copy the contents of `dataset/` into that project's own `dataset` folder.
3. Open the Bbox tab to refresh, then use Train.

PictoBlox needs at least 25 photos of each object.

## Files

- `annotations.csv`: every photo's Open Images ID and its boxes (0 to 1, relative to the photo)
- `classes.txt`: the object names
- `build_dataset.py`: rebuilds the dataset

## Known limits

- Pencil and notebook are not separate objects, because the source dataset has no box labels for them.
- "Water Bottle" was trained on many kinds of bottle.

## Credits

- Photos and boxes: [Open Images Dataset](https://storage.googleapis.com/openimages/web/index.html). Google licenses the annotations under CC BY 4.0. The photos are listed as CC BY 2.0 and belong to their photographers.
