# MANIFEST.md of brep_boolean_bench: per file source, license, size, faces, surface kinds (from the OCCT load).
#   gen_manifest.py <bench_root> [occt_load.txt] > MANIFEST.md
import collections, json, os, re, sys

root = sys.argv[1]
occt_load = sys.argv[2] if len(sys.argv) > 2 else None
occt = {}
if occt_load and os.path.exists(occt_load):
    for line in open(occt_load):
        w = line.split()
        if w and w[0] == 'LOAD':
            occt[w[1]] = {'solids': int(w[6]) if w[2] == 'ok' else 0, 'list': []}
        elif w and w[0] == 'SOLID':
            occt[w[1]]['list'].append((int(w[3]), w[7][6:]))

meta_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'corpus_sources.json')
if not os.path.exists(meta_path):
    meta_path = os.path.join(root, 'tools', 'corpus_sources.json')
corpus_meta = json.load(open(meta_path)) if os.path.exists(meta_path) else {}
bg_shard1 = set(corpus_meta.get('brepground_shard1', []))
ztc_meta = corpus_meta.get('zero_to_cad', {})

NIST = 'https://raw.githubusercontent.com/usnistgov/engineering-design-models/dc4ed1c352bfa7fa0976c6abc6074a7a40aa1d5a/'
nist_paths = {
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


def source(rel):
    d, f = rel.split('/', 1)
    if d == 'nist_edm':
        return NIST + nist_paths.get(f, f), 'Public domain in the US (NIST terms, LICENSE.md of the repository; keep its notice)'
    if d == 'hf_brepground':
        shard = 'test-00001-of-00002.zip' if f in bg_shard1 else 'test-00000-of-00002.zip'
        return (f'https://huggingface.co/datasets/jhlee11/BRepGround/resolve/3b963b0bac7fbdd54785a09f7f32405652c8e76a/'
                f'assets/{shard} (member steps/{f})'), 'CC BY 4.0, (c) 2026 Jiahao Li, Qingwang Zhang, Qiuyu Chen, Guozhan Qiu, Yunzhong Lou, Xiangdong Zhou'
    if d == 'hf_zero_to_cad':
        u = f.split('.')[0]
        col = 'cadquery_file' if f.endswith('.py') else 'step_file'
        shard = ztc_meta[u][0] if u in ztc_meta else 'data/test/*.parquet'
        return (f'https://huggingface.co/datasets/ADSKAILab/Zero-To-CAD-1m/resolve/09dbd1805a5e73a2757f380b93042b8089cd4f3f/'
                f'data/test/{shard} (row uuid {u}, column {col})'), 'apache-2.0 (dataset card)'
    if d == 'occt_data':
        base = 'https://raw.githubusercontent.com/Open-Cascade-SAS/OCCT/4dbfdcc448c0b3e565488afcd626c84483172db9/'
        if f.endswith('_from_brep.step'):
            return base + 'data/occ/%s.brep, converted to STEP AP214 with tools/brep2step.py (largest solid)' % f[:-len('_from_brep.step')], 'LGPL-2.1 with the OCCT exception (OCCT repository data)'
        return base + 'data/step/' + f, 'LGPL-2.1 with the OCCT exception (OCCT repository data)'
    if d == 'github_misc':
        if f.startswith('nema'):
            return 'https://raw.githubusercontent.com/gumyr/build123d/42ea4f7dcfc3d4aa6ee81b88e558197576ff6273/docs/topology_selection/examples/nema-17-bracket.step', 'Apache-2.0 (build123d repository)'
        return 'https://raw.githubusercontent.com/FreeCAD/FreeCAD/8280c2e41ab06f138fc35da83ab1b1fb9723714e/data/tests/Step/as1-ac-214.stp', 'LGPL-2.1-or-later (FreeCAD repository test data)'
    if d == 'occt_booltest':
        return 'https://raw.githubusercontent.com/kaige/occt-booltest/bb9b85a52dcf0e6ff421390371b27b741bb9b5fe/corpus-index/bottle.step', 'CC-BY-4.0 (corpus data, per the repository README; code MIT; no LICENSE file in the repository)'
    if d == 'mcneel_rebuilt':
        return 'generated by tools/gen_forum.py (OCCT 8.0.1 via cadquery-ocp); rebuilds the configuration of a McNeel forum thread, no forum file used', 'own work for this bench (same terms as this repository)'
    return '?', '?'


KIND = ['plane', 'sphere', 'cylinder', 'cone', 'torus', 'free-form']
rows = collections.defaultdict(list)
for dp, dn, fn in os.walk(root):
    for f in fn:
        p = os.path.join(dp, f)
        rel = os.path.relpath(p, root).replace(os.sep, '/')
        # Exclude tools/images/results and local-only hf_brepmfr/ (never committed or redistributed).
        if '/' not in rel or rel.startswith(('tools/', 'images/', 'results/', 'hf_brepmfr/')):
            continue
        if rel.startswith('hf_zero_to_cad/'):
            if not re.search(r'\.(stp|step|py)$', f, re.I):
                continue
        elif not re.search(r'\.(stp|step)$', f, re.I):
            continue
        url, lic = source(rel)
        o = occt.get(p) or occt.get(rel) or occt.get(os.path.normpath(p))
        faces = kinds = solids = '-'
        if o and o['list']:
            solids = o['solids']
            faces = sum(x[0] for x in o['list'])
            tot = [0] * 6
            for _, k in o['list']:
                for i, v in enumerate(k.split(',')):
                    tot[i] += int(v)
            kinds = ', '.join('%s %d' % (KIND[i], tot[i]) for i in range(6) if tot[i])
        elif o:
            solids = 0
        rows[rel.split('/')[0]].append((rel, os.path.getsize(p), solids, faces, kinds, url, lic))

print('''# brep_boolean_bench: STEP parts for BRep boolean benchmarks

Real and non-primitive solids (fillets, rounds, chamfers, free-form NURBS, threads, pockets, thin walls) collected
from pinned upstream revisions for comparing laika_cpp booleans with OCCT. `fetch.sh` re-downloads everything from
the pinned commit SHAs; `tools/` holds the drivers and source metadata (`tools/corpus_sources.json`), `RESULTS.md`
the benchmark results. Faces, solids and surface kinds below are from OCCT 8.0.1's STEP reader where recorded in
`results/occt_load.txt` (free-form = B-spline, Bezier, surface of revolution or extrusion, offset).

Files are committed only where the source states a license that allows redistribution. Notes per source:

- **nist_edm**: NIST Engineering Design Model Repository (`github.com/usnistgov/engineering-design-models` @
  `dc4ed1c352bfa7fa0976c6abc6074a7a40aa1d5a`), 1990s industry parts. Public domain in the US; `nist_edm/LICENSE.md`
  carries the repository's NIST public-domain notice. All 2,411 STEP files of the repository are included: the initial
  23 parts stay at `nist_edm/<name>` for backward compatibility and the remaining 2,388 parts live under their
  repository-relative paths (`nist_edm/models/...`, `nist_edm/tools/...`, `nist_edm/tmp/...`). Fetched sparsely via git
  packfile; zero Git LFS pointer stubs.
- **hf_brepmfr** *(local testing only, excluded from git and from the table below)*: Hugging Face `Silly98/BrepMFR` @
  `a32f70fd92513bf4b6514d54ed68a851c2c25b3c` (dataset card states `apache-2.0`). The files appear to be third-party
  vendor parts (Atlas Copco, Von Duprin, Revit exports) without stated provenance, so `hf_brepmfr/` (6 standalone STEP
  files plus all 10 members of `stp.zip`) is fetched locally by `fetch.sh`, ignored via `.gitignore`, and not
  redistributed.
- **hf_brepground**: Hugging Face `jhlee11/BRepGround` @ `3b963b0bac7fbdd54785a09f7f32405652c8e76a`, CC BY 4.0.
  Attribution: "BRepGround, Jiahao Li, Qingwang Zhang, Qiuyu Chen, Guozhan Qiu, Yunzhong Lou and Xiangdong Zhou,
  ICML 2026, arXiv:2603.11831, https://huggingface.co/datasets/jhlee11/BRepGround". All 2,694 unique parent models
  across both test shards (`assets/test-00000-of-00002.zip` and `assets/test-00001-of-00002.zip`, 2,857 STEP solids in
  total), keeping one deterministic representative solid per 8-digit parent ID (preserving the 10 initial solids and
  preferring B-spline/torus surfaces and higher STEP face counts when a parent has multiple variants).
- **hf_zero_to_cad**: Hugging Face `ADSKAILab/Zero-To-CAD-1m` @ `09dbd1805a5e73a2757f380b93042b8089cd4f3f`,
  `apache-2.0`. 1,000 rows of the `test` split (the 10 initial test rows plus 990 rows evenly stride-sampled across
  `(face_count, uuid)` over all 10,000 test rows of the 24 `data/test/*.parquet` shards, spanning 7 to 1,914 STEP
  faces); each row's `step_file` (`.step`) and `cadquery_file` (`.cadquery.py`) are stored side by side.
- **occt_data**: Open CASCADE repository sample data (`4dbfdcc448c0b3e565488afcd626c84483172db9`, LGPL-2.1 with the
  OCCT exception). `screw.step`, `linkrods.step` as is; seven `.brep` samples converted to STEP with OCCT (largest
  solid of the file).
- **github_misc**: build123d `nema-17-bracket.step` (`42ea4f7dcfc3d4aa6ee81b88e558197576ff6273`, Apache-2.0), FreeCAD
  `as1-ac-214.stp` (`8280c2e41ab06f138fc35da83ab1b1fb9723714e`, LGPL-2.1+, an assembly of plates, brackets, bolts and
  nuts).
- **occt_booltest**: the STEP input of `github.com/kaige/occt-booltest` (`bb9b85a52dcf0e6ff421390371b27b741bb9b5fe`,
  the OCCT tutorial bottle with its thread), whose corpus data is CC-BY-4.0 per its README.
- **mcneel_rebuilt**: own geometry rebuilding two McNeel forum failures (helical thread cutter, t/216730; closed solid
  of mesh triangles, t/123416). The forum attachments themselves (.3dm, and one .step) are not redistributable (forum
  terms) and were not downloaded.
''')
total = 0
for d in sorted(rows):
    print('## %s\n' % d)
    print('| file | size | solids | faces | surface kinds | source | license |')
    print('|---|---|---|---|---|---|---|')
    for rel, size, solids, faces, kinds, url, lic in sorted(rows[d]):
        total += size
        print('| `%s` | %s | %s | %s | %s | %s | %s |' % (rel.split('/', 1)[1], '%.0f KB' % (size / 1024), solids, faces, kinds, url, lic))
    print()
print('Total %.1f MB in %d files.' % (total / 1048576, sum(len(v) for v in rows.values())))
