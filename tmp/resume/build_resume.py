import sys, re
from pathlib import Path
from docx import Document
from docx.shared import Mm, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT

sys.stdout.reconfigure(encoding='utf-8')
ROOT=Path(__file__).resolve().parents[2]
src=Document(r'C:/Users/aica_/Downloads/송동현_이력서_포트폴리오디자인_자격증추가.docx')
doc=Document()
sec=doc.sections[0]
sec.page_width=Mm(210); sec.page_height=Mm(297)
sec.top_margin=Mm(17); sec.bottom_margin=Mm(17)
sec.left_margin=Mm(19); sec.right_margin=Mm(19)
sec.header_distance=Mm(7); sec.footer_distance=Mm(8)

def font(style, size, bold=False, color='222222'):
    style.font.name='Noto Sans KR'; style.font.size=Pt(size)
    style.font.bold=bold; style.font.italic=False; style.font.color.rgb=RGBColor.from_string(color)
    f=style.element.get_or_add_rPr().get_or_add_rFonts()
    for k in ['ascii','hAnsi','eastAsia','cs']: f.set(qn('w:'+k),'Noto Sans KR')
    for k in list(f.attrib):
        if 'Theme' in k: del f.attrib[k]
for s in doc.styles:
    if s.type in (1,2):
        font(s,10)
font(doc.styles['Title'],23,True)
font(doc.styles['Heading 1'],12,True)
font(doc.styles['Heading 2'],10.7,True)
font(doc.styles['Subtitle'],10,False,'555555')
for border in doc.styles['Title'].element.xpath('./w:pPr/w:pBdr/w:bottom'):
    border.set(qn('w:val'),'nil')
for name in ['Normal','List Bullet']:
    p=doc.styles[name].paragraph_format
    p.line_spacing=Pt(14); p.space_after=Pt(3)
    p.widow_control=True
doc.styles['List Bullet'].paragraph_format.left_indent=Mm(3)
doc.styles['List Bullet'].paragraph_format.first_line_indent=Mm(-3)
for name in ['Heading 1','Heading 2']:
    p=doc.styles[name].paragraph_format
    p.space_before=Pt(9 if name=='Heading 1' else 7)
    p.space_after=Pt(4); p.line_spacing=1.0; p.keep_with_next=True
doc.styles['Title'].paragraph_format.space_after=Pt(4)
doc.styles['Title'].paragraph_format.line_spacing=1
doc.styles['Subtitle'].paragraph_format.space_after=Pt(5)

def para(text='',style=None,size=None,color=None,bold=None,after=None):
    p=doc.add_paragraph(text,style)
    if after is not None:p.paragraph_format.space_after=Pt(after)
    for r in p.runs:
        if size:r.font.size=Pt(size)
        if color:r.font.color.rgb=RGBColor.from_string(color)
        if bold is not None:r.bold=bold
    return p

def link(p,label,url):
    h=OxmlElement('w:hyperlink'); h.set(qn('r:id'),p.part.relate_to(url,RT.HYPERLINK,is_external=True))
    r=OxmlElement('w:r'); rp=OxmlElement('w:rPr')
    f=OxmlElement('w:rFonts')
    for key in ['ascii','hAnsi','eastAsia']:f.set(qn('w:'+key),'Noto Sans KR')
    rp.append(f)
    s=OxmlElement('w:sz');s.set(qn('w:val'),'18');rp.append(s)
    c=OxmlElement('w:color');c.set(qn('w:val'),'555555');rp.append(c)
    r.append(rp);t=OxmlElement('w:t');t.text=label;r.append(t);h.append(r);p._p.append(h)

def heading(text):
    p=para(text,'Heading 1')
    b=OxmlElement('w:pBdr'); bt=OxmlElement('w:bottom')
    for k,v in [('val','single'),('sz','3'),('space','4'),('color','BBBBBB')]:bt.set(qn('w:'+k),v)
    b.append(bt);p._p.get_or_add_pPr().append(b)
    return p

