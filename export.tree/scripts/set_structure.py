"""Copy a GIFTI file of tpl-dhcpSym with its AnatomicalStructurePrimary set from its hemisphere.

Some registration spheres (``space-dhcpSym40``) carry wrong or missing values, as the authors'
files do: the left sphere of cohort 44 says CortexRight in the metadata of the file, the point
sets of 28 spheres say Invalid, and the point sets of the 4 spheres of weeks 39 and 41 have no
metadata. This script sets every AnatomicalStructurePrimary entry of the file (of the file and of
its DataArrays) to CortexLeft for ``hemi-L`` and CortexRight for ``hemi-R`` in the file name, and
writes that entry into the empty metadata (``<MetaData/>``) of a point set that has none. Nothing
else changes. It stops on an entry with any other value than CortexLeft, CortexRight or Invalid,
on a point set whose metadata is neither empty nor holds the entry, and on a file name without
``hemi-L``/``hemi-R``.

Usage: python set_structure.py IN_FILE OUT_FILE
Prints what it changed; writes OUT_FILE in any case.
"""

import re
import sys

ENTRY = re.compile(
    r'(<Name>\s*<!\[CDATA\[AnatomicalStructurePrimary\]\]>\s*</Name>\s*'
    r'<Value>\s*<!\[CDATA\[)([^\]]*)(\]\]>\s*</Value>)'
)

src, out = sys.argv[1:3]
hemi = re.findall(r'_hemi-([LR])_', src.rsplit('/', 1)[-1])
if len(hemi) != 1:
    raise SystemExit(f'{src}: no hemi-L or hemi-R in the name')
want = {'L': 'CortexLeft', 'R': 'CortexRight'}[hemi[0]]
with open(src, 'rb') as f:
    text = f.read().decode('utf-8')
changed = []


def fix(m):
    if m.group(2) not in ('CortexLeft', 'CortexRight', 'Invalid'):
        raise SystemExit(f'{src}: AnatomicalStructurePrimary {m.group(2)!r}')
    if m.group(2) != want:
        changed.append(m.group(2))
    return m.group(1) + want + m.group(3)


text = ENTRY.sub(fix, text)
POINTSET = r'<DataArray\s[^>]*Intent="NIFTI_INTENT_POINTSET"[^>]*>'
EMPTY = re.compile('(' + POINTSET + r'\n)([ \t]*)<MetaData/>')
for m in re.finditer(POINTSET + r'\s*(<MetaData/>|<MetaData>.*?</MetaData>)', text, re.S):
    if m.group(1) != '<MetaData/>' and not ENTRY.search(m.group(1)):
        raise SystemExit(f'{src}: point-set metadata without AnatomicalStructurePrimary')


def add(m):
    ind = m.group(2)
    changed.append('none (added)')
    return (m.group(1) + ind + '<MetaData>\n'
            + ind + '   <MD>\n'
            + ind + '      <Name><![CDATA[AnatomicalStructurePrimary]]></Name>\n'
            + ind + f'      <Value><![CDATA[{want}]]></Value>\n'
            + ind + '   </MD>\n'
            + ind + '</MetaData>')


text = EMPTY.sub(add, text)
with open(out, 'wb') as f:
    f.write(text.encode('utf-8'))
print(src, want, 'changed:', ', '.join(changed) if changed else 'nothing')
