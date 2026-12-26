#!/usr/bin/env python3
"""Structural verification, not a substitute for a cube-state simulator."""
from pathlib import Path
import json
import re
root = Path(__file__).resolve().parent.parent
chapters = sorted((root / 'chapters').glob('*.md'))
assert len(chapters) == 10, f'Expected 10 chapter Markdown files, got {len(chapters)}'
for n, path in enumerate(chapters, 1):
    content = path.read_text()
    assert content.startswith(f'# Lesson {n}:'), path
    for section in ('## Learning goals', '## Teaching sequence', '## Written workbook questions', '## Mathematician’s challenge', '## Completion check'):
        assert section in content, (path, section)
    assert len(re.findall(r'^\d+\. ', content, flags=re.MULTILINE)) >= 4, path
parent = (root / 'parent-guide.md').read_text()
assert parent.startswith("# Parent's Teaching Guide")
assert '\\appendix' in (root / 'main.tex').read_text()
assert (root / 'main.tex').read_text().rfind('parent-guide.tex') > (root / 'main.tex').read_text().rfind('10-counting.tex')
algorithms = json.loads((root / 'tools/algorithms.json').read_text())
for key, entry in algorithms.items():
    assert re.fullmatch(r"(?:[RLUDFB](?:2|')?)(?: [RLUDFB](?:2|')?)*",entry['moves']), key
print(f'Validated {len(chapters)} lessons, parent guide placement, and {len(algorithms)} algorithm records.')
