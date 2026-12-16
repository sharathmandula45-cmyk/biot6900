"""Download the SEA-AD single-nucleus files this project uses (public, CELLxGENE).

Usage (from the project folder):
    python scripts/download_data.py            # everything (~9.7 GB)
    python scripts/download_data.py microglia  # only what Notebooks 2 and 3 need (0.5 GB)
    python scripts/download_data.py atlas      # cell-type files for Notebook 1
    python scripts/download_data.py dlpfc      # second-region microglia for Notebook 4

Files go to data/ and are skipped if already complete (size check), so the script can be rerun.
Source collection: https://cellxgene.cziscience.com/collections/1ca90a2d-2943-483d-b678-b809bf464c30
"""
import sys
import urllib.request
from pathlib import Path

BASE = 'https://datasets.cellxgene.cziscience.com/'
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'

# name -> (dataset file id, expected bytes or None)
MICROGLIA = {'microglia.h5ad': 'ab53c08f-03a3-4e0e-973a-44beabd78f60'}
DLPFC = {'microglia_dlpfc.h5ad': 'a3092416-4409-4805-aacb-be6fab3d9fb4'}
# One SEA-AD MTG file per subclass, covering every major class. The three largest excitatory
# files (L2/3 IT, L4 IT, L5 IT: 19 GB together) are left out so this runs on a laptop.
ATLAS = {
    'atlas/Astrocyte.h5ad': '53f96bc7-3f23-444c-aa4f-4c69d62906bd',
    'atlas/Oligodendrocyte.h5ad': '021a2e09-19c6-42eb-9e52-3ed2cf3d6032',
    'atlas/OPC.h5ad': '01a8996c-8817-43c5-ac45-d66342ddb97e',
    'atlas/Endothelial.h5ad': '69d18d59-a55c-43cf-9abf-5ed7bb31b39b',
    'atlas/VLMC.h5ad': '60fdbb86-8c6e-48ec-9dd3-2bf2c9e883ea',
    'atlas/L6_IT.h5ad': 'db8fd714-0013-4b28-acfb-415219ddd1cb',
    'atlas/L6_CT.h5ad': '10dd9ad4-c0fe-4918-8d35-04058f3a87ee',
    'atlas/L5_6_NP.h5ad': '2bc996ec-ff6c-4da0-8cbd-70df3cc8bcbc',
    'atlas/L5_ET.h5ad': '823d1b25-bebd-4481-aab5-a302850aebf1',
    'atlas/Sst.h5ad': 'c3e6574c-c9ed-4495-9ccd-44146565c8f0',
    'atlas/Lamp5.h5ad': 'ffa13314-dc7c-4651-97c6-fc099e90ae64',
}
GROUPS = {'microglia': MICROGLIA, 'atlas': ATLAS, 'dlpfc': DLPFC}


def fetch(name, file_id):
    dest = DATA / name
    dest.parent.mkdir(parents=True, exist_ok=True)
    url = BASE + file_id + '.h5ad'
    with urllib.request.urlopen(urllib.request.Request(url, method='HEAD')) as r:
        size = int(r.headers['Content-Length'])
    if dest.exists() and dest.stat().st_size == size:
        print(f'ok    {name} ({size / 1e9:.2f} GB, already complete)')
        return
    tmp = dest.with_suffix('.part')
    print(f'get   {name} ({size / 1e9:.2f} GB)', flush=True)
    for attempt in range(5):                      # resume after a dropped connection
        done = tmp.stat().st_size if tmp.exists() else 0
        if done >= size:
            break
        req = urllib.request.Request(url, headers={'Range': f'bytes={done}-'})
        try:
            with urllib.request.urlopen(req, timeout=60) as r, open(tmp, 'ab') as f:
                while chunk := r.read(1 << 22):
                    f.write(chunk)
                    done += len(chunk)
                    print(f'\r      {done / size:6.1%}', end='', flush=True)
        except OSError as e:
            print(f'\n      connection dropped ({e}); resuming', flush=True)
    print()
    assert tmp.stat().st_size == size, f'{name}: incomplete download, rerun the script'
    tmp.replace(dest)


if __name__ == '__main__':
    wanted = sys.argv[1:] or list(GROUPS)
    for g in wanted:
        for name, fid in GROUPS[g].items():
            fetch(name, fid)
    print('done')
