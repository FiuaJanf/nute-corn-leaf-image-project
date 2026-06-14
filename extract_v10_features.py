"""Extract enhanced features for a given view/plant and save to cache."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, ".")

from corn_nitrogen_ai.features import extract_features_for_metadata
from corn_nitrogen_ai.metadata import build_metadata


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--view", default="V10")
    parser.add_argument("--plant", default="1")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--metadata-csv", default=None)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    print(f"Extracting features for view={args.view}, plant={args.plant} seed={args.seed}")

    if args.metadata_csv and Path(args.metadata_csv).exists():
        metadata = pd.read_csv(args.metadata_csv)
    else:
        metadata, _ = build_metadata("image", None, "Leaf nitrogen concentration")

    view = str(args.view)
    plant = str(args.plant)
    df = metadata.copy()
    if view.lower() != "all":
        df = df[df["view"].astype(str).str.upper() == view.upper()]
    if plant.lower() != "all":
        df = df[df["plant"].astype(str) == plant]
    if df.empty:
        raise ValueError(f"No rows after filtering view={view}, plant={plant}")

    print(f"Metadata rows before filter: {len(metadata)}, after filter: {len(df)}")

    cache_dir = Path(args.output_dir) / "_feature_cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    features_csv = cache_dir / f"features__view_{view.lower()}__plant_{plant}__seed_{args.seed}.csv"
    print(f"Output: {features_csv}")

    if features_csv.exists():
        existing = pd.read_csv(features_csv)
        f_cols = sum(1 for col in existing.columns if col.startswith("f_"))
        print(f"Cache exists: {len(existing)} rows, {f_cols} feature cols - skipping")
    else:
        features = extract_features_for_metadata(df, features_csv, limit=0, force=True)
        f_cols = sum(1 for col in features.columns if col.startswith("f_"))
        print(f"Features extracted: {len(features)} rows, {f_cols} feature cols")
    print("Done.")


if __name__ == "__main__":
    main()
