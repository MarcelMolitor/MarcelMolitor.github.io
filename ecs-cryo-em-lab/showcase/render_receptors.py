"""Render deposited CB1/CB2 structures using PyMOL; no predicted binding poses."""
from pathlib import Path
import urllib.request, hashlib, json
from pymol import cmd
from PIL import Image, ImageDraw, ImageFont
import os
P=Path(os.environ['GITHUB_WORKSPACE']) / 'ecs-cryo-em-lab' / 'showcase' if 'GITHUB_WORKSPACE' in os.environ else Path.cwd() / 'ecs-cryo-em-lab' / 'showcase'
P.mkdir(parents=True, exist_ok=True)
manifest=[]
for name,pdb in [('CB1','5TGZ'),('CB2','5ZTY')]:
    source='https://files.rcsb.org/download/'+pdb+'.cif'
    raw=urllib.request.urlopen(source,timeout=60).read()
    assert raw.startswith(('data_'+pdb).encode()), 'Unexpected structure identity'
    path=P/(pdb+'.cif')
    path.write_bytes(raw)
    cmd.reinitialize()
    cmd.load(str(path),'receptor')
    assert cmd.count_atoms('polymer.protein')>1000
    cmd.hide('everything')
    cmd.show('cartoon','polymer.protein')
    cmd.set_color('molitor_cyan',[0.31,0.84,0.82])
    cmd.set_color('molitor_gold',[1.0,0.72,0.34])
    cmd.color('molitor_cyan','polymer.protein')
    cmd.show('sticks','organic')
    cmd.color('molitor_gold','organic and elem C')
    cmd.color('red','organic and elem O')
    cmd.color('blue','organic and elem N')
    cmd.bg_color('white')
    cmd.set_color('molitor_bg',[0.035,0.067,0.118])
    cmd.bg_color('molitor_bg')
    cmd.set('ray_opaque_background',1)
    cmd.set('antialias',2)
    cmd.set('ambient',0.28)
    cmd.set('specular',0.4)
    cmd.set('ray_shadow',1)
    cmd.orient('polymer.protein')
    cmd.zoom('polymer.protein',buffer=4)
    temp=P/(name+'_raw.png')
    cmd.png(str(temp),width=1600,height=1000,ray=1)
    im=Image.new('RGB',(1920,1080),(9,17,30))
    im.paste(Image.open(temp).convert('RGB'),(310,40))
    d=ImageDraw.Draw(im)
    def font(n,b=False):
        return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
    d.text((70,65),'MOLITOR / RESEARCH',font=font(26,True),fill='#83dce8')
    d.text((70,145),name,font=font(80,True),fill='#eff7ff')
    d.text((70,248),'PDB '+pdb,font=font(32),fill='#bed3e5')
    d.text((70,310),'X-ray structure',font=font(24),fill='#bed3e5')
    d.text((70,1010),'Deposited protein construct and organic molecules | Not a THC/CBD binding pose',font=font(24),fill='#bed3e5')
    out=P/(name+'_MOLITOR.png')
    im.save(out)
    assert Image.open(out).size==(1920,1080)
    temp.unlink()
    manifest.append(dict(protein=name,pdb=pdb,source=source,sha256=hashlib.sha256(raw).hexdigest(),image=out.name,protein_atoms=cmd.count_atoms('polymer.protein'),representation='Deposited protein construct; organic molecules shown as sticks; no docking or alignment'))
(P/'receptor-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
