#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
python3 -c 'import sys; assert __debug__ and sys.version_info >= (3,9)'
python3 query_graph.py --validate
python3 -O oracle.py
python3 - <<'EOF'
import pathlib, shutil, tempfile
import yaml
here = pathlib.Path('.').resolve()
with tempfile.TemporaryDirectory() as td:
    tmp = pathlib.Path(td)
    shutil.copy2(here / 'query_graph.py', tmp / 'query_graph.py')
    base_claims = (here / 'claims.jsonl').read_text(encoding='utf-8').rstrip('\n')
    delta_claims = (here / 'delta_claims.jsonl').read_text(encoding='utf-8').rstrip('\n')
    (tmp / 'claims.jsonl').write_text(base_claims + '\n' + delta_claims + '\n', encoding='utf-8')
    base_obj = yaml.safe_load((here / 'objects.yaml').read_text(encoding='utf-8'))
    delta_obj = yaml.safe_load((here / 'delta_objects.yaml').read_text(encoding='utf-8'))
    merged = {
        'objects': base_obj['objects'] + delta_obj['objects'],
        'counterexamples': base_obj['counterexamples'] + delta_obj['counterexamples'],
    }
    (tmp / 'objects.yaml').write_text(yaml.safe_dump(merged, sort_keys=False), encoding='utf-8')
    import subprocess, sys
    subprocess.run([sys.executable, str(tmp / 'query_graph.py'), '--validate', '--open'], check=True)
EOF
python3 verify_w11e.py
python3 verify_w11e_p2.py
printf '%s\n' 'Wave 11E Phases 1+2 cross-audit replay passed (0 binary floats)'
