# MOLITOR Research · ECS Signaling Pathways / ECS Signalwege

**Dataset release date:** 2026-12-03  
**Creator:** Marcel Molitor · [ORCID 0009-0001-4573-3131](https://orcid.org/0009-0001-4573-3131)

[English atlas](https://marcelmolitor.github.io/ecs-signalwege/en.html) · [Deutscher Atlas](https://marcelmolitor.github.io/ecs-signalwege/) · [Research standards](https://marcelmolitor.github.io/research-notes/research-standards.html)

## Data files / Datendateien

| File | Purpose |
| --- | --- |
| [source-index.csv](source-index.csv) | Bilingual model–source mapping, UTF-8 CSV |
| [source-index-metadata.json](source-index-metadata.json) | Field definitions, counts, provenance and limitations |
| [model-catalog.json](model-catalog.json) | Bilingual model titles, ordered diagram labels, source URLs and direct links; 120 nodes per language |
| [check-source-index.py](check-source-index.py) | Offline consistency validation |
| [index.html](index.html) / [en.html](en.html) | German and English atlas source pages |

The 2026-12-03 mapping contains **24 models, 47 unique model–source associations and 39 unique source identifiers** (37 PMID, 1 PMC, 1 PDB). Different identifiers can represent the same underlying publication. The mapping is not a count of distinct studies.

## Reuse example

Python 3; no third-party packages or network access are required for the local analysis.

```python
import csv
from collections import Counter

with open("source-index.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

print("Models:", len({r["model_id"] for r in rows}))
print("Source identifiers:", len({(r["source_type"], r["source_id"]) for r in rows}))
print("Associations by category:", dict(Counter(r["category_en"] for r in rows)))
for row in rows:
    if row["model_id"] == "p2":
        print(row["source_type"], row["source_id"], row["source_url"])
```

Run from this directory:

```bash
python3 check-source-index.py
```

The check compares model IDs, titles, categories, reference links, visible source indexes and metadata with the CSV, and diagram labels with the JSON model catalog. It verifies structural consistency, not whether papers substantiate the models.

[Automated validation status](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/workflows/ecs-source-index-check.yml)

## Citation and scope

Suggested citation for this atlas mapping (web resource, no dedicated DOI assigned here):

Molitor, M. (2026). *ECS Signaling Pathways: bilingual model–source index*, version dated 3 December 2026. MOLITOR Research. https://marcelmolitor.github.io/ecs-signalwege/en.html#source-index

The separately published exploratory GPR55 structure dataset is [DOI 10.5281/zenodo.24772145](https://doi.org/10.5281/zenodo.24772145). Its DOI does **not** identify this atlas CSV.

The model diagrams are educational abstractions; source links support selected mechanisms, not necessarily every diagram step. Neither the mapping nor the automated validation constitutes an independent scientific review, clinical evidence or treatment recommendations. No new license is assigned by this README; consult repository and source-specific terms before redistribution.

## Deutsch: Nutzung und Grenzen

Eine CSV-Zeile steht für eine eindeutige Zuordnung eines Signalmodells zu einer Quellenkennung. Die Spalten enthalten Modell-ID, Titel und Kategorie auf Deutsch und Englisch, Quellentyp, Kennung und Direktlinks. Die JSON-Datei beschreibt Herkunft, Struktur und Limitationen.

Der lokale Python-Test und GitHub Actions kontrollieren die technische Übereinstimmung zwischen beiden Sprachversionen und den Datendateien. Sie bestätigen nicht die biologische oder klinische Gültigkeit der Modelle. Die Quellen wurden nicht erneut unabhängig bewertet.
