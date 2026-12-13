from pathlib import Path
import hashlib
import json
import re


ROOT = Path(__file__).resolve().parents[2] / 'Project'
WIDTHS = {
    'tab-2.1': (.23, .36, .41),
    'tab-2.2': (.06, .20, .32, .42),
    'tab-4.3': (.14, .26, .60),
    'tab-4.4': (.14, .43, .43),
    'tab-4.5': (.17, .25, .58),
    'tab-4.6': (.105, .115, .25, .18, .35),
    'tab-4.7': (.27, .73),
    'tab-4.8': (.27, .73),
    'tab-4.9': (.27, .73),
    'tab:b4-kanal': (.28, .22, .25, .25),
    'tab:b4-batas': (.25, .27, .48),
    'tab:b4-data': (.22, .78),
    'tab:b4-bukti-aspek': (.17, .16, .16, .51),
    'tab:b4-uji-fungsional': (.18, .29, .53),
    'tab:b4-uji-nonfungsional': (.20, .80),
    'tab:b4-uc04': (.27, .73),
    'tab:b5-perangkat': (.29, .71),
    'tab:b5-paket': (.29, .18, .53),
    'tab:b5-modul': (.26, .34, .40),
    'tab:b5-hasil-uji': (.28, .14, .14, .25, .19),
    'tab:app-rekaman': (.46, .54),
    'tab:app-fungsional': (.16, .34, .50),
    'tab:app-nonfungsional': (.16, .34, .50),
    'tab:b2-teknologi': (.23, .27, .50),
    'tab:app-uji-modul': (.88, .12),
}
FILES = ['b2-bab2.tex', 'b4-bab4.tex', 'b4-rancangan.tex',
         'b4-skenario-tambahan.tex', 'b5-bab5.tex', 'a8-lampiran.tex',
         'tables/teknologi-bab2.tex', 'tables/bab5-hasil-uji-modul.tex']
TABLE = re.compile(
    r'\\small\s*\\singlespacing(?P<gap>.*?)'
    r'\\begin\{(?P<env>longtable|tabular)\}[^\n]*\n'
    r'(?P<content>.*?)\\end\{(?P=env)\}', re.S)
CODE = re.compile(r'(?<![\w:-])(?:UC|AK|KF|KNF|U|N)-\d{2}[a-z]?(?![\w-])')
checks = []
seen = set()


def row_contents(body):
    rows = []
    for line in body.splitlines():
        if '&' in line:
            line = re.sub(r'\\mbox\{([^{}]+)\}', r'\1', line)
            line = re.sub(r'\\\\(?:\[[^\]]*\])?\s*$', '', line).strip()
            rows.append(line)
    return rows


def convert(match):
    original = match[0]
    labels = re.findall(r'\\label\{([^}]+)\}', original)
    if not labels:
        labels = re.findall(r'\\label\{([^}]+)\}', source[:match.start()])
    label = labels[-1]
    widths = WIDTHS[label]
    assert label not in seen
    assert abs(sum(widths) - 1) < 1e-8
    seen.add(label)
    env = match['env']
    content = match['content']
    if env == 'longtable':
        header, body = content.split('\\endfoot\n', 1)
        if '(lanjutan)' not in header:
            continuation = ('\\endfirsthead\n\\multicolumn{'
                            + str(len(widths)) + '}{@{}l@{}}{Tabel~\\ref{'
                            + label + '} (lanjutan)}\\\\\n')
            header = header.replace('\\endfirsthead\n', continuation, 1)
        header += '\\endfoot\n'
    else:
        header, body = content.split('\\midrule\n', 1)
        header += '\\midrule\n'

    before = row_contents(body)
    lines = []
    previous_row = False
    separator = False
    for line in body.splitlines():
        if '&' in line:
            if previous_row and not separator:
                lines.append('\\formalrowsep')
            line = re.sub(r'\\\\\[[^\]]*\]\s*$', r'\\\\', line)
            line = CODE.sub(lambda item: '\\mbox{' + item[0] + '}', line)
            previous_row = True
            separator = False
        elif '\\midrule' in line:
            separator = True
        lines.append(line)
    body = '\n'.join(lines) + '\n'
    assert before == row_contents(body), label
    columns = []
    for index, width in enumerate(widths):
        numeric = ((label == 'tab:b5-hasil-uji' and index > 0)
                   or (label == 'tab:app-uji-modul' and index == 1))
        alignment = '\\raggedleft' if numeric else '\\raggedright'
        columns.append('>{' + alignment + '\\arraybackslash}p{'
                       + f'{width:g}' + '\\formaltablewidth}')
    specification = '{@{}' + ''.join(columns) + '@{}}'
    result = ('\\formaltablesetup{' + str(len(widths)) + '}'
              + match['gap'] + '\\begin{' + env + '}' + specification + '\n'
              + header + body + '\\end{' + env + '}')
    assert re.findall(r'\\(?:cite|label)\{[^}]+\}', original) == re.findall(
        r'\\(?:cite|label)\{[^}]+\}', result), label
    checks.append({'label': label, 'rows': len(before),
                   'content_sha256': hashlib.sha256('\n'.join(before).encode()).hexdigest()})
    return result


chapter_three = hashlib.sha256((ROOT / 'b3-bab3.tex').read_bytes()).hexdigest()
changes = {}
for name in FILES:
    path = ROOT / name
    raw = path.read_bytes()
    source = raw.decode('utf-8').replace('\r\n', '\n')
    assert '\\formaltablesetup' not in source, name
    revised, count = TABLE.subn(convert, source)
    assert count > 0, name
    if b'\r\n' in raw:
        revised = revised.replace('\n', '\r\n')
    changes[path] = revised.encode('utf-8')
assert seen == set(WIDTHS), sorted(set(WIDTHS) - seen)
for path, data in changes.items():
    path.write_bytes(data)
assert chapter_three == hashlib.sha256((ROOT / 'b3-bab3.tex').read_bytes()).hexdigest()
report = {'style': 'A - formal, horizontal rules only', 'tables': checks,
          'chapter_three_sha256': chapter_three, 'table_content_preserved': True}
Path(__file__).with_name('validasi-implementasi.json').write_text(
    json.dumps(report, indent=2) + '\n', encoding='utf-8')
print(f'Gaya A diterapkan pada {len(checks)} tabel dalam {len(changes)} berkas.')
print(f'{sum(item["rows"] for item in checks)} baris data dipertahankan; Bab 3 identik.')
