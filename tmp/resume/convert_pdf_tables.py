from pathlib import Path
from collections import defaultdict
import re, json
import pdfplumber
from docx import Document
from docx.shared import Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.table import WD_ROW_HEIGHT_RULE, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.opc.constants import RELATIONSHIP_TYPE as RT

ROOT=Path(__file__).resolve().parents[2]
PDF=Path(r'C:/Users/aica_/Downloads/resume_송동현_20261204105726.pdf')
doc=Document();s=doc.sections[0]
s.page_width=Pt(595);s.page_height=Pt(842)
s.top_margin=Pt(28.5);s.bottom_margin=Pt(24)
s.left_margin=Pt(28.5);s.right_margin=Pt(28.5)
s.header_distance=Pt(0);s.footer_distance=Pt(0)
for style in [doc.styles['Normal'],doc.styles['Heading 1']]:
    style.font.name='Arial';style.font.size=Pt(6.7)
    style.element.get_or_add_rPr().get_or_add_rFonts().set(qn('w:eastAsia'),'Noto Sans KR')
    pf=style.paragraph_format
    pf.space_before=Pt(0);pf.space_after=Pt(0);pf.line_spacing=Pt(10.5)
    pf.widow_control=False

def pformat(p):
    f=p.paragraph_format
    f.space_before=Pt(0);f.space_after=Pt(0);f.line_spacing=Pt(10.5)
    f.widow_control=False
    for name in ['autoSpaceDE','autoSpaceDN','snapToGrid']:
        e=OxmlElement('w:'+name);e.set(qn('w:val'),'0');p._p.get_or_add_pPr().append(e)

def put(p,text,bold=False,size=6.7,url=None):
    r=p.add_run(text);r.font.name='Arial';r.font.size=Pt(size);r.bold=bold
    rp=r._r.get_or_add_rPr();rp.get_or_add_rFonts().set(qn('w:eastAsia'),'Noto Sans KR')
    w=OxmlElement('w:w');w.set(qn('w:val'),'92');rp.append(w)
    if url:
        r.font.color.rgb=RGBColor(0,0,255);r.underline=True
        h=OxmlElement('w:hyperlink');h.set(qn('r:id'),p.part.relate_to(url,RT.HYPERLINK,is_external=True))
        h.append(r._r);p._p.append(h)

def spacer(height):
    if height<0.3:return
    p=doc.add_paragraph();pformat(p)
    p.paragraph_format.line_spacing=Pt(height*.88)
    p.add_run().font.size=Pt(1)

def table_style(t,width,border=True,padding=4.3):
    t.autofit=False
    tp=t._tbl.tblPr
    tw=tp.find(qn('w:tblW'));tw.set(qn('w:w'),str(round(width*20)));tw.set(qn('w:type'),'dxa')
    ind=OxmlElement('w:tblInd');ind.set(qn('w:w'),str(round(padding*20)));ind.set(qn('w:type'),'dxa');tp.append(ind)
    b=OxmlElement('w:tblBorders')
    for side in ['top','bottom','left','right','insideH','insideV']:
        e=OxmlElement('w:'+side);e.set(qn('w:val'),'single' if border else 'nil')
        e.set(qn('w:sz'),'3');e.set(qn('w:color'),'E7CFC3');b.append(e)
    tp.append(b)
    mar=OxmlElement('w:tblCellMar')
    for side in ['top','bottom','left','right']:
        e=OxmlElement('w:'+side);e.set(qn('w:w'),str(round(padding*20)) if side in ['left','right'] else '0');e.set(qn('w:type'),'dxa');mar.append(e)
    tp.append(mar)

def shade(cell):
    e=OxmlElement('w:shd');e.set(qn('w:fill'),'FFF4EB');cell._tc.get_or_add_tcPr().append(e)

def make_table(page,source,parent=doc):
    xs=sorted(set(round(x,2) for b in source.cells for x in [b[0],b[2]]))
    ys=sorted(set(round(y,2) for b in source.cells for y in [b[1],b[3]]))
    t=parent.add_table(rows=len(ys)-1,cols=len(xs)-1)
    table_style(t,xs[-1]-xs[0])
    for j in range(len(xs)-1):t.columns[j].width=Pt(xs[j+1]-xs[j])
    for i,row in enumerate(t.rows):
        row.height=Pt(ys[i+1]-ys[i]);row.height_rule=WD_ROW_HEIGHT_RULE.AT_LEAST
        row._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
        for j,cell in enumerate(row.cells):cell.width=Pt(xs[j+1]-xs[j])
    for bbox in source.cells:
        x0,y0,x1,y1=[round(v,2) for v in bbox]
        a,b,c,d=xs.index(x0),ys.index(y0),xs.index(x1),ys.index(y1)
        cell=t.cell(b,a)
        if c-a>1 or d-b>1:cell=cell.merge(t.cell(d-1,c-1))
        crop=page.crop(bbox)
        text=crop.extract_text(x_tolerance=1,y_tolerance=2) or ''
        chars=[ch for ch in crop.chars if ch['text'].strip()]
        bold=bool(chars) and sum('Bold' in ch['fontname'] for ch in chars)/len(chars)>.8
        if bold:
            shade(cell)
            mar=OxmlElement('w:tcMar')
            for side in ['left','right']:
                e=OxmlElement('w:'+side);e.set(qn('w:w'),'20');e.set(qn('w:type'),'dxa');mar.append(e)
            cell._tc.get_or_add_tcPr().append(mar)
        borders=OxmlElement('w:tcBorders')
        for side in ['top','bottom','left','right']:
            e=OxmlElement('w:'+side);e.set(qn('w:val'),'single');e.set(qn('w:sz'),'3');e.set(qn('w:color'),'E7CFC3');borders.append(e)
        cell._tc.get_or_add_tcPr().append(borders)
        cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
        p=cell.paragraphs[0];pformat(p)
        p.alignment=WD_ALIGN_PARAGRAPH.CENTER if bold else WD_ALIGN_PARAGRAPH.LEFT
        put(p,text,bold,url=text if text.startswith('https://') else None)
    return t

