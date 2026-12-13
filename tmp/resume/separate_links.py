from pathlib import Path
from copy import deepcopy
from docx import Document
from docx.oxml.ns import qn

root=Path(__file__).resolve().parents[2]
source=root/'output/resume/송동현_이력서_기본양식_사진포함.docx'
doc=Document(source)
table=doc.tables[0]
original=table.rows[3]._tr
links=original.xpath('./w:tc[2]/w:p/w:hyperlink')
assert len(links)==3
rows=[]
for label,link in zip(['GitHub','기술 블로그','포트폴리오'],links):
    row=deepcopy(original)
    cells=row.findall(qn('w:tc'))
    label_p=cells[0].find(qn('w:p'))
    label_p.find('.//'+qn('w:t')).text=label
    content_p=cells[1].find(qn('w:p'))
    for child in list(content_p):
        if child.tag!=qn('w:pPr'):content_p.remove(child)
    content_p.append(deepcopy(link))
    rows.append(row)
for row in rows:original.addprevious(row)
original.getparent().remove(original)
assert len(table.rows)==7
assert len(doc.inline_shapes)==1
out=root/'output/resume/송동현_이력서_기본양식_사진포함_링크구분.docx'
doc.save(out)
# Confirm each link appears separately and still retains its original target.
check=Document(out)
for row in check.tables[0].rows[3:6]:
    for h in row.cells[1]._tc.xpath('.//w:hyperlink'):
        assert check.part.rels[h.get(qn('r:id'))].target_ref.startswith('https://')
