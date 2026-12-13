from pathlib import Path
from copy import deepcopy
from docx import Document
from docx.shared import Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.table import WD_ROW_HEIGHT_RULE, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
import re

root=Path(__file__).resolve().parents[2]
original=root/'output/resume/송동현_이력서_PDF양식_편집용.docx'
latest=Document(r'C:/Users/aica_/Downloads/송동현_이력서_포트폴리오디자인_자격증추가.docx')
doc=Document(original)
original_elements=[deepcopy(e) for e in doc.element.body]
elements=list(doc.element.body)
def text(e):return ''.join(e.xpath('.//w:t/text()'))
def find_heading(name):return next(i for i,e in enumerate(elements) if e.tag==qn('w:p') and text(e)==name)
def following_table(i):return next(e for e in elements[i+1:] if e.tag==qn('w:tbl'))
education_idx=find_heading('교육이수')
education=following_table(education_idx)
cert_idx=find_heading('자격증')
language_idx=find_heading('어학능력')
skill_idx=find_heading('SW 역량 (보유기술 및 프로그래밍언어)')
project_idx=find_heading('프로젝트 경험')
project_tables=[e for e in elements[project_idx+1:] if e.tag==qn('w:tbl')]
assert len(project_tables)==4

def pf(p):
    f=p.paragraph_format;f.space_before=Pt(0);f.space_after=Pt(0);f.line_spacing=Pt(11)
    f.widow_control=False

def write(cell,value,bold=False,size=7):
    p=cell.paragraphs[0];p.text='';pf(p)
    r=p.add_run(value);r.bold=bold;r.font.size=Pt(size);r.font.name='Arial'
    r._r.get_or_add_rPr().get_or_add_rFonts().set(qn('w:eastAsia'),'Noto Sans KR')
    p.alignment=WD_ALIGN_PARAGRAPH.CENTER if bold else WD_ALIGN_PARAGRAPH.LEFT
    cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER

def native_table(rows,widths,header=False,label=False,minheight=19.3):
    t=doc.add_table(rows=0,cols=len(widths));t.autofit=False
    for c,w in zip(t.columns,widths):c.width=Pt(w)
    tp=t._tbl.tblPr
    tp.find(qn('w:tblW')).set(qn('w:w'),str(round(sum(widths)*20)))
    tp.find(qn('w:tblW')).set(qn('w:type'),'dxa')
    ind=OxmlElement('w:tblInd');ind.set(qn('w:w'),'86');ind.set(qn('w:type'),'dxa');tp.append(ind)
    borders=OxmlElement('w:tblBorders')
    for side in ['top','bottom','left','right','insideH','insideV']:
        e=OxmlElement('w:'+side);e.set(qn('w:val'),'single');e.set(qn('w:sz'),'3');e.set(qn('w:color'),'E7CFC3');borders.append(e)
    tp.append(borders)
    margins=OxmlElement('w:tblCellMar')
    for side in ['top','bottom','left','right']:
        e=OxmlElement('w:'+side);e.set(qn('w:w'),'86' if side in ['left','right'] else '0');e.set(qn('w:type'),'dxa');margins.append(e)
    tp.append(margins)
    for i,values in enumerate(rows):
        row=t.add_row();row.height=Pt(minheight);row.height_rule=WD_ROW_HEIGHT_RULE.AT_LEAST
        row._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
        for j,(cell,value,w) in enumerate(zip(row.cells,values,widths)):
            cell.width=Pt(w)
            is_label=(header and i==0) or (label and j==0)
            write(cell,value,bold=is_label,size=7.2)
            if is_label:
                sh=OxmlElement('w:shd');sh.set(qn('w:fill'),'FFF4EB');cell._tc.get_or_add_tcPr().append(sh)
        if header and i==0:row._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
    return t._tbl

