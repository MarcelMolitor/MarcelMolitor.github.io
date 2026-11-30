from pathlib import Path
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
import numpy as np,csv,hashlib
ROOT=Path(__file__).parent
SPEC={'9TC7':('A','A1JU1'),'9TC8':('A','A1JU4'),'9TC9':('R','A1JU1'),'9GE2':('R','A1IKH'),'9GE3':('R','A1IKT'),'8ZX4':('R','A1D9E')}
rows=[]; provenance=[]
for pdb,(chain,lig) in SPEC.items():
 p=ROOT/f'{pdb} (1).cif'; d=MMCIF2Dict(str(p)); r='_struct_ref_seq.'; mapping={}
 for acc,ch,b,e,u,v in zip(*[d[r+k] for k in ['pdbx_db_accession','pdbx_strand_id','seq_align_beg','seq_align_end','db_align_beg','db_align_end']]):
  if acc=='Q9Y2T6' and ch==chain:
   b,e,u,v=map(int,(b,e,u,v)); assert e-b==v-u; mapping.update(zip(range(b,e+1),range(u,v+1)))
 s='_atom_site.'; protein={}; ligands={}
 for ch,seq,comp,atom,element,model,occ,alt,asym,x,y,z in zip(*[d[s+k] for k in ['auth_asym_id','label_seq_id','label_comp_id','label_atom_id','type_symbol','pdbx_PDB_model_num','occupancy','label_alt_id','label_asym_id','Cartn_x','Cartn_y','Cartn_z']]):
  if model!='1' or float(occ)<=0 or element.upper() in ('H','D'):continue
  xyz=np.array([float(x),float(y),float(z)])
  if comp==lig:ligands.setdefault(asym,[]).append((atom,xyz,alt))
  if ch==chain and seq.isdigit() and int(seq) in mapping:
   protein.setdefault((mapping[int(seq)],comp),[]).append((atom,xyz,alt))
 assert len(ligands)==1,(pdb,ligands.keys()); la=next(iter(ligands.values())); assert all(a[2] in ('.','?') for a in la),pdb
 assert all(a[2] in ('.','?') for aa in protein.values() for a in aa),pdb
 L=np.array([a[1] for a in la]);
 for (pos,comp),aa in sorted(protein.items()):
  dist=np.linalg.norm(np.array([a[1] for a in aa])[:,None,:]-L[None,:,:],axis=2); i,j=np.unravel_index(dist.argmin(),dist.shape); rows.append([pdb,lig,pos,comp,aa[i][0],la[j][0],float(dist[i,j])])
 provenance.append([pdb,chain,lig,next(iter(ligands)),len(protein),len(la),hashlib.sha256(p.read_bytes()).hexdigest()])
for name,header,data in [('gpr55_raw_distances.csv',['pdb','ligand','uniprot_position','residue','receptor_atom','ligand_atom','min_distance_A'],rows),('gpr55_raw_provenance.csv',['pdb','auth_chain','ligand','ligand_label_chain','residues','ligand_heavy_atoms','sha256'],provenance)]:
 with (ROOT/name).open('w',newline='') as f:w=csv.writer(f);w.writerow(header);w.writerows(data)
for p in SPEC:
 a=[r for r in rows if r[0]==p and r[2] in (98,253)]; print(p,a,'D',a[1][-1]-a[0][-1])
print('total',len(rows));print(provenance)
