from html import escape
from pathlib import Path
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Table, TableStyle


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = Path(__file__).resolve().parent
WIDTH = 14 * cm
BODY = ParagraphStyle(
    'body', fontName='Times-Roman', fontSize=11.5, leading=14.5,
    alignment=TA_LEFT, splitLongWords=False,
)
TITLE = ParagraphStyle(
    'title', fontName='Helvetica-Bold', fontSize=15, leading=19,
    spaceAfter=8,
)
NOTE = ParagraphStyle(
    'note', fontName='Helvetica', fontSize=9.5, leading=13,
    textColor=colors.HexColor('#4d4d4d'),
)

source = (ROOT / 'Project/b4-bab4.tex').read_text(encoding='utf-8')
section = source[source.index(r'\label{tab-4.6}'):]
section = section[:section.index(r'\end{longtable}')]
rows = []
for line in section.splitlines():
    if re.match(r'UC-\d\d &', line):
        line = re.sub(r'\\\\\[0\.4em\]$', '', line).strip()
        cells = [cell.strip() for cell in line.split('&')]
        rows.append(cells)
assert len(rows) == 4


def paragraph(text):
    return Paragraph(text, BODY)


def make_table(option, count):
    selected = rows[:count]
    if option == 'C':
        data = [[paragraph('<b>Use case dan keterkaitan</b>'),
                 paragraph('<b>Tujuan</b>'), paragraph('<b>Keluaran</b>')]]
        for identifier, actor, purpose, requirements, result in selected:
            detail = (f'<b>{escape(identifier)}</b><br/>'
                      f'Aktor: {escape(actor)}<br/>'
                      f'Kebutuhan:<br/>{escape(requirements)}')
            data.append([paragraph(detail), paragraph(escape(purpose)),
                         paragraph(escape(result))])
        widths = [WIDTH * .28, WIDTH * .30, WIDTH * .42]
    else:
        headings = ['ID', 'Aktor', 'Tujuan', 'Kebutuhan terkait', 'Keluaran']
        data = [[paragraph(f'<b>{text}</b>') for text in headings]]
        data += [[paragraph(escape(cell)) for cell in row] for row in selected]
        widths = [WIDTH * fraction for fraction in (.105, .115, .25, .18, .35)]

    table = Table(data, colWidths=widths, repeatRows=1, hAlign='LEFT')
    commands = [
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ]
    if option == 'A':
        commands += [
            ('LINEABOVE', (0, 0), (-1, 0), .9, colors.black),
            ('LINEBELOW', (0, 0), (-1, 0), .7, colors.black),
            ('LINEBELOW', (0, 1), (-1, -2), .35, colors.HexColor('#b2b2b2')),
            ('LINEBELOW', (0, -1), (-1, -1), .9, colors.black),
        ]
    else:
        commands += [
            ('GRID', (0, 0), (-1, -1), .4, colors.HexColor('#7f7f7f')),
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#ededed')),
        ]
    table.setStyle(TableStyle(commands))
    return table


options = [
    ('A', 'Formal dengan garis horizontal',
     'Lima kolom tetap. Pemisah baris tipis, tanpa garis vertikal.'),
    ('B', 'Grid tipis',
     'Lima kolom tetap. Batas setiap sel terlihat; kepala tabel abu-abu muda.'),
    ('C', 'Kolom lebih lega',
     'Tiga kolom. ID, aktor, dan kebutuhan digabung; seluruh informasi tetap ada.'),
]


def draw_paragraph(pdf, text, style, x, y):
    item = Paragraph(text, style)
    _, height = item.wrap(WIDTH, 1000)
    item.drawOn(pdf, x, y - height)
    return y - height


def draw_option(pdf, option, title, note, count, x, y):
    y = draw_paragraph(pdf, f'{option} - {title}', TITLE, x, y)
    y = draw_paragraph(pdf, note, NOTE, x, y - 8)
    y -= 14
    y = draw_paragraph(pdf, '<b>Tabel 4.4</b> Deskripsi <i>use case</i> PASsistant.',
                       BODY, x, y)
    y -= 9
    table = make_table(option, count)
    _, height = table.wrap(WIDTH, 1000)
    table.drawOn(pdf, x, y - height)
    return y - height


pdf = canvas.Canvas(str(OUTPUT / 'pilihan-format-tabel.pdf'), pagesize=A4)
pdf.setTitle('Pilihan format tabel di luar Bab 3')
for option, title, note in options:
    draw_option(pdf, option, title, note, 4, 4 * cm, A4[1] - 3 * cm)
    draw_paragraph(pdf, 'Pratinjau terpisah dari naskah. Lebar tabel 14 cm; '
                   'huruf 11,5 pt. Data diambil dari tabel pada Bab 4.',
                   NOTE, 4 * cm, 2.4 * cm)
    pdf.showPage()
pdf.save()

panel_heights = []
for option, _, _ in options:
    _, height = make_table(option, 2).wrap(WIDTH, 1000)
    panel_heights.append(height + 109)
page_height = sum(panel_heights) + 36
pdf = canvas.Canvas(str(OUTPUT / 'perbandingan.pdf'),
                    pagesize=(WIDTH + 48, page_height))
pdf.setTitle('Perbandingan tiga pilihan format tabel')
y = page_height - 22
for (option, title, note), height in zip(options, panel_heights):
    draw_option(pdf, option, title, note, 2, 24, y)
    y -= height
pdf.save()
print('Pratinjau dibuat dari empat baris tabel Bab 4; naskah tidak diubah.')
