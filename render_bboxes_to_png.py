from __future__ import annotations

import argparse
import csv
import re
from collections import defaultdict
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

import numpy as np
import pydicom
from PIL import Image, ImageDraw, ImageFont, ImageOps

try:
    from pydicom.pixels import apply_voi_lut
except Exception:  # pragma: no cover
    apply_voi_lut = None


ROOT = Path(__file__).resolve().parent
CSV_PATH = ROOT / "train.csv" / "train.csv"
OUTPUT_DIR = ROOT / "png_bbox"
NAME_MAP_PATH = ROOT / "dicom_name_map.csv"

COLORS = {
    "Aortic enlargement": "#e63946",
    "Cardiomegaly": "#d62828",
    "Consolidation": "#f77f00",
    "ILD": "#277da1",
    "Infiltration": "#f4a261",
    "Lung Opacity": "#ffb703",
    "Nodule/Mass": "#fb8500",
    "Pleural thickening": "#2a9d8f",
    "Pulmonary fibrosis": "#577590",
    "No finding": "#ffd166",
}


def natural_sort_key(value: str) -> Tuple[int, str]:
    match = re.fullmatch(r"dicom_(\d+)", value)
    if match:
        return int(match.group(1)), value
    return 10**9, value


def discover_image_ids() -> List[str]:
    return sorted(
        (
            path.name.removesuffix(".dicom")
            for path in ROOT.glob("*.dicom")
            if path.is_dir() and (path / path.name).exists()
        ),
        key=natural_sort_key,
    )


def discover_latest_image_ids(count: int) -> List[str]:
    candidates = [
        path for path in ROOT.glob("*.dicom") if path.is_dir() and (path / path.name).exists()
    ]
    latest = sorted(candidates, key=lambda path: path.stat().st_mtime, reverse=True)[:count]
    return sorted((path.name.removesuffix(".dicom") for path in latest), key=natural_sort_key)


def load_name_map() -> Tuple[Dict[str, str], Dict[str, str]]:
    alias_to_image_id: Dict[str, str] = {}
    image_id_to_alias: Dict[str, str] = {}

    if not NAME_MAP_PATH.exists():
        return alias_to_image_id, image_id_to_alias

    with NAME_MAP_PATH.open(newline="", encoding="utf-8") as csv_file:
        for row in csv.DictReader(csv_file):
            alias = row["alias"]
            image_id = row["image_id"]
            alias_to_image_id[alias] = image_id
            image_id_to_alias[image_id] = alias

    return alias_to_image_id, image_id_to_alias


def load_annotations(
    image_ids: Iterable[str], alias_to_image_id: Dict[str, str], image_id_to_alias: Dict[str, str]
) -> Dict[str, List[dict]]:
    selected = set(image_ids)
    selected_original_ids = {alias_to_image_id.get(image_id, image_id) for image_id in selected}
    annotations: Dict[str, List[dict]] = defaultdict(list)

    with CSV_PATH.open(newline="", encoding="utf-8") as csv_file:
        for row in csv.DictReader(csv_file):
            original_image_id = row["image_id"]
            if original_image_id not in selected_original_ids:
                continue
            alias = image_id_to_alias.get(original_image_id, original_image_id)
            annotations[alias].append(row)

    return annotations


def to_float(value: str) -> float | None:
    if value is None or value == "":
        return None
    return float(value)


def window_image(ds: pydicom.Dataset) -> np.ndarray:
    pixels = ds.pixel_array.astype(np.float32)

    if apply_voi_lut is not None:
        try:
            pixels = apply_voi_lut(pixels, ds).astype(np.float32)
        except Exception:
            pass

    center = ds.get("WindowCenter")
    width = ds.get("WindowWidth")
    if isinstance(center, pydicom.multival.MultiValue):
        center = float(center[0])
    if isinstance(width, pydicom.multival.MultiValue):
        width = float(width[0])

    if center is not None and width not in (None, 0):
        center = float(center)
        width = float(width)
        low = center - width / 2.0
        high = center + width / 2.0
    else:
        low, high = np.percentile(pixels, (1, 99))

    if high <= low:
        low = float(np.min(pixels))
        high = float(np.max(pixels))

    pixels = np.clip(pixels, low, high)
    pixels = (pixels - low) / max(high - low, 1e-6)

    if ds.get("PhotometricInterpretation") == "MONOCHROME1":
        pixels = 1.0 - pixels

    return (pixels * 255.0).astype(np.uint8)


def get_font(size: int) -> ImageFont.ImageFont | ImageFont.FreeTypeFont:
    try:
        return ImageFont.truetype("arial.ttf", size=size)
    except OSError:
        return ImageFont.load_default()


