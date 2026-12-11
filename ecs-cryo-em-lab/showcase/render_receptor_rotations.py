"""Render rotations of verified deposited structures, not molecular dynamics."""
from pathlib import Path
import os,json,hashlib,subprocess
from pymol import cmd
from PIL import Image,ImageDraw,ImageFont
P=Path(os.environ['GITHUB_WORKSPACE'])/'ecs-cryo-em-lab/showcase'
entries=json.loads((P/'receptor-manifest.json').read_text())
for e in entries:
    name=e['protein']; pdb=e['pdb']; path=P/(pdb+'.cif')
    assert hashlib.sha256(path.read_bytes()).hexdigest()==e['sha256']
    cmd.reinitialize()
    cmd.load(str(path),'receptor')
    assert cmd.count_atoms('polymer.protein')==e['protein_atoms']
    cmd.hide('everything')
    cmd.show('cartoon','polymer.protein')
    cmd.set_color('cyan_m',[.31,.84,.82])
    cmd.set_color('gold_m',[1,.72,.34])
    cmd.color('cyan_m','polymer.protein')
    cmd.show('sticks','organic')
    cmd.color('gold_m','organic and elem C')
    cmd.color('red','organic and elem O')
    cmd.color('blue','organic and elem N')
    cmd.set_color('navy_m',[9/255,17/255,30/255])
    cmd.bg_color('navy_m')
    cmd.set('ray_opaque_background',1)
    cmd.set('antialias',1)
    cmd.set('ray_shadow',0)
    cmd.orient('polymer.protein')
    cmd.zoom('polymer.protein',buffer=6)
    view=cmd.get_view()
    base=Image.new('RGB',(1920,1080),(9,17,30))
    d=ImageDraw.Draw(base)
    def font(n):
        return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
    d.text((70,65),'MOLITOR / RESEARCH',font=font(26),fill='#83dce8')
    d.text((70,145),name,font=font(80),fill='#eff7ff')
    d.text((70,248),'PDB '+pdb,font=font(32),fill='#bed3e5')
    d.text((70,310),'X-ray structure',font=font(24),fill='#bed3e5')
    d.text((70,1010),'Deposited construct | Camera rotation, not molecular dynamics',font=font(24),fill='#bed3e5')
    out=P/(name+'_rotation.mp4')
    temp=P/(name+'_frame.png')
    enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(out)],stdin=subprocess.PIPE)
    try:
        for i in range(360):
            cmd.set_view(view)
            cmd.turn('y',float(i))
            cmd.png(str(temp),width=1280,height=900,ray=1)
            im=base.copy()
            with Image.open(temp) as frame:
                im.paste(frame.convert('RGB'),(560,70))
            enc.stdin.write(im.tobytes())
        enc.stdin.close()
        assert enc.wait()==0
    finally:
        if enc.poll() is None:
            enc.kill();enc.wait()
        temp.unlink(missing_ok=True)
    subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(out),'-f','null','-'],check=True)
    s=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_frames,duration','-of','json',str(out)]))['streams'][0]
    assert (s['codec_name'],s['width'],s['height'],s['r_frame_rate'],int(s['nb_frames']),float(s['duration']))==('h264',1920,1080,'30/1',360,12.0)
    print(name,s,flush=True)
