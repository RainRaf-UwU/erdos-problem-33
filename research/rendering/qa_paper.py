from pathlib import Path
import json
import logging
import re
import pdfplumber
from pypdf import PdfReader
from PIL import Image, ImageDraw

root = Path(__file__).resolve().parents[1]
logging.getLogger('pdfminer').setLevel(logging.ERROR)
pdf = root / 'erdos33_paper.pdf'
scratch = Path(__file__).resolve().parent
reader = PdfReader(str(pdf))
texts = [page.extract_text() or '' for page in reader.pages]
all_text = '\n'.join(texts)
compact_text = ''.join(all_text.split())
checks = {
    'page_count': len(reader.pages),
    'math_rendering': json.loads((scratch / 'render_checks.json').read_text(encoding='utf-8')),
    'title_present': '幂加法补集的稀疏扰动' in compact_text,
    'paper_is_draft': '研究论文草稿' in compact_text,
    'unresolved_problem_disclosed': '本文未解决' in compact_text,
    'abstract_present': 'Abstract.' in all_text,
    'formula_error_marker_absent': 'FORMULA ERROR' not in all_text,
    'reference_count': len(re.findall(r'^\[\d+\]', (root / 'erdos33_paper.md').read_text(encoding='utf-8'), re.M)),
    'page_geometry': [],
}
with pdfplumber.open(str(pdf)) as document:
    for number, page in enumerate(document.pages, 1):
        # Headers and footers are outside the body; test the entire body and its math.
        body_chars = [c for c in page.chars if 60 <= c['top'] <= page.height - 59]
        outside = [c for c in body_chars if c['x0'] < 57 or c['x1'] > page.width - 57]
        checks['page_geometry'].append({
            'page': number, 'width_pt': page.width, 'height_pt': page.height,
            'text_characters': len(body_chars), 'outside_body_horizontal_margin': len(outside),
            'outside_examples': ''.join(c['text'] for c in outside[:50]),
            'body_min_x': round(min((c['x0'] for c in body_chars), default=0), 2),
            'body_max_x': round(max((c['x1'] for c in body_chars), default=0), 2),
        })
(scratch / 'pdf_text.txt').write_text(all_text, encoding='utf-8')
(scratch / 'pdf_quality_checks.json').write_text(json.dumps(checks, ensure_ascii=False, indent=2), encoding='utf-8')

pages = sorted((scratch / 'pages').glob('page-*.png'))
thumbnail_width = 350
padding = 22
label_height = 26
for start in range(0, len(pages), 9):
    chunk = pages[start:start + 9]
    thumb_height = round(Image.open(chunk[0]).height * thumbnail_width / Image.open(chunk[0]).width)
    sheet = Image.new('RGB', (3 * (thumbnail_width + padding) + padding,
                              3 * (thumb_height + label_height + padding) + padding), '#dddddd')
    draw = ImageDraw.Draw(sheet)
    for index, path in enumerate(chunk):
        row, col = divmod(index, 3)
        x = padding + col * (thumbnail_width + padding)
        y = padding + row * (thumb_height + label_height + padding)
        page_image = Image.open(path).convert('RGB')
        page_image.thumbnail((thumbnail_width, thumb_height), Image.Resampling.LANCZOS)
        sheet.paste(page_image, (x, y + label_height))
        draw.text((x, y + 5), f'Page {start + index + 1}', fill='black')
    sheet.save(scratch / f'contact-{start // 9 + 1}.png')
print(json.dumps({
    'pages': len(reader.pages), 'title': checks['title_present'],
    'math_errors': len(checks['math_rendering']['mathErrors']),
    'horizontal_margin_exceptions': [p for p in checks['page_geometry'] if p['outside_body_horizontal_margin']],
    'contact_sheets': (len(pages) + 8) // 9,
}, ensure_ascii=False, indent=2))