audit=[]
with pdfplumber.open(PDF) as pdf:
    for page_no,page in enumerate(pdf.pages):
        if page_no:
            p=doc.add_paragraph();pformat(p)
            p.paragraph_format.line_spacing=Pt(.1)
            p.add_run().add_break(__import__('docx.enum.text',fromlist=['WD_BREAK']).WD_BREAK.PAGE)
        tables=page.find_tables()
        outside=[]
        for ch in page.chars:
            cx=(ch['x0']+ch['x1'])/2;cy=(ch['top']+ch['bottom'])/2
            if not any(t.bbox[0]<=cx<=t.bbox[2] and t.bbox[1]<=cy<=t.bbox[3] for t in tables):outside.append(ch)
        grouped=defaultdict(list)
        for ch in outside:grouped[round(ch['top']/2)*2].append(ch)
        events=[(t.bbox[1],'table',t) for t in tables]
        for y,chars in grouped.items():
            chars.sort(key=lambda c:c['x0'])
            text=pdfplumber.utils.extract_text(chars,x_tolerance=1,y_tolerance=2).strip()
            events.append((min(c['top'] for c in chars),'heading',(text,max(c['size'] for c in chars))))
        events.sort(key=lambda e:e[0])
        cursor=28.5
        for top,kind,thing in events:
            if kind=='heading':
                text,size=thing
                is_title=size>9
                box_top=top-5 if is_title else top-1
                spacer(box_top-cursor)
                p=doc.add_paragraph();pformat(p)
                h=22 if is_title else 15
                p.paragraph_format.line_spacing=Pt(h)
                put(p,text,True,10.1 if is_title else 7.15)
                p.paragraph_format.keep_with_next=True
                if is_title:p.alignment=WD_ALIGN_PARAGRAPH.CENTER
                borders=OxmlElement('w:pBdr')
                for side in (['top','bottom','left','right'] if is_title else ['bottom']):
                    e=OxmlElement('w:'+side);e.set(qn('w:val'),'single');e.set(qn('w:sz'),'3')
                    e.set(qn('w:color'),'E7CFC3' if is_title else '6A4533')
                    e.set(qn('w:space'),'3' if is_title else '0');borders.append(e)
                p._p.get_or_add_pPr().append(borders)
                cursor=box_top+h
                audit.append(text)
            else:
                spacer(top-cursor)
                if page_no==0 and thing==tables[0]:
                    outer=doc.add_table(rows=1,cols=2);table_style(outer,537,False,0)
                    outer.columns[0].width=Pt(94.66);outer.columns[1].width=Pt(442.3)
                    outer.cell(0,0).width=Pt(94.66);outer.cell(0,1).width=Pt(442.3)
                    p=outer.cell(0,0).paragraphs[0];pformat(p);p.paragraph_format.line_spacing=1
                    p.add_run().add_picture(str(ROOT/'tmp/resume/pdfphoto-0.jpg'),width=Pt(83.18))
                    right=outer.cell(0,1)
                    first=right.paragraphs[0];first._element.getparent().remove(first._element)
                    make_table(page,thing,right)
                    last=right.paragraphs[-1];pformat(last);last.paragraph_format.line_spacing=Pt(.1)
                    cursor=top+107.5
                else:
                    make_table(page,thing)
                    cursor=thing.bbox[3]
                for bbox in thing.cells:audit.append(page.crop(bbox).extract_text(x_tolerance=1,y_tolerance=2) or '')
doc.core_properties.title='송동현 이력서'
doc.core_properties.author='송동현'
doc.save(ROOT/'output/resume/송동현_이력서_PDF양식_편집용.docx')
# Whitespace-independent text coverage verifies that the reconstruction preserves PDF text.
normalize=lambda s:re.sub(r'\s+','',s)
saved=Document(ROOT/'output/resume/송동현_이력서_PDF양식_편집용.docx')
all_text=''.join(saved.element.xpath('//w:t/text()'))
missing=[t for t in audit if normalize(t) not in normalize(all_text)]
assert not missing,missing
print('Verified editable text blocks:',len(audit),'tables:',len(saved.tables))
