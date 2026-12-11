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
    # Map canonical UniProt residue 274 to observed coordinates via PDBe SIFTS.
    # Require an exact residue-level mapping, not a guessed chain or offset.
    ref_url='https://rest.uniprot.org/uniprotkb/Q9Y2T6.fasta'
    ref_raw=urllib.request.urlopen(ref_url,timeout=60).read()
    ref=''.join(ref_raw.decode().splitlines()[1:])
    assert ref[273]=='M', 'Reference position 274 is not methionine'
    mapping_url='https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/'+pdb.lower()
    mapping=json.load(urllib.request.urlopen(mapping_url,timeout=60))[pdb.lower()]['UniProt']['Q9Y2T6']['mappings']
    # Align observed C-alpha sequence to canonical sequence, constrained to SIFTS chains.
    from Bio.Align import PairwiseAligner
    from Bio.SeqUtils import seq1
    aligner=PairwiseAligner()
    aligner.mode='local'
    aligner.match_score=3
    aligner.mismatch_score=-3
    aligner.open_gap_score=-8
    aligner.extend_gap_score=-0.5
    candidates=set()
    for chain in sorted({m['chain_id'] for m in mapping}):
        atoms=cmd.get_model('polymer.protein and name CA and chain '+chain).atom
        if not atoms: continue
        observed=''.join(seq1(a.resn) for a in atoms)
        alignments=aligner.align(ref,observed)
        for i,al in enumerate(alignments):
            assert i<100, 'Too many optimal alignments'
            if al.score<300: continue
            for canonical,actual in zip(*al.aligned):
                if canonical[0]<=273<canonical[1]:
                    atom=atoms[int(actual[0])+273-int(canonical[0])]
                    if atom.resn=='MET':
                        candidates.add((chain,atom.resi))
                    else:
                        raise ValueError('Mapped residue is not MET')
    assert len(candidates)==1, f'{pdb}: ambiguous M274 candidates {candidates}'
    chain,resi=next(iter(candidates))
    receptor='chain '+chain+' and polymer.protein'
    sel=receptor+' and resi '+resi+' and resn MET'
    assert cmd.count_atoms(sel+' and name CA')==1
    print(pdb,'Q9Y2T6 M274 maps to',chain,resi,flush=True)
    cmd.hide('everything')
    cmd.show('cartoon','polymer.protein')
    cmd.set_color('navy_m',[9/255,17/255,30/255]);cmd.bg_color('navy_m')
    cmd.set_color('cyan_m',[.31,.84,.82]);cmd.set_color('gold_m',[1,.72,.34])
    cmd.color('gray70','polymer.protein');cmd.color('cyan_m',receptor)
    cmd.show('sticks',sel);cmd.color('gold_m',sel)
    cmd.show('spheres',sel+' and elem S');cmd.set('sphere_scale',.35)
    cmd.set('ray_opaque_background',1);cmd.set('antialias',2)
    cmd.orient(sel+' or (('+receptor+') within 12 of ('+sel+'))')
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
    manifest.append(dict(pdb=pdb,state=state,sha256=hashlib.sha256(raw).hexdigest(),selection=sel,uniprot='Q9Y2T6',canonical_position=274,author_chain=chain,author_residue=resi,reference_sha256=hashlib.sha256(ref_raw).hexdigest(),mapping_source=mapping_url,image=out.name))
(P/'gpr55-m274-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
