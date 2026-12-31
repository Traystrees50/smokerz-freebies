#!/usr/bin/env python3
"""Local sync: ~/workspace/freebie-link-tracker/links.jsonl -> data/freebies.json, rebuild, then commit/push manually or with --push."""
import json,pathlib,subprocess,sys
src=pathlib.Path.home()/'workspace/freebie-link-tracker/links.jsonl'
root=pathlib.Path(__file__).resolve().parent.parent
rows=[json.loads(l) for l in src.read_text().splitlines() if l.strip()]
(root/'data/freebies.json').write_text(json.dumps(rows,indent=1))
subprocess.run([sys.executable,str(root/'scripts/build.py')],check=True)
print(f"synced {len(rows)} tracker rows")
if '--push' in sys.argv:
    subprocess.run(['git','-C',str(root),'add','data/freebies.json','index.html'],check=True)
    subprocess.run(['git','-C',str(root),'commit','-m','Auto-update freebies from tracker'],check=False)
    subprocess.run(['git','-C',str(root),'push'],check=True)
