"""Render GPR55 M274 in deposited structures; no inferred contacts."""
from pathlib import Path
import os,json,hashlib,urllib.request
from pymol import cmd
from PIL import Image,ImageDraw,ImageFont
P=Path(os.environ['GITHUB_WORKSPACE'])/'ecs-cryo-em-lab/showcase'
manifest=[]
for pdb,state in [('9TC7','Inactive'),('9TC9','Active N171Q mutant / G13')]:
    raw=urllib.request.urlopen('https://files.rcsb.org/download/'+pdb+'.cif',timeout=60).read()
    assert raw.startswith(('data_'+pdb).encode())
    path=P/(pdb+'.cif');path.write_bytes(raw)
    cmd.reinitialize();cmd.load(str(path),'structure')
    # Require unique methionine at author residue 274 on receptor chain A.
    sel='chain A and resi 274 and resn MET and polymer.protein'
    assert cmd.count_atoms(sel+' and name CA')==1, 'M274 mapping ambiguous or missing'
    cmd.hide('everything')
    cmd.show('cartoon','polymer.protein')
    cmd.set_color('navy_m',[9/255,17/255,30/255]);cmd.bg_color('navy_m')
    cmd.set_color('cyan_m',[.31,.84,.82]);cmd.set_color('gold_m',[1,.72,.34])
    cmd.color('gray70','polymer.protein');cmd.color('cyan_m','chain A and polymer.protein')
    cmd.show('sticks',sel);cmd.color('gold_m',sel)
    cmd.show('spheres',sel+' and elem S');cmd.set('sphere_scale',.35)
    cmd.set('ray_opaque_background',1);cmd.set('antialias',2)
    cmd.orient(sel+' or (chain A and polymer.protein within 12 of ('+sel+'))')
    cmd.zoom(sel,buffer=14)
    temp=P/(pdb+'_raw.png');cmd.png(str(temp),width=1280,height=900,ray=1)
    im=Image.new('RGB',(1920,1080),(9,17,30));im.paste(Image.open(temp).convert('RGB'),(560,70));temp.unlink()
    d=ImageDraw.Draw(im)
    def f(n):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
    d.text((70,65),'MOLITOR / RESEARCH',font=f(26),fill='#83dce8')
    d.text((70,145),'GPR55',font=f(76),fill='#eff7ff')
    d.text((70,245),pdb,font=f(38),fill='#bed3e5')
    d.text((70,310),state,font=f(24),fill='#bed3e5')
    d.text((70,390),'M274 / Methionine',font=f(34),fill='#ffb857')
    d.text((70,1010),'Deposited structure | Residue highlight only | No quantitative alignment or contact inference',font=f(23),fill='#bed3e5')
    out=P/('GPR55_'+pdb+'_M274.png');im.save(out)
    manifest.append(dict(pdb=pdb,state=state,sha256=hashlib.sha256(raw).hexdigest(),selection=sel,image=out.name))
(P/'gpr55-m274-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
