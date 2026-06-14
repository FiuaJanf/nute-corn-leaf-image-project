"""Extract enhanced features for a given view/plant and save to cache."""
import sys
sys.path.insert(0, '.')
from corn_nitrogen_ai.features import extract_features_for_metadata, imread_any
from pathlib import Path
import pandas as pd
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--view', default='V10')
parser.add_argument('--plant', default='1')
parser.add_argument('--seed', type=int, default=42)
parser.add_argument('--output-dir', required=True)
parser.add_argument('--metadata-csv', default=None)
args = parser.parse_args()

print(f'Extracting features for view={args.view}, plant={args.plant} seed={args.seed}')

# Load metadata
if args.metadata_csv and Path(args.metadata_csv).exists():
    metadata = pd.read_csv(args.metadata_csv)
else:
    # Use the existing metadata from the R3 enhanced run — same metadata table
    metadata_path = 'outputs/five_fold_75_15_10_leaf_nitrogen_concentration_enhanced_vote/view_r3__plant_1__feature_all/fold_1/metadata.csv'
    if Path(metadata_path).exists():
        # Read and expand back — actually we need full metadata, not fold-filtered
        # Let's load from the _feature_cache directory's parent folder
        pass
    # Fallback: read all metadata from the standard place
    from corn_nitrogen_ai.metadata import build_metadata
    metadata, _ = build_metadata('image', None, 'Leaf nitrogen concentration')

# Filter by view/plant
view = args.view
plant = args.plant
df = metadata.copy()
if view.lower() != 'all':
    df = df[df['view'].astype(str).str.upper() == view.upper()]
if plant.lower(