#!/usr/bin/env bash
# Re-download every STEP file of brep_boolean_bench from its pinned upstream revision.
#   bash fetch.sh [target_dir]   (default: the directory of this script)
# Needs curl, git, python3, and pyarrow (falls back to `uv run --with pyarrow` when available).
# The occt_data/*_from_brep.step conversions and mcneel_rebuilt/ need cadquery-ocp
# (pip install cadquery-ocp==8.0.1.1.0) and are skipped when `python3 -c "import OCP"` fails.
set -euo pipefail

SCRIPT_DIR=$(cd "$(dirname "$0")" && pwd)
OUT=${1:-$SCRIPT_DIR}
mkdir -p "$OUT"
OUT=$(cd "$OUT" && pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
get() { mkdir -p "$(dirname "$2")"; curl -fsSL --retry 3 -o "$2" "$1"; }

# 1. NIST Engineering Design Model Repository (public domain, NIST terms in LICENSE.md): all 2,411 STEP files
NIST_SHA=dc4ed1c352bfa7fa0976c6abc6074a7a40aa1d5a
git init -q "$TMP/nist_git"
git -C "$TMP/nist_git" remote add origin https://github.com/usnistgov/engineering-design-models.git
git -C "$TMP/nist_git" fetch -q --depth 1 --filter=blob:none origin "$NIST_SHA"
python3 -I - "$TMP/nist_git" "$OUT/nist_edm" "$NIST_SHA" <<'EOF'
import os, re, shutil, subprocess, sys

repo, out_dir, sha = sys.argv[1:4]
legacy_flat = {
    'RestButton1.stp': 'models/ICEM-CDC/Fixture_Models/RestButton1/RestButton1.hh.sat.stp',
    'KnurledKnob10.stp': 'models/ICEM-CDC/Fixture_Models/KnurledKnob10/KnurledKnob10.hh.sat.stp',
    'sh-r44356-000-u.stp': 'models/Sandia/Randy_Wilson/discriminator/sh-r44356-000-u/sh-r44356-000-u.hh.sat.stp',
    'sh-r44363-000-u-compressed.stp': 'models/Sandia/Randy_Wilson/discriminator/sh-r44363-000-u-compressed/sh-r44363-000-u-compressed.hh.sat.stp',
    'DoubleCam1.stp': 'models/ICEM-CDC/Fixture_Models/DoubleCam1/DoubleCam1.hh.sat.stp',
    'NC_DRIVE.stp': 'models/SDRC_I-DEAS/NC_DRIVE/NC_DRIVE.stp',
    'needle-nose-inch.stp': 'models/CMU/Tools/needle-nose-inch.hh.sat.stp',
    'bolt.stp': 'models/PTC/V18/asmdes18/parts/bolt.prt.hh.sat.stp',
    'chamber.stp': 'models/VDS/chamber/chamber.stp',
    'bellow.stp': 'models/NIST/Manfred_Osti/spectrometer/bellow/bellow.prt.hh.sat.stp',
    'flange.stp': 'models/Parasolid/NIST/Pete_Brown/flange/flange.step.hh.sat.stp',
    'fork.stp': 'models/VDS/fork/fork.stp',
    'screw_driver1.stp': 'models/CMU/Tools/screw_driver1.hh.sat.stp',
    'moon_buggy.stp': 'models/STEP/STI/moon_buggy/moon_buggy.hh.sat.stp',
    '260012.stp': 'models/Parasolid/NIST/Pete_Brown/260012/260012.step.hh.sat.stp',
    'main_block.stp': 'models/NIST/Manfred_Osti/spectrometer/main_block/main_block.hh.sat.stp',
    'mt_jaw_half_finish-mach-bup.stp': 'models/VDS/mt_jaw_half_finish-mach-bup/mt_jaw_half_finish-mach-bup.stp',
    'stock.stp': 'models/Parasolid/NIST/Pete_Brown/Torpedo_Motor/stock/stock.hh.sat.stp',
    'interactingPockets.stp': 'models/STEP/STI/interactingPockets/interactingPockets.hh.sat.stp',
    'clevis21.stp': 'models/STEP/STI/clevis21/clevis21.hh.sat.stp',
    'swivel1-Part.step': 'models/UMD/swivel1-Part/swivel1-Part.step',
    'anc101_a.stp': 'models/Parasolid/NIST/Bill_Regli/anc101_a/anc101_a.hh.sat.stp',
    'gear_40.stp': 'models/PTC/Legos/stepmodels/gear_40.stp',
}
tree = subprocess.check_output(['git', '-C', repo, 'ls-tree', '-r', '--name-only', sha], text=True).splitlines()
steps = [p for p in tree if re.search(r'\.(stp|step)$', p, re.I)]
patterns = '\n'.join(['/LICENSE.md'] + ['/' + p for p in steps]) + '\n'
subprocess.run(['git', '-C', repo, 'sparse-checkout', 'init', '--no-cone'], check=True)
subprocess.run(['git', '-C', repo, 'sparse-checkout', 'set', '--no-cone', '--stdin'], input=patterns, text=True, check=True)
subprocess.run(['git', '-C', repo, 'checkout', '-q', '-f', sha], check=True)

os.makedirs(out_dir, exist_ok=True)
shutil.copyfile(os.path.join(repo, 'LICENSE.md'), os.path.join(out_dir, 'LICENSE.md'))
rev_legacy = {v: k for k, v in legacy_flat.items()}
for p in steps:
    dst = os.path.join(out_dir, rev_legacy[p]) if p in rev_legacy else os.path.join(out_dir, p)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(os.path.join(repo, p), dst)
EOF

# 2. Hugging Face Silly98/BrepMFR (local testing only, gitignored — not committed/redistributed)
HF_MFR=https://huggingface.co/datasets/Silly98/BrepMFR/resolve/a32f70fd92513bf4b6514d54ed68a851c2c25b3c
for f in sample_round.stp sample_round_1.stp sample_round_2.stp 16P-03303.step 0m-3623639.stp 107050503-m8u-8700-a267.stp; do
    get "$HF_MFR/$f" "$OUT/hf_brepmfr/$f"
done
get "$HF_MFR/stp.zip" "$TMP/stp.zip"
mkdir -p "$TMP/stp" && python3 -I -m zipfile -e "$TMP/stp.zip" "$TMP/stp"
while IFS= read -r -d '' f; do
    b=$(basename "$f")
    ext=${b##*.}
    stem=${b%.*}
    cp "$f" "$OUT/hf_brepmfr/zip_${stem##*_}.$ext"
done < <(find "$TMP/stp" -type f \( -iname '*.stp' -o -iname '*.step' \) -print0)

# 3. Hugging Face jhlee11/BRepGround (CC BY 4.0, attribution in MANIFEST.md): 2,694 solids (one per unique parent model)
BG_BASE=https://huggingface.co/datasets/jhlee11/BRepGround/resolve/3b963b0bac7fbdd54785a09f7f32405652c8e76a/assets
get "$BG_BASE/test-00000-of-00002.zip" "$TMP/bg_0.zip"
get "$BG_BASE/test-00001-of-00002.zip" "$TMP/bg_1.zip"
mkdir -p "$OUT/hf_brepground"
python3 -I - "$TMP/bg_0.zip" "$TMP/bg_1.zip" "$OUT/hf_brepground" <<'EOF'
import collections, os, sys, zipfile

z0, z1, out_dir = sys.argv[1:4]
keep = {
    '00015160': '00015160_chamfer_12.step', '00019536': '00019536_chamfer_10.step',
    '00042148': '00042148_fillet_11.step',  '00071814': '00071814_fillet_15.step',
    '00089757': '00089757_fillet_16.step',  '00161395': '00161395_chamfer_16.step',
    '00170968': '00170968_fillet_10.step',  '00171214': '00171214_fillet_11.step',
    '00275424': '00275424_fillet_17.step',  '00290572': '00290572_chamfer_12.step',
}
zfs = [zipfile.ZipFile(z0), zipfile.ZipFile(z1)]
by_parent = collections.defaultdict(list)
for zf in zfs:
    for info in zf.infolist():
        if not info.is_dir() and info.filename.lower().endswith(('.step', '.stp')):
            base = os.path.basename(info.filename)
            by_parent[base.split('_')[0]].append((zf, info.filename, base))

for parent, cands in sorted(by_parent.items()):
    if parent in keep:
        zf, mpath, base = next(c for c in cands if c[2] == keep[parent])
        open(os.path.join(out_dir, base), 'wb').write(zf.read(mpath))
    elif len(cands) == 1:
        zf, mpath, base = cands[0]
        open(os.path.join(out_dir, base), 'wb').write(zf.read(mpath))
    else:
        best = max(
            ((int((b'B_SPLINE_SURFACE' in d) or (b'TOROIDAL_SURFACE' in d)),
              d.count(b'ADVANCED_FACE') + d.count(b'FACE_SURFACE'),
              base, d)
             for zf, mpath, base in cands for d in (zf.read(mpath),)),
            key=lambda x: x[:3],
        )
        open(os.path.join(out_dir, best[2]), 'wb').write(best[3])
EOF

# 4. Hugging Face ADSKAILab/Zero-To-CAD-1m (apache-2.0): 1,000 test rows evenly spaced across face counts
if python3 -c "import pyarrow.parquet" 2>/dev/null; then
    PA_CMD=(python3 -I)
elif command -v uv >/dev/null 2>&1; then
    PA_CMD=(uv run --with pyarrow python3)
else
    echo "error: pyarrow is required for Zero-To-CAD-1m parquet shards (pip install pyarrow or install uv)" >&2
    exit 1
fi
mkdir -p "$OUT/hf_zero_to_cad"
"${PA_CMD[@]}" - "$OUT/hf_zero_to_cad" <<'EOF'
import concurrent.futures, io, os, sys, time, urllib.request
import pyarrow as pa, pyarrow.parquet as pq

out_dir = sys.argv[1]
sha = '09dbd1805a5e73a2757f380b93042b8089cd4f3f'

class HttpRangeReader(io.RawIOBase):
    def __init__(self, url):
        for a in range(4):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, method='HEAD'), timeout=30) as r:
                    self.url, self.size = r.geturl(), int(r.headers['Content-Length'])
                break
            except Exception:
                if a == 3: raise
                time.sleep(1 + a)
        self.pos = 0
    def readable(self): return True
    def seekable(self): return True
    def tell(self): return self.pos
    def seek(self, off, whence=io.SEEK_SET):
        self.pos = off if whence == io.SEEK_SET else (self.pos + off if whence == io.SEEK_CUR else self.size + off)
        return self.pos
    def read(self, n=-1):
        if self.pos >= self.size: return b''
        end = self.size - 1 if (n is None or n < 0) else min(self.size - 1, self.pos + n - 1)
        for a in range(4):
            try:
                req = urllib.request.Request(self.url, headers={'Range': f'bytes={self.pos}-{end}'})
                with urllib.request.urlopen(req, timeout=60) as r:
                    data = r.read()
                break
            except Exception:
                if a == 3: raise
                time.sleep(1 + a)
        self.pos += len(data)
        return data
    def readinto(self, b):
        d = self.read(len(b)); b[:len(d)] = d; return len(d)

def load_shard(i):
    shard = f'75_328e3a76afcb4141ae537552f6ce339a_{i:06d}_000000-0.parquet'
    url = f'https://huggingface.co/datasets/ADSKAILab/Zero-To-CAD-1m/resolve/{sha}/data/test/{shard}'
    tbl = pq.read_table(pa.PythonFile(HttpRangeReader(url), mode='r'),
                        columns=['uuid', 'step_file', 'cadquery_file'], pre_buffer=True)
    out = []
    for r in range(tbl.num_rows):
        u, s, c = tbl['uuid'][r].as_py(), tbl['step_file'][r].as_py(), tbl['cadquery_file'][r].as_py()
        if isinstance(s, str): s = s.encode('utf-8')
        if isinstance(c, str): c = c.encode('utf-8')
        if u and s:
            fc = s.count(b'ADVANCED_FACE') + s.count(b'FACE_SURFACE')
            if fc > 0:
                out.append((u, fc, s, c or b''))
    return out

all_rows = []
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
    for chunk in ex.map(load_shard, range(24)):
        all_rows.extend(chunk)

keep = {
    '4b3aaa7b-f278-fc6a-8f9f-28fd4893be76', '56155734-8313-cde8-e96a-dbb3bbe3ba2f',
    '45278456-3334-0c11-81a7-458fce65d6d7', '13e02b4d-d613-422b-6a17-390f6402693a',
    '916572bc-ac4f-03d6-fc3d-1670590c4ce4', '5c6512ae-9182-fc5e-05b1-b23c3735d060',
    '89ded05a-e2be-350b-db33-e42eb475ce39', '8bccb9ee-085e-5ce4-75ab-15c7ee2cab24',
    '3bbf8b2b-5a16-b6b4-0c60-4df743e5e0bc', '3692c35e-1985-41b6-b45d-edc922a59854',
}
kept = [r for r in all_rows if r[0] in keep]
rem = sorted((r for r in all_rows if r[0] not in keep), key=lambda r: (r[1], r[0]))
N = len(rem)
chosen = kept + [rem[int(round(i * (N - 1) / 989))] for i in range(990)]
for u, _, s, c in chosen:
    open(os.path.join(out_dir, f'{u}.step'), 'wb').write(s)
    open(os.path.join(out_dir, f'{u}.cadquery.py'), 'wb').write(c)
EOF

# 5. Open CASCADE sample data (LGPL-2.1 with the OCCT exception), repository data/step and data/occ
OCCT=https://raw.githubusercontent.com/Open-Cascade-SAS/OCCT/4dbfdcc448c0b3e565488afcd626c84483172db9
get "$OCCT/data/step/screw.step" "$OUT/occt_data/screw.step"
get "$OCCT/data/step/linkrods.step" "$OUT/occt_data/linkrods.step"
if python3 -c "import OCP" 2>/dev/null; then
    for n in Pump_Nut Pump_TopCover CrankArm Bottom bottle MODERN_MVCooker_1 MODERN_Table_1; do
        get "$OCCT/data/occ/$n.brep" "$TMP/$n.brep"
        python3 "$SCRIPT_DIR/tools/brep2step.py" "$TMP/$n.brep" "$OUT/occt_data/${n}_from_brep.step"
    done
    python3 "$SCRIPT_DIR/tools/gen_forum.py" "$OUT/mcneel_rebuilt"
fi

# 6. GitHub: build123d (Apache-2.0) and FreeCAD (LGPL-2.1+) test data
get https://raw.githubusercontent.com/gumyr/build123d/42ea4f7dcfc3d4aa6ee81b88e558197576ff6273/docs/topology_selection/examples/nema-17-bracket.step "$OUT/github_misc/nema-17-bracket.step"
get https://raw.githubusercontent.com/FreeCAD/FreeCAD/8280c2e41ab06f138fc35da83ab1b1fb9723714e/data/tests/Step/as1-ac-214.stp "$OUT/github_misc/as1-ac-214.stp"

# 7. kaige/occt-booltest corpus index (corpus data CC-BY-4.0 per its README)
get https://raw.githubusercontent.com/kaige/occt-booltest/bb9b85a52dcf0e6ff421390371b27b741bb9b5fe/corpus-index/bottle.step "$OUT/occt_booltest/bottle.step"
echo "fetched into $OUT"
