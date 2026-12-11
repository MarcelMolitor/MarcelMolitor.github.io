import csv,sys,json,hashlib,tarfile,gzip,re
from collections import defaultdict
manifest,archive,gb=sys.argv[1:]
groups={'WT':'SRX23155795','KO':'SRX23155796'}
out={}
rows=list(csv.DictReader(open(manifest),delimiter='\t'))
for label,e in groups.items():
 a=[r for r in rows if r['experiment_accession']==e]
 assert len(a)==4 and all(r['library_layout']=='PAIRED' for r in a)
 out[label]={'runs':sorted(r['run_accession'] for r in a),'biosamples':sorted(set(r['sample_accession'] for r in a)),'read_count':sum(int(r['read_count']) for r in a),'paired_fastq_bytes':sum(sum(map(int,r['fastq_bytes'].split(';'))) for r in a),'second_fastq_bytes':sum(int(r['fastq_bytes'].split(';')[1]) for r in a)}
with tarfile.open(archive) as t:
 for label,p in [('WT','GSM8011198_WT_Microglia'),('KO','GSM8011199_CB2RKO_Microglia')]:
  hits=[l for l in gzip.decompress(t.extractfile(p+'_features.tsv.gz').read()).decode().splitlines() if l.split('\t')[1]=='Cnr2']
  assert hits==['ENSMUSG00000062585\tCnr2\tGene Expression'];out[label]['feature']=hits[0]
s=open(gb).read();v=re.search(r'^VERSION\s+(\S+)',s,re.M).group(1);cds=re.search(r'^     CDS\s+(\d+)\.\.(\d+)',s,re.M)
assert v=='NM_009924.5'
print(json.dumps({'pools':out,'reference':{'accession':v,'cds_1based':[int(cds[1]),int(cds[2])]},'manifest_sha256':hashlib.sha256(open(manifest,'rb').read()).hexdigest(),'reference_sha256':hashlib.sha256(open(gb,'rb').read()).hexdigest()},indent=2))
