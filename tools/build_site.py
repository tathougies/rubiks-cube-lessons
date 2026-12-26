#!/usr/bin/env python3
"""Publish the full book, separate chapter PDFs, parent guide, and static homepage.

The chapter boundaries come from the compiled book's actual PDF bookmarks,
not hard-coded page numbers. Completed lessons use their larger-print standalone PDFs.
"""
from pathlib import Path
from html import escape
import re
import shutil
from pypdf import PdfReader, PdfWriter

root = Path(__file__).resolve().parent.parent
dest = root / 'site-output'
dest.mkdir(exist_ok=True)
(dest / 'pdf').mkdir(exist_ok=True)
book = PdfReader(root / 'book.pdf')
chapters = sorted((root / 'chapters').glob('*.md'))
assert len(chapters) == 10
titles = [p.read_text().splitlines()[0].removeprefix('# ') for p in chapters]
bookmarks = {x.title: book.get_destination_page_number(x) for x in book.outline if not isinstance(x, list)}
starts = []
for i, title in enumerate(titles, 1):
    matches = [n for label, n in bookmarks.items() if label.startswith(f'Lesson {i}:')]
    assert len(matches) == 1, (title, matches)
    starts.append(matches[0])
parents = [n for label, n in bookmarks.items() if re.search(r"Parent.?s Teaching Guide", label)]
assert len(parents) == 1, bookmarks
starts.extend([parents[0], len(book.pages)])
assert all(a < b for a, b in zip(starts, starts[1:])), starts

def extract(start, end, name):
    writer = PdfWriter()
    writer.append(book, pages=(start, end), import_outline=False)
    writer.write(dest / 'pdf' / name)
    assert len(PdfReader(dest / 'pdf' / name).pages) == end - start

shutil.copyfile(root / 'book.pdf', dest / 'pdf/book.pdf')
for i in (1, 2, 3, 4):
    for kind in ('lesson', 'worksheet'):
        name = f'{kind}-{i:02}.pdf'
        shutil.copyfile(root / name, dest / 'pdf' / name)
for i in range(5, 11):
    extract(starts[i-1], starts[i], f'lesson-{i:02}.pdf')
extract(starts[10], starts[11], 'parent-guide.pdf')
topics = [
    'Meet the pieces, find their homes, and explore geometry.',
    'Fractions of a turn, angles, and cube notation.',
    'Cycles, remainders, and the white cross.',
    'Inverses, cancellation, and white corners.',
    'Group axioms and the middle layer.',
    'Permutations, factorials, and the yellow cross.',
    'Least common multiples and yellow edge positions.',
    'Commutators and yellow corner positions.',
    'Parity, invariants, and the final corner twists.',
    'Counting, generators, and an independent solve.',
]
cards = []
for i, (title, topic) in enumerate(zip(titles, topics), 1):
    if i in (1, 2, 3, 4):
        pages = len(PdfReader(dest / f"pdf/worksheet-{i:02}.pdf").pages)
        cards.append(f'''<article class="lesson ready">
          <span class="num">{i:02}</span><div><h3>{escape(title.split(': ',1)[1])}</h3>
          <p>{escape(topic)}</p><div class="lesson-links"><a class="tag worksheet-link" href="pdf/worksheet-{i:02}.pdf">Print worksheets · {pages} pages ↗</a>
          <a class="tag" href="pdf/lesson-{i:02}.pdf">Full chapter ↗</a></div></div></article>''')
    else:
        cards.append(f'''<a class="lesson" href="pdf/lesson-{i:02}.pdf">
          <span class="num">{i:02}</span><div><h3>{escape(title.split(': ',1)[1])}</h3>
          <p>{escape(topic)}</p><span class="tag">Curriculum outline · in development · Open PDF ↗</span></div></a>''')
# Exact solved-cube geometry; generate each of the nine visible tiles on three planes.
def project(x,y,z):
    return (150+40*(x-y), 150+20*(x+y)-45*z)
def tile(verts, color):
    points=' '.join(f'{u},{v}' for u,v in map(lambda v:project(*v),verts))
    return f'<polygon points="{points}" fill="{color}" stroke="#253a45" stroke-width="2.5" stroke-linejoin="round"/>'
tiles=[]
for i in range(3):
    for j in range(3):
        tiles.append(tile([(i,3,j),(i+1,3,j),(i+1,3,j+1),(i,3,j+1)],'#43ab70'))
        tiles.append(tile([(3,i,j),(3,i+1,j),(3,i+1,j+1),(3,i,j+1)],'#db524c'))
        tiles.append(tile([(i,j,3),(i+1,j,3),(i+1,j+1,3),(i,j+1,3)],'#f9d54a'))
template=(root/'site/index.html').read_text()
(dest/'index.html').write_text(template.replace('<!-- LESSONS -->','\n'.join(cards)).replace('<!-- CUBE -->','\n'.join(tiles)))
shutil.copyfile(root/'site/style.css',dest/'style.css')
(dest/'.nojekyll').touch()
# Check every local resource referenced by the produced homepage.
for url in re.findall(r'(?:href|src)="([^"]+)"',(dest/'index.html').read_text()):
    if not url.startswith(('http','#')):
        assert (dest/url).is_file(), url
print(f'Published {len(chapters)} chapters, parent guide, full book and homepage in {dest}.')
