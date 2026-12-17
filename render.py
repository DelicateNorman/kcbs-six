"""Render the proof. Run from this directory."""
from pathlib import Path
import re,subprocess
parts=['overview','invariants','real','pushing','sector','corners','scalar']
pages=[]
for key in parts:
    p=Path(key+'.md').read_text().replace(' · ', ' / ')
    p=re.sub(r'\[([^\]]+\.py)\]\([a-z]+\.py\)',r'**\1**',p)
    for k in parts:
        p=p.replace(']('+k+'.md)','](#'+k+')')
    title,rest=p.split('\n',1)
    if key=='invariants':
        rest=rest.replace('## Characteristic','\\clearpage\n\n## Characteristic').replace('## Why','\\clearpage\n\n## Why')
    if key=='pushing':
        rest,extra=rest.split('## One eigenvalue at a time')
        rest+='\nWhen the two eigenvalues are on opposite sides, this proves reality directly. We next exclude both same-side cases. The final two sections give an alternative proof using (5).'
    if key=='scalar':
        pages.append('# Alternative continuation argument\n\n## One eigenvalue at a time'+extra)
    pages.append(title+' {#'+key+'}\n'+rest)
subprocess.run(['pandoc','-f','markdown','-o','proof.pdf','-H','layout.tex',
 '-V','geometry:margin=20mm','-V','papersize:a4','-V','fontsize=10pt',
 '-V','colorlinks=true','-V','fontfamily:newtxtext'],input='\n\n\\clearpage\n\n'.join(pages),text=True,check=True)