def draw_annotations(image_id: str, rows: List[dict]) -> Image.Image:
    dicom_path = ROOT / f"{image_id}.dicom" / f"{image_id}.dicom"
    ds = pydicom.dcmread(dicom_path)
    gray = window_image(ds)
    image = Image.fromarray(gray, mode="L").convert("RGB")
    draw = ImageDraw.Draw(image)

    line_width = max(3, round(min(image.size) / 500))
    font = get_font(max(18, round(min(image.size) / 55)))
    small_font = get_font(max(14, round(min(image.size) / 70)))
    margin = max(10, line_width * 3)

    labels = sorted({row["class_name"] for row in rows})
    if labels == ["No finding"]:
        text = "No finding"
        box = draw.textbbox((margin, margin), text, font=font)
        draw.rectangle(box, fill=COLORS["No finding"])
        draw.text((margin, margin), text, fill="black", font=font)
        return image

    for index, row in enumerate(rows):
        x_min = to_float(row["x_min"])
        y_min = to_float(row["y_min"])
        x_max = to_float(row["x_max"])
        y_max = to_float(row["y_max"])
        if None in (x_min, y_min, x_max, y_max):
            continue

        color = COLORS.get(row["class_name"], "#00b4d8")
        shape = [(x_min, y_min), (x_max, y_max)]
        draw.rectangle(shape, outline=color, width=line_width)

        text = f"{row['class_name']} | {row['rad_id']}"
        text_box = draw.textbbox((0, 0), text, font=small_font)
        text_width = text_box[2] - text_box[0]
        text_height = text_box[3] - text_box[1]
        text_x = max(margin, int(x_min))
        text_y = max(margin, int(y_min) - text_height - margin // 2)
        bg_box = [
            (text_x - 4, text_y - 2),
            (text_x + text_width + 4, text_y + text_height + 2),
        ]
        draw.rectangle(bg_box, fill=color)
        draw.text((text_x, text_y), text, fill="black", font=small_font)

    summary = ", ".join(labels)
    caption = f"{image_id} | {summary}"
    caption_box = draw.textbbox((margin, margin), caption, font=small_font)
    draw.rectangle(caption_box, fill="#111111")
    draw.text((margin, margin), caption, fill="white", font=small_font)

    return image


def build_contact_sheet(rendered_paths: List[Path], output_dir: Path) -> None:
    thumbs: List[Image.Image] = []
    font = get_font(22)

    tile_width = 560
    tile_height = 560
    padding = 24
    columns = 3 if len(rendered_paths) > 6 else 2
    rows = (len(rendered_paths) + columns - 1) // columns

    sheet = Image.new(
        "RGB",
        (
            columns * tile_width + (columns + 1) * padding,
            rows * (tile_height + 46) + (rows + 1) * padding,
        ),
        color="#f4f1ea",
    )

    draw = ImageDraw.Draw(sheet)

    for index, path in enumerate(rendered_paths):
        image = Image.open(path).convert("RGB")
        thumb = ImageOps.contain(image, (tile_width, tile_height))
        col = index % columns
        row = index // columns
        x = padding + col * (tile_width + padding)
        y = padding + row * (tile_height + 46 + padding)
        sheet.paste(thumb, (x, y))
        label = path.stem
        draw.text((x, y + tile_height + 8), label, fill="#111111", font=font)

    sheet.save(output_dir / f"tong_hop_{len(rendered_paths)}_anh.png")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Render DICOM images to PNG and draw bounding boxes from train.csv."
    )
    parser.add_argument(
        "--ids",
        nargs="+",
        help="Specific image_id values to render. If omitted, all discovered DICOM folders are used.",
    )
    parser.add_argument(
        "--latest",
        type=int,
        help="Render only the N most recently modified DICOM folders.",
    )
    parser.add_argument(
        "--output-dir",
        default=str(OUTPUT_DIR),
        help="Directory to write PNG files into.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    alias_to_image_id, image_id_to_alias = load_name_map()
    if args.ids:
        image_ids = sorted(dict.fromkeys(args.ids), key=natural_sort_key)
    elif args.latest:
        image_ids = discover_latest_image_ids(args.latest)
    else:
        image_ids = discover_image_ids()

    output_dir = Path(args.output_dir)
    output_dir.mkdir(exist_ok=True)
    annotations = load_annotations(image_ids, alias_to_image_id, image_id_to_alias)
    rendered_paths: List[Path] = []

    for image_id in image_ids:
        rows = annotations.get(image_id, [])
        if not rows:
            continue
        rendered = draw_annotations(image_id, rows)
        out_path = output_dir / f"{image_id}.png"
        rendered.save(out_path)
        rendered_paths.append(out_path)
        print(f"Saved {out_path}")

    if rendered_paths:
        build_contact_sheet(rendered_paths, output_dir)
        print(f"Saved {output_dir / f'tong_hop_{len(rendered_paths)}_anh.png'}")


if __name__ == "__main__":
    main()
