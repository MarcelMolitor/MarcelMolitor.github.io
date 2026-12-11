"""Extract individual Cnr2 locus alignments and raw R1 barcode/UMI evidence."""
import argparse
import importlib.util
import json
from pathlib import Path
import pysam

spec = importlib.util.spec_from_file_location("audit", Path(__file__).with_name("mol-ecs-002-cnr2-bam-audit.py"))
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bam")
    p.add_argument("r1")
    p.add_argument("--output", required=True)
    a = p.parse_args()
    evidence = []
    with pysam.AlignmentFile(a.bam, "rb") as bam:
        assert bam.get_reference_length(audit.CHROM) == 156508116 and bam.has_index()
        for r in bam.fetch(audit.CHROM, audit.START, audit.END):
            if r.is_unmapped or r.is_secondary or r.is_supplementary or r.is_qcfail:
                continue
            if not r.has_tag("NH") or r.get_tag("NH") != 1 or r.mapping_quality < 30:
                continue
            blocks = r.get_blocks()
            evidence.append({
                "spot":r.query_name, "chrom":r.reference_name,
                "start_0based":r.reference_start,"end_exclusive":r.reference_end,
                "reverse":r.is_reverse,"mapq":r.mapping_quality,"cigar":r.cigarstring,
                "blocks":blocks,"sequence":r.get_forward_sequence(),
                "tags":{t:r.get_tag(t) for t in ("NH","NM","AS","XS","MD") if r.has_tag(t)},
                "region_overlap_nt":{k:audit.overlap(blocks,v) for k,v in audit.REGIONS.items()}
            })
    wanted={r["spot"] for r in evidence}
    raw={}
    with pysam.FastxFile(a.r1) as reads:
        for record in reads:
            if record.name not in wanted:
                continue
            assert len(record.sequence)==28 and len(record.quality)==28
            assert record.name not in raw
            raw[record.name]={"raw_barcode":record.sequence[:16],"raw_umi":record.sequence[16:],
                              "barcode_quality":record.quality[:16],"umi_quality":record.quality[16:]}
    assert set(raw)==wanted, "Missing matching R1 spot"
    for r in evidence:
        r.update(raw[r["spot"]])
    Path(a.output).write_text(json.dumps({"records":evidence,"limitations":"Raw spot-linked R1 only; no corrected cell assignment, gene assignment or allele provenance. Coordinates are zero-based half-open."},indent=2)+"\n")

if __name__=="__main__":
    main()