def table_rows(rows,width=34,size=9.2):
    t=doc.add_table(rows=0,cols=2);t.autofit=False
    t.columns[0].width=Mm(width);t.columns[1].width=Mm(172-width)
    tp=t._tbl.tblPr
    borders=OxmlElement('w:tblBorders')
    for side in ['top','left','bottom','right','insideH','insideV']:
        e=OxmlElement('w:'+side);e.set(qn('w:val'),'nil');borders.append(e)
    tp.append(borders)
    margins=OxmlElement('w:tblCellMar')
    for side,n in [('top',0),('bottom',0),('left',0),('right',90)]:
        e=OxmlElement('w:'+side);e.set(qn('w:w'),str(n));e.set(qn('w:type'),'dxa');margins.append(e)
    tp.append(margins)
    for a,b in rows:
        cells=t.add_row().cells
        for i,txt in enumerate([a,b]):
            p=cells[i].paragraphs[0];p.text=txt
            p.paragraph_format.space_after=Pt(2);p.paragraph_format.line_spacing=Pt(12.5)
            for r in p.runs:
                r.font.size=Pt(size)
                if i==0:r.font.color.rgb=RGBColor.from_string('666666')
        trp=cells[0]._tc.getparent().get_or_add_trPr()
        trp.append(OxmlElement('w:cantSplit'))
    return t

para('송동현','Title')
para('백엔드 개발자   DongHyeon Song','Subtitle')
p=para(size=9,after=1)
link(p,'dustkscjswo@naver.com','mailto:dustkscjswo@naver.com')
p.add_run('    010-2003-2718').font.size=Pt(9)
p=para(after=6)
for i,(label,url) in enumerate([
    ('GitHub','https://github.com/dh0728'),
    ('기술 블로그','https://gyeongsangman.tistory.com/'),
    ('포트폴리오','https://dh0728.github.io/')]):
    if i:p.add_run('    ')
    link(p,label+'  '+url.replace('https://','').rstrip('/'),url)
para('Java·Spring 기반 MSA·Kafka·Redis 백엔드 구현과 AWS 인프라 분리, 배포 자동화 경험이 있습니다.',after=4)
heading('기술')
table_rows([
('언어','Java, Python, JavaScript'),
('백엔드','Spring Boot, Spring Cloud, JPA, Django'),
('데이터베이스','MySQL, PostgreSQL, MongoDB, Redis'),
('인프라','AWS, Docker Compose, Nginx, GitHub Actions'),
('프론트엔드','React, Vue.js, Tailwind CSS')],width=27,size=9.4)
heading('프로젝트')

def project(n):
    ps=[p.text.replace('\xa0',' ').strip() for p in src.tables[n].cell(0,0).paragraphs]
    title,desc=re.split(r'\s{2,}',ps[0],maxsplit=1)
    p=para(title,'Heading 2')
    r=p.add_run('  '+desc.strip());r.bold=False;r.font.size=Pt(9.5)
    meta=re.sub(r'\s{2,}','   ',ps[1]).replace('PM · Infra · AI','PM, Infra, AI')
    p=para(meta,size=8.5,color='666666',after=3);p.paragraph_format.keep_with_next=True
    start=2
    if n==6:
        # Awards remain mapped to this project without a decorative badge.
        p=para('수상: SSAFY 전시발표회 전시부문 1등, 2학기 자율 프로젝트 최우수상',size=8.5,color='555555',after=3)
        p.paragraph_format.keep_with_next=True;start=3
    for s in ps[start:-1]:
        s=s.replace('Kafka를STOMP','Kafka를 STOMP').replace('분석· 자금세탁','분석·자금세탁')
        p=para(s,'List Bullet',size=9.6,after=2)
        p.paragraph_format.line_spacing=Pt(13.2)
    tech=', '.join(re.split(r'\s{2,}',ps[-1]))
    p=para('사용 기술: '+tech,size=8.6,color='666666',after=3)
    p.paragraph_format.line_spacing=Pt(12)

project(3);project(4)
doc.add_page_break()
heading('프로젝트 (계속)')
project(5);project(6)
heading('학력 및 교육')
def rows_from(cell):
    return [tuple(s.text.replace('\xa0',' ').strip().split('\t',1)) for s in cell.paragraphs[1:] if s.text.strip()]
table_rows(rows_from(src.tables[1].cell(0,0)),width=34,size=9.1)
heading('수상')
table_rows(rows_from(src.tables[1].cell(0,2)),width=21,size=9.1)
heading('자격증 및 어학')
table_rows(rows_from(src.tables[1].cell(2,0))+rows_from(src.tables[1].cell(2,2)),width=21,size=9.1)

p=sec.footer.paragraphs[0];p.alignment=2
r=p.add_run('송동현  ');r.font.size=Pt(8);r.font.color.rgb=RGBColor.from_string('777777')
field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');p._p.append(field)
doc.core_properties.title='송동현 이력서'
doc.core_properties.subject='백엔드 개발자 이력서'
doc.core_properties.author='송동현'
doc.core_properties.keywords=''
out=ROOT/'output/resume/송동현_이력서_기본형.docx'
doc.save(out)
print(out)
