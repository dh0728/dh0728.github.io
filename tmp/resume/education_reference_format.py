from pathlib import Path
from copy import deepcopy
from docx import Document
from docx.table import Table
from docx.oxml.ns import qn

root=Path(__file__).resolve().parents[2]
doc=Document(root/'output/resume/송동현_이력서_기술_자격증_교육_최신화.docx')
template=Document(root/'output/resume/송동현_이력서_PDF양식_편집용.docx')
old=next(t for t in doc.tables if t.cell(0,0).text=='교육기간')
ref=next(t for t in template.tables if t.cell(0,0).text=='교육명')
new=deepcopy(ref._tbl)
original_rows=new.findall(qn('w:tr'))
new.insert(list(new).index(original_rows[0]),deepcopy(original_rows[0]))
new.insert(list(new).index(original_rows[0]),deepcopy(original_rows[1]))
t=Table(new,doc._body)

def set_text(cell,value):
    p=cell.paragraphs[0]
    r=deepcopy(p.runs[0]._r)
    for node in list(r):
        if node.tag!=qn('w:rPr'):r.remove(node)
    from docx.oxml import OxmlElement
    tx=OxmlElement('w:t');tx.text=value;r.append(tx)
    for node in list(p._p):
        if node.tag!=qn('w:pPr'):p._p.remove(node)
    p._p.append(r)

records=[
 ('7기 AI금융 부트캠프','인공지능사관학교','202605','참여 중','AI금융 부트캠프 참여 중'),
 ('삼성 청년 SW 아카데미 12기','삼성전자주식회사','202407','202506','Python, Vue, Django, 알고리즘, JS, RDB (총 1,620시간 수료)'),
 ('SW 전문인재양성 웹 개발 과정','디지털스마트부산 아카데미','202402','202406','HTML, CSS, JS, REACT DB'),
]
for i,(course,org,start,end,details) in enumerate(records):
    row=i*2
    for c,value in zip([1,3,5,7],[course,org,start,end]):set_text(t.cell(row,c),value)
    set_text(t.cell(row+1,1),details)
    for cell in t.rows[row].cells:
        for p in cell.paragraphs:p.paragraph_format.keep_with_next=True

unchanged=[e.xml for e in doc.element.body if e is not old._tbl]
old._tbl.addprevious(new);old._tbl.getparent().remove(old._tbl)
assert unchanged==[e.xml for e in doc.element.body if e is not new]
assert len(t.rows)==6
assert len(doc.inline_shapes)==1
out=root/'output/resume/송동현_이력서_최신화_교육양식수정.docx'
doc.save(out)
print('Education layout updated; three programs retained; all other document content unchanged.')
