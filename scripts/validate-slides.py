#!/usr/bin/env python3
"""Read-only OOXML sanity check; not a renderer or complete schema validator."""
import argparse, json, re, sys, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
NS={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
def check(path):
    errors=[]; warnings=[]; count=0
    try:
        with zipfile.ZipFile(path) as z:
            infos=z.infolist()
            if len(infos)>10000 or sum(i.file_size for i in infos)>512*1024**2 or any(i.file_size>256*1024**2 for i in infos):
                return {'file':str(path),'slides':0,'errors':['Archive exceeds safety limits'],'warnings':[],'scope':'Archive limits only; not a malware scanner'}
            if len({i.filename for i in infos})!=len(infos):
                return {'file':str(path),'slides':0,'errors':['Duplicate archive member names'],'warnings':[],'scope':'Archive limits only; not a malware scanner'}
            if any(i.file_size>16*1024**2 for i in infos if i.filename.endswith(('.xml','.rels'))):
                return {'file':str(path),'slides':0,'errors':['XML part exceeds safety limit'],'warnings':[],'scope':'Archive limits only; not a malware scanner'}
            if any(i.flag_bits & 1 for i in infos):
                return {'file':str(path),'slides':0,'errors':['Encrypted archive member'],'warnings':[],'scope':'Archive limits only; not a malware scanner'}
            bad=z.testzip()
            if bad: errors.append('CRC failure: '+bad)
            files=set(z.namelist())
            if any('vbaproject' in n.lower() or n.lower().startswith('ppt/embeddings/') or n.lower().startswith('ppt/activex/') for n in files):
                warnings.append('Potential active or embedded content; inspect in a restricted environment')
            for required in ('[Content_Types].xml','_rels/.rels','ppt/presentation.xml'):
                if required not in files: errors.append('Missing '+required)
            xmls={}
            for n in sorted(files):
                if n.endswith(('.xml','.rels')):
                    try:
                        raw=z.read(n)
                        probe=raw.replace(b'\x00',b'').upper()
                        if b'<!DOCTYPE' in probe or b'<!ENTITY' in probe:
                            errors.append('DTD/entity declaration rejected: '+n); continue
                        xmls[n]=ET.fromstring(raw)
                        if n.endswith('.rels') and any(e.get('TargetMode','').lower()=='external' for e in xmls[n]):
                            warnings.append('External relationship: '+n)
                    except ET.ParseError: errors.append('Invalid XML: '+n)
            pres=xmls.get('ppt/presentation.xml')
            size=pres.find('p:sldSz',NS) if pres is not None else None
            try: w,h=int(size.get('cx')),int(size.get('cy'))
            except (AttributeError,TypeError,ValueError): w=h=0; errors.append('Missing or invalid slide dimensions')
            if w<=0 or h<=0: errors.append('Slide dimensions must be positive')
            slides=sorted(n for n in files if re.fullmatch(r'ppt/slides/slide[0-9]+[.]xml',n))
            count=len(slides)
            if not slides: errors.append('No slide XML found')
            ids=pres.findall('p:sldIdLst/p:sldId',NS) if pres is not None else []
            if len(ids)!=count: warnings.append('Slide list and slide XML counts differ; inspect unused slides or references')
            for n in slides:
                tree=xmls.get(n)
                if tree is None: continue
                st=tree.find('p:cSld/p:spTree',NS)
                if st is None: errors.append(n+': missing shape tree'); continue
                if not w or not h: continue
                for el in list(st):
                    # Direct unrotated shapes only. Group children need transforms; intentional bleeds are warnings.
                    if el.tag.endswith('}grpSp'): continue
                    xf=el.find('p:spPr/a:xfrm',NS)
                    if xf is None: xf=el.find('p:xfrm',NS)
                    if xf is None or xf.get('rot','0')!='0': continue
                    off,ext=xf.find('a:off',NS),xf.find('a:ext',NS)
                    if off is None or ext is None: continue
                    try: x,y,cx,cy=[int(v) for v in (off.get('x'),off.get('y'),ext.get('cx'),ext.get('cy'))]
                    except (TypeError,ValueError): warnings.append(n+': unreadable shape geometry'); continue
                    if cx<0 or cy<0: errors.append(n+': negative shape extent')
                    if x < -9144 or y < -9144 or x+cx>w+9144 or y+cy>h+9144:
                        warnings.append(n+': shape outside slide (may be intentional bleed)')
    except (OSError,zipfile.BadZipFile,RuntimeError,NotImplementedError,EOFError,ValueError) as e: errors.append('Cannot read PPTX: '+str(e))
    return {'file':str(path),'slides':count,'errors':errors,'warnings':warnings,'scope':'ZIP/XML sanity + simple bounds; no malware detection guarantee, visual inspection, text overflow, overlap, full OOXML validation or compatibility guarantee'}
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('pptx',type=Path); a=p.parse_args()
    report=check(a.pptx); print(json.dumps(report,ensure_ascii=False,indent=2)); return int(bool(report['errors']))
if __name__=='__main__': sys.exit(main())
