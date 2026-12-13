from pathlib import Path
from copy import deepcopy
import re
from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph
from docx.shared import Pt
from docx.enum.text import WD_BREAK, WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ROW_HEIGHT_RULE, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

root=Path(__file__).resolve().parents[2]
doc=Document(root/'tmp/resume/user_edited_before_projects.docx')
src=Document(r'C:/Users/aica_/Downloads/송동현_이력서_포트폴리오디자인_자격증추가.docx')
def etext(e):return ''.join(e.xpath('.//w:t/text()'))
elems=list(doc.element.body)
cert_i=next(i for i,e in enumerate(elems) if etext(e)=='자격증')
removed=0
for e in reversed(elems[:cert_i]):
    if e.tag==qn('w:tbl'):break
    if etext(e).strip():break
    for border in e.xpath('./w:pPr/w:pBdr'):
        border.getparent().remove(border);removed+=1
    # Keep any authored page break, but consolidate accidental empty ruled rows.
    if not e.xpath('.//w:br') and removed:
        e.getparent().remove(e)
assert removed==3
# Begin the qualification section on the next page instead of splitting its first row.
Paragraph(elems[cert_i],doc._body).paragraph_format.page_break_before=True

def replace(cell,value,size=None):
    p=cell.paragraphs[0]
    rpr=deepcopy(p.runs[0]._r.rPr) if p.runs and p.runs[0]._r.rPr is not None else None
    for child in list(p._p):
        if child.tag!=qn('w:pPr'):p._p.remove(child)
    r=p.add_run(value)
    if rpr is not None:r._r.insert(0,rpr)
    if size:r.font.size=Pt(size)
    for extra in cell.paragraphs[1:]:extra._p.getparent().remove(extra._p)
    return p

language=next(t for t in doc.tables if t.cell(0,0).text=='언어명')
replace(language.cell(0,3),'TOEIC Speaking')
replace(language.cell(0,5),'Intermediate High (140점)')
replace(language.cell(0,7),'202603')

projects=[t for t in doc.tables if t.cell(0,0).text=='프로젝트명']
assert len(projects)==3
base=deepcopy(projects[0]._tbl)
links={4:deepcopy(projects[0].rows[5]._tr),6:deepcopy(projects[1].rows[5]._tr),5:deepcopy(projects[2].rows[5]._tr)}
heading=next(e for e in doc.element.body if etext(e)=='프로젝트 경험')
heading_template=deepcopy(heading)
keep=[]
for e in doc.element.body:
    if e is heading:break
    keep.append(e.xml)
following=False
for e in list(doc.element.body):
    if e is heading:following=True
    if following and e.tag!=qn('w:sectPr'):doc.element.body.remove(e)
sec=doc.element.body.sectPr
def insert(e):sec.addprevious(e)
def gap(h=10):
    p=doc.add_paragraph();p.paragraph_format.space_after=Pt(0);p.paragraph_format.space_before=Pt(0)
    p.paragraph_format.line_spacing=Pt(h);p.add_run().font.size=Pt(1)
def add_heading(continued=False):
    e=deepcopy(heading_template)
    ts=e.xpath('.//w:t')
    ts[0].text='프로젝트 경험 (계속)' if continued else '프로젝트 경험'
    for t in ts[1:]:t.text=''
    insert(e);gap(7)

meta={
 3:('자금세탁 모니터링 시스템','그래프 신경망 기반 자금세탁(AML) 의심거래 탐지','5','202608','202612 (진행 중)','PM, Infra, AI (기여도 25%)','AWS 인프라 분리, 환경별 배포 자동화, 외부 GPU 추론 서버 연동'),
 4:('에코펀디아','친환경 크라우드 펀딩 플랫폼','6','20250224','20250411','Backend (기여도 20%)','Kafka·STOMP 오픈 채팅, 메시지 일괄 저장, Spring Cloud 기반 MSA 구현'),
 6:('코드노바','코딩 실력을 키우는 실전 타자 플랫폼','6','20250414','20250522','Frontend (기여도 20%)','SSAFY 프로젝트 전시발표회 전시부문 1등, 2학기 자율 프로젝트 최우수상'),
 5:('끌락끌락','클라이밍을 취미로 즐길 수 있는 앱','6','20250113','20250221','Backend (기여도 25%)','기록 통계 API 8개 구현, Redis 캐싱, 국내 클라이밍장 약 200곳 데이터 수집'),
}
source_bullets=[]
def project(n):
    e=deepcopy(base);t=Table(e,doc._body)
    title,desc,team,start,end,role,summary=meta[n]
    for c,v in [(1,title),(3,team),(5,start),(7,end)]:replace(t.cell(0,c),v)
    # Use full dates from the newer resume; preserve original table structure.
    replace(t.cell(0,4),'시작일');replace(t.cell(0,6),'종료일')
    if len(start)==8:replace(t.cell(0,5),start[:4]+'.'+start[4:6]+'.'+start[6:])
    else:replace(t.cell(0,5),'2026.08')
    if len(end)==8:replace(t.cell(0,7),end[:4]+'.'+end[4:6]+'.'+end[6:])
    elif n==3:replace(t.cell(0,7),'2026.12 (진행 중)')
    replace(t.cell(1,1),desc)
    ps=[p.text.replace('\xa0',' ').strip() for p in src.tables[n].cell(0,0).paragraphs]
    tech=', '.join(re.split(r'\s{2,}',ps[-1]))
    replace(t.cell(2,1),tech)
    replace(t.cell(3,1),role)
    replace(t.cell(4,0),'수상' if n==6 else '주요 구현')
    replace(t.cell(4,1),summary)
    if n in links:
        tr=t.rows[5]._tr;tr.addprevious(deepcopy(links[n]));tr.getparent().remove(tr)
    else:
        tr=t.rows[5]._tr;tr.getparent().remove(tr)
    details=t.rows[-1].cells[1]
    template=deepcopy(details.paragraphs[0]._p)
    for p in list(details.paragraphs):p._p.getparent().remove(p._p)
    for line in ps[3 if n==6 else 2:-1]:
        line=line.replace('Kafka를STOMP','Kafka를 STOMP').replace('분석· 자금세탁','분석·자금세탁')
        source_bullets.append(line)
        p=details.add_paragraph()
        p.paragraph_format.space_before=Pt(0);p.paragraph_format.space_after=Pt(2)
        p.paragraph_format.line_spacing=Pt(11)
        p.paragraph_format.left_indent=Pt(7);p.paragraph_format.first_line_indent=Pt(-7)
        r=p.add_run('• '+line);r.font.name='Arial';r.font.size=Pt(7)
        r._r.get_or_add_rPr().get_or_add_rFonts().set(qn('w:eastAsia'),'Noto Sans KR')
        w=OxmlElement('w:w');w.set(qn('w:val'),'92');r._r.get_or_add_rPr().append(w)
    for i,row in enumerate(t.rows):
        row.height=Pt(19.3);row.height_rule=WD_ROW_HEIGHT_RULE.AT_LEAST
        for cell in row.cells:
            cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            for p in cell.paragraphs:p.paragraph_format.keep_with_next=(i<len(t.rows)-1)
    insert(e)

add_heading();project(3);gap(12);project(4)
p=doc.add_paragraph();p.paragraph_format.line_spacing=Pt(.1);p.paragraph_format.space_after=Pt(0)
p.add_run().add_break(WD_BREAK.PAGE)
add_heading(True);project(6);gap(12);project(5)

# Ensure the user's title, education edits, skill position and qualifications survive exactly.
assert [e.xml for e in list(doc.element.body)[:len(keep)]]==keep
out=root/'output/resume/송동현_이력서_프로젝트_어학_최신화.docx'
doc.save(out)
saved=Document(out)
alltext=''.join(saved.element.xpath('//w:t/text()'))
normalize=lambda s:re.sub(r'\s+','',s)
for line in source_bullets:assert normalize(line) in normalize(alltext),line
assert 'OPIC' not in alltext and 'Intermediate High (140점)' in alltext
assert len(saved.inline_shapes)==1
assert len([t for t in saved.tables if t.cell(0,0).text=='프로젝트명'])==4
assert '대내외활동' not in alltext
assert '디지털스마트부산 아카데미' not in saved.tables[2].cell(0,1).text
print('Removed three empty paragraph borders; updated four projects and TOEIC Speaking; preserved user edits.')
