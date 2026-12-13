from pathlib import Path
from docx import Document
from docx.shared import Mm, Pt
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH

root=Path(__file__).resolve().parents[2]
doc=Document(root/'output/resume/송동현_이력서_기본양식.docx')
t=doc.tables[0]
t.add_column(Mm(37))
t.autofit=False
for column,width in zip(t.columns,[27,108,37]):
    column.width=Mm(width)
for row in t.rows:
    for cell,width in zip(row.cells,[27,108,37]):
        cell.width=Mm(width)
photo=t.cell(0,2).merge(t.cell(4,2))
photo.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
p=photo.paragraphs[0]
p.alignment=WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before=Pt(0)
p.paragraph_format.space_after=Pt(0)
p.paragraph_format.line_spacing=1.0
p.add_run().add_picture(str(root/'tmp/resume/image3.png'),width=Mm(32))
for row in t.rows:
    for cell in row.cells[:2]:
        cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
for row in t.rows[:-1]:
    for cell in row.cells[:2]:
        for p in cell.paragraphs:p.paragraph_format.keep_with_next=True
out=root/'output/resume/송동현_이력서_기본양식_사진포함.docx'
doc.save(out)
