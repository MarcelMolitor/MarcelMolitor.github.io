# MOLITOR BIO-001 | Receptor sequence comparison

Author and project maintainer: Marcel Molitor / MOLITOR Research

**Status:** analysis protocol and software available; biological results not yet confirmed.

## Question
How similar are the reviewed human canonical protein sequences of CB1 (P21554), CB2 (P34972) and GPR55 (Q9Y2T6) under a specified global alignment scoring scheme?

## Reproduce
From the repository root, using Python 3:
```sh
python -m unittest discover -s ecs-bioinformatik -p 'test_bio001.py' -v
python ecs-bioinformatik/bio001.py --fetch --cache bio001-input > results.json
python ecs-bioinformatik/bio001.py --cache bio001-input > repeated-results.json
```

Source: https://www.uniprot.org/ ; confirm organism, canonical isoform and reviewed status against the source records. Preserve FASTA files, SHA-256 hashes, retrieval date, code commit and Python version. The GitHub Actions workflow is available at [BIO-001](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/workflows/ecs-bio001.yml); successful execution has not yet been confirmed.

## Methods and limitations
Global Needleman–Wunsch alignment, match +1, mismatch -1, linear gap -2, deterministic diagonal/up/left tie resolution. Identity denominator includes all alignment columns, including gaps. This is a descriptive sequence comparison, not a significance test, phylogenetic inference, structural alignment, ligand-binding prediction or demonstration of receptor function. Compare alternative scoring schemes and transmembrane regions in subsequent analyses. Do not interpret GPR55 as an established third classical cannabinoid receptor.

## Deutsch
Ziel ist ein nachvollziehbarer Vergleich der menschlichen Rezeptorsequenzen von CB1, CB2 und GPR55. Das Verfahren und die Testdateien sind verfügbar. Biologische Ergebnisse werden erst nach erfolgreichem Datenabruf, Prüfung der Originalsequenzen und dokumentiertem Analyselauf berichtet. Sequenzähnlichkeit allein belegt weder funktionelle Gleichheit noch Ligandenbindung oder klinischen Nutzen.
