"""Audit Cnr2 alignments from a coordinate-sorted indexed mm10 BAM.
Requires pysam. Input must be a genome-wide alignment, not a targeted alignment.
Coordinates are annotation intervals, NOT experimentally confirmed deletion boundaries.
"""
import argparse
import collections
import json
from pathlib import Path
import pysam

CHROM = "chr4"
START, END = 135895394 - 1, 135920207
REGIONS = {"terminal_exon": (135916567 - 1, 135920207),
           "coding_sequence": (135916613 - 1, 135917653),
           "post_stop_utr": (135917657 - 1, 135920207),
           "upstream_exon_202": (135895394 - 1, 135895619),
           "upstream_exon_201": (135911818 - 1, 135911932)}

def overlap(blocks, interval):
    a, b = interval
    return sum(max(0, min(y,b)-max(x,a)) for x,y in blocks)

def audit(bam_path):
    counts = collections.Counter()
    regions = collections.Counter()
    molecules = {r:set() for r in REGIONS}
    with pysam.AlignmentFile(bam_path, "rb") as bam:
        if CHROM not in bam.references or bam.get_reference_length(CHROM) != 156508116:
            raise ValueError("Expected mm10 chr4 length; verify reference and provenance")
        if not bam.has_index():
            raise ValueError("Indexed BAM required")
        for read in bam.fetch(CHROM, START, END):
            counts["overlapping_records"] += 1
            if read.is_unmapped or read.is_secondary or read.is_supplementary or read.is_qcfail:
                counts["excluded_flags"] += 1
                continue
            counts["primary_records"] += 1
            if not read.has_tag("NH") or read.get_tag("NH") != 1 or read.mapping_quality < 30:
                counts["excluded_uncertain_mapping"] += 1
                continue
            counts["unique_high_mapq_records"] += 1
            blocks = read.get_blocks()
            tagged = read.has_tag("CB") and read.has_tag("UB")
            if tagged:
                counts["records_with_corrected_cell_and_umi"] += 1
            else:
                counts["records_without_corrected_cell_and_umi"] += 1
            if read.is_duplicate:
                counts["duplicate_flagged_records"] += 1
            for name, interval in REGIONS.items():
                if overlap(blocks, interval):
                    regions[name] += 1
                    if tagged:
                        molecules[name].add((read.get_tag("CB"), read.get_tag("UB")))
    return {"counts":dict(counts), "regions":{name:{"aligned_records":regions[name],
                "distinct_cb_ub_pairs":len(molecules[name])} for name in REGIONS},
            "intervals_0based_half_open":REGIONS,
            "limitations":["Region counts overlap and must not be added.",
              "CB/UB pairs are descriptive, not validated gene-assigned molecules.",
              "NH tag required; missing tags excluded rather than presumed unique.",
              "Reference length check alone does not establish exact annotation.",
              "No allele breakpoint, recipient origin or biological interaction inferred."]}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bam", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.write_text(json.dumps(audit(str(args.bam)), indent=2)+"\n", encoding="utf-8")

if __name__ == "__main__":
    main()
