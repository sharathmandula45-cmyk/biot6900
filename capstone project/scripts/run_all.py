"""Run every notebook top to bottom, in order, and save the outputs in place.

Usage (from the project folder, after scripts/download_data.py):
    python scripts/run_all.py            # all four notebooks (~25 min on a laptop)
    python scripts/run_all.py 02 03      # only the microglia notebooks (needs data/microglia.h5ad only)

Order matters: 03 and 04 read results/nb2_* written by 02.
"""
import sys
import time
from pathlib import Path

import nbclient
import nbformat

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = {
    '01': '01_cell_type_atlas.ipynb',        # Notebook 1: multi-cell-type atlas
    '02': '02_ad_vs_control.ipynb',          # Notebook 2: AD vs control in microglia
    '03': '03_microglia_trajectory.ipynb',   # Notebook 3: microglia trajectory
    '04': '04_replication_dlpfc.ipynb',      # Notebook 4: second-region replication
}

wanted = sys.argv[1:] or list(NOTEBOOKS)
for key in sorted(wanted):
    path = ROOT / 'notebooks' / NOTEBOOKS[key]
    t0 = time.time()
    print(f'running {path.name} ...', flush=True)
    nb = nbformat.read(path, as_version=4)
    nbclient.NotebookClient(nb, timeout=3600, kernel_name='python3',
                            resources={'metadata': {'path': str(path.parent)}}).execute()
    nbformat.write(nb, path)
    print(f'  done in {(time.time() - t0) / 60:.1f} min', flush=True)
print('all notebooks ran; results/ and figures/ are up to date')
