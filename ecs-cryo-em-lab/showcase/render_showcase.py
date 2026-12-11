"""Reproduce the MOLITOR THC/CBD showcase from pinned computed conformers."""
from pathlib import Path
import hashlib, numpy as np, subprocess
from PIL import Image,ImageDraw,ImageFont
from rdkit import Chem
from rdkit.Chem import AllChem,rdMolDescriptors
P=Path(__file__).resolve().parent
W,H=1920,1080; FPS=30
specs=[
('THC','CCCCCC1=CC(=C2[C@@H]3C=C(CC[C@H]3C(OC2=C1)(C)C)C)O','CYQFCXCEBYINGO-IAGOWNOFSA-N','a133da914ae3c155c9d8e95554cf7b98d767554c17afc450a36cf713ca55a424'),
('CBD','CCCCCC1=CC(=C(C(=C1)O)[C@@H]2C=C(CC[C@H]2C(=C)C)C)O','QHMBSVQNZZTUGM-ZWKOTPCHSA-N','ed9027f94f5618b918ad8c0ebf8d65af1a072ab2623190ba6e4f8200245f4498')]
models={}
for name,smiles,key,sha in specs:
 m=Chem.AddHs(Chem.MolFromSmiles(smiles)); p=AllChem.ETKDGv3();p.randomSeed=20261211
 assert AllChem.EmbedMolecule(m,p)==0
 assert AllChem.MMFFOptimizeMolecule(m,maxIters=1000)==0
 block=Chem.MolToMolBlock(m)
 assert hashlib.sha256(block.encode()).hexdigest()==sha, 'Original conformer checksum mismatch: '+name
 (P/(name+'_conformer.mol')).write_text(block,encoding='utf-8')
 m=Chem.MolFromMolBlock(block,removeHs=False)
 assert Chem.MolToInchiKey(Chem.RemoveHs(m))==key and rdMolDescriptors.CalcMolFormula(m)=='C21H30O2'
 xyz=m.GetConformer().GetPositions();xyz-=xyz.mean(0);_,_,v=np.linalg.svd(xyz);v[-1]*=np.linalg.det(v);xyz=xyz@v.T
 models[name]=(xyz,[a.GetSymbol() for a in m.GetAtoms()],[(b.GetBeginAtomIdx(),b.GetEndAtomIdx()) for b in m.GetBonds()])
colors={'C':(65,174,197),'O':(240,91,100),'H':(220,232,245)}
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def F(n,b=False):return ImageFont.truetype(bold if b else font,n)
Y,X=np.mgrid[0:H,0:W];g=np.exp(-((X-960)/870)**2-((Y-540)/570)**2);bg=Image.fromarray(np.stack([9+12*g,17+30*g,30+42*g],-1).astype('uint8'))
tiles={}
for scale in [1,.68]:
 for elem,r in [('C',29),('O',32),('H',13)]:
  r=round(r*scale); yy,xx=np.mgrid[-r:r+1,-r:r+1]/r;rr=xx*xx+yy*yy;zz=np.sqrt(np.maximum(0,1-rr));light=np.clip(-.4*xx-.5*yy+.76*zz,0,1);spec=np.maximum(0,-.25*xx-.3*yy+.92*zz)**22;rgb=np.clip(np.array(colors[elem])[None,None,:]*(.28+.72*light[:,:,None])+spec[:,:,None]*90,0,255).astype('uint8');tile=Image.fromarray(np.dstack([rgb,(rr<=1).astype('uint8')*255]));tiles[scale,elem]=(r,tile)
def molecule(im,name,theta,cx,cy,scale):
 xyz,atoms,bonds=models[name];c,s=np.cos(theta),np.sin(theta);q=xyz@np.array([[c,0,s],[0,1,0],[-s,0,c]])@np.array([[1,0,0],[0,.94,.342],[0,-.342,.94]]);xy=q[:,:2]*(92*scale);xy[:,0]+=cx;xy[:,1]=cy-xy[:,1];d=ImageDraw.Draw(im)
 objects=[(q[i,2],0,i) for i in range(len(atoms))]+[((q[i,2]+q[j,2])/2,1,(i,j)) for i,j in bonds]
 for z,kind,k in sorted(objects):
  if kind:
   i,j=k;d.line([tuple(xy[i]),tuple(xy[j])],fill=(36,60,78),width=round(17*scale));d.line([tuple(xy[i]),tuple(xy[j])],fill=(116,151,167),width=round(10*scale))
  else:
   x,y=xy[k];r,tile=tiles[scale,atoms[k]];im.paste(tile,(round(x-r),round(y-r)),tile)
base=[]
for phase in range(3):
 im=bg.copy();d=ImageDraw.Draw(im);d.text((74,65),'MOLITOR  /  RESEARCH',font=F(27,True),fill='#83dce8');d.text((74,1011),'ECS CRYO-EM LAB  ·  Computed conformers, not experimental structures or molecular dynamics',font=F(22),fill='#a5bacd')
 if phase<2:
  name=['Δ9-THC','CBD'][phase];d.text((74,140),name,font=F(76,True),fill='#f0f7ff');d.text((76,242),'C₂₁H₃₀O₂',font=F(39),fill='#bed3e5');d.text((76,310),'PubChem CID '+['16078','644019'][phase],font=F(25),fill='#bed3e5');d.text((76,350),'Computed 3D conformer',font=F(25),fill='#bed3e5')
 else:
  d.text((960,140),'Same formula. Different structure.',font=F(52,True),fill='#f0f7ff',anchor='mt');d.text((960,215),'C₂₁H₃₀O₂',font=F(33),fill='#bed3e5',anchor='mt');d.line((960,300,960,850),fill='#45617e',width=2);d.text((480,860),'Δ9-THC  ·  CID 16078',font=F(34,True),fill='#f0f7ff',anchor='mt');d.text((1440,860),'CBD  ·  CID 644019',font=F(34,True),fill='#f0f7ff',anchor='mt')
 for i,(e,label) in enumerate([('C','Carbon'),('O','Oxygen'),('H','Hydrogen')]):
  x=76+i*160;y=953;d.ellipse((x,y,x+18,y+18),fill=colors[e]);d.text((x+28,y-4),label,font=F(23),fill='#dce8f2')
 base.append(im)
out=P/'MOLITOR_THC_CBD_showcase.mp4'
cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(out)]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for i in range(450):
 phase=i//150;t=(i%150)/150;theta=.35+2*np.pi*t;im=base[phase].copy()
 if phase<2:molecule(im,['THC','CBD'][phase],theta,1220,570,1)
 else:
  molecule(im,'THC',theta,480,555,.68);molecule(im,'CBD',theta,1440,555,.68)
 if i==315:im.save(P/'MOLITOR_THC_CBD_preview.png')
 p.stdin.write(im.tobytes())
p.stdin.close();assert p.wait()==0
subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(out),'-f','null','-'],check=True)
import json
s=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_frames,duration','-of','json',str(out)]))['streams'][0]
assert (s['codec_name'],s['width'],s['height'],s['r_frame_rate'],int(s['nb_frames']),float(s['duration']))==('h264',1920,1080,'30/1',450,15.0)
print(s)
