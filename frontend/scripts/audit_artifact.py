"""Audit only the distributable static export, never the development cache."""
import hashlib
import json
from pathlib import Path
import sys

FRONTEND=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(FRONTEND))
sys.path.insert(0,str(FRONTEND.parent))
from export_public_data import payload_bytes
from verify_public_stage import redacted_findings

def audit(folder):
    folder=Path(folder)
    expected=payload_bytes()
    if (folder/'data/pilot.json').read_bytes()!=expected:raise ValueError('Published presentation bytes differ from the approved contract')
    if (folder/'brand-mark.svg').read_bytes()!=(FRONTEND.parent/'assets/brand-mark.svg').read_bytes():raise ValueError('Unexpected identity asset')
    files=[]
    for p in folder.rglob('*'):
        if p.is_symlink() or getattr(p,'is_junction',lambda:False)():raise ValueError('Linked build artifact')
        if not p.is_file():continue
        name=p.relative_to(folder).as_posix();files.append(name)
        if p.suffix.lower() in {'.csv','.ipynb','.py','.pkl','.pickle','.parquet','.pt','.pth','.map','.env'}:raise ValueError('Forbidden build file: '+name)
        if p.suffix.lower()=='.json' and name!='data/pilot.json':raise ValueError('Unexpected JSON artifact: '+name)
        if p.suffix.lower() in {'.html','.js','.css','.json','.txt','.svg'}:
            content=p.read_text(encoding='utf-8')
            # Turbopack uses a bare synthetic URL base, containing no directory or identity.
            # Only this exact vendor literal is exempted; actual paths still fail.
            if name.startswith('_next/static/chunks/turbopack-'):
                content=content.replace(chr(34)+'x'+':/'+chr(34),'synthetic-url-base')
            findings=redacted_findings(content)
            if findings:raise ValueError('Build disclosure scan flagged '+name+': '+str(findings))
    return {'files':len(files),'public_presentation_sha256':hashlib.sha256(expected).hexdigest(),'private_research_files':0,'source_maps':0,'secret_or_workstation_path_findings':0}

if __name__=='__main__':print(json.dumps(audit(FRONTEND/'out'),indent=2))