# Preserve education already recorded in the PDF while adding the latest program.
edu_rows=[
    ('교육기간','교육명 및 교육기관','교육내용 / 이수 현황'),
    ('2026.05 ~ 현재','인공지능사관학교 7기 AI금융 부트캠프','참여 중'),
    ('2024.07 ~ 2025.06','삼성 청년 SW 아카데미 12기\n삼성전자주식회사','1,620시간 수료\nPython, Vue, Django, 알고리즘, JS, RDB'),
    ('2024.02 ~ 2024.06','SW 전문인재양성 웹 개발 과정\n디지털스마트부산 아카데미','HTML, CSS, JS, REACT DB'),
]
edu_table=native_table(edu_rows,[94,220,223],header=True,minheight=22)
cert_rows=[('취득년월','자격명')]
for p in latest.tables[1].cell(2,0).paragraphs[1:]:
    date,title=p.text.replace('\xa0',' ').strip().split('\t',1)
    cert_rows.append((date.strip(),title.strip()))
cert_rows.append(('2018.11','운전면허증 1종 보통'))
cert_table=native_table(cert_rows,[94,443],header=True,minheight=18)
skill_rows=[
    ('언어','Java, Python, JavaScript'),
    ('백엔드','Spring Boot, Spring Cloud, JPA, Django'),
    ('데이터베이스','MySQL, PostgreSQL, MongoDB, Redis'),
    ('인프라','AWS, Docker Compose, Nginx, GitHub Actions'),
    ('프론트엔드','React, Vue.js, Tailwind CSS'),
]
skill_table=native_table(skill_rows,[94,443],label=True,minheight=19.3)

# Reflow the existing sections without changing unrelated prose or data.
section=doc.element.body.sectPr
for e in list(doc.element.body):
    if e is not section:doc.element.body.remove(e)
def append(e):section.addprevious(deepcopy(e))
def gap(height=10):
    p=doc.add_paragraph();pf(p);p.paragraph_format.line_spacing=Pt(height);p.add_run().font.size=Pt(1)
def heading(index,new_text=None):
    h=deepcopy(elements[index])
    if new_text:
        ts=h.xpath('.//w:t')
        ts[0].text=new_text
        for node in ts[1:]:node.text=''
    append(h);gap(7)
def pagebreak():
    p=doc.add_paragraph();pf(p);p.paragraph_format.line_spacing=Pt(.1)
    p.add_run().add_break(WD_BREAK.PAGE)

# Page 1: retain profile, academic record, activities and awards in source order.
for e in elements[:cert_idx-1]:
    append(edu_table if e is education else e)

# Page 2: qualifications, language record, compact skills and the complete first project.
pagebreak()
heading(cert_idx);append(cert_table);gap(12)
heading(language_idx);append(following_table(language_idx));gap(12)
heading(skill_idx,'기술 역량 (Skill)');append(skill_table);gap(12)
heading(project_idx)
eco=deepcopy(project_tables[0])
detailrow=deepcopy(project_tables[1].find(qn('w:tr')))
detailcells=detailrow.findall(qn('w:tc'))
for cell in detailcells:
    for span in cell.xpath('./w:tcPr/w:gridSpan'):span.getparent().remove(span)
sp=OxmlElement('w:gridSpan');sp.set(qn('w:val'),str(len(eco.find(qn('w:tblGrid')))-1))
detailcells[1].find(qn('w:tcPr')).append(sp)
eco.append(detailrow)
append(eco)

# Page 3: retain all remaining project content and links.
pagebreak();heading(project_idx,'프로젝트 경험 (계속)')
append(project_tables[2]);gap(12);append(project_tables[3])

out=root/'output/resume/송동현_이력서_기술_자격증_교육_최신화.docx'
doc.save(out)
saved=Document(out)
alltext=''.join(saved.element.xpath('//w:t/text()'))
norm=lambda t:re.sub(r'\s+','',t)
for rows in [edu_rows,cert_rows,skill_rows]:
    for row in rows:
        for value in row:assert norm(value) in norm(alltext),value
for e in [elements[5],following_table(find_heading('학력사항')),following_table(find_heading('대내외활동')),following_table(find_heading('수상내역')),following_table(language_idx),*project_tables]:
    assert norm(text(e)) in norm(alltext),'Unexpected unrelated content change'
assert len(saved.inline_shapes)==1
assert '수준중' not in norm(alltext)
print('Verified: 3 education records, 9 qualifications, 5 skill groups; unrelated text and photo preserved.')
