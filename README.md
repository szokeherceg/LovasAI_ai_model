# 🐎 LovasAI

Ez a szakdolgozatomhoz készült modell. Képeken megtalálja a ló testpontjait (YOLO pose).

![Tanítási görbék](horse_pose_015-4/results.png)

## Mi van itt?

- `yolo_tanito_015.py`: ezzel tanítottam a modellt
- `result_image.py`: ezzel próbálhatod ki a kész modellt egy képen
- `image.JPG`: egy példakép a kipróbáláshoz
- `horse_pose_015-4/`: a tanítás eredménye
  - `weights/best.pt`: a kész, legjobb modell
  - `results.csv`, képek: az eredmények és a grafikonok

## Hogyan próbáld ki?

Telepítsd a csomagokat:

```bash
pip install ultralytics albumentations opencv-python
```

Futtasd a kész modellt a példaképen:

```bash
python result_image.py
```

A program rárajzolja a pontokat a képre, megmutatja, és elmenti `result.png` néven.
Másik képhez írd át a `result_image.py`-ban az `image.JPG` nevet.

Ha újra akarod tanítani, írd át a `yolo_tanito_015.py` elején a `DATASET_YAML` sort a saját adataidra, aztán indítsd el:

```bash
python yolo_tanito_015.py
```

Videókártya (NVIDIA) kell hozzá.

## Augmentáció

Az augmentáció azt jelenti, hogy tanítás közben a képeket kicsit megváltoztatjuk (világosabb, sötétebb, zajosabb stb.), hogy a modell ne csak a tökéletes képeket ismerje fel.

- **YOLO saját augmentációja:** a `model.train(...)` beállításai között van (pl. `hsv_s`, `scale`, `fliplr`). [Itt a leírása.](https://docs.ultralytics.com/guides/yolo-data-augmentation#saturation-adjustment-hsv_s)
- **Albumentations:** a szkript elején az `ALBUMENTATIONS` listában van (árnyék, zaj, élesítés stb.). [Itt ki tudod próbálni egy saját képen.](https://albumentations.ai/explore/)

## Új képek feliratozása

Új képeket a [CVAT](https://www.cvat.ai) oldalán érdemes feliratozni. Exportáláskor válaszd a YOLO pose formátumot.
