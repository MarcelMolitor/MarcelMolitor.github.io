# GPR55 reproduction dependency audit

The verified 18-file review archive is not a standalone reproduction package. Inspection of the donor-cluster, prospective, chemistry, rarefaction and pathway workflows identifies additional required inputs.

Source commit: 81b22bcc154f6a78fa0150ea8b4b9c8f948d206c.

## Required local inputs missing from the review ZIP
- ecs-hypothesen/gse204702-prospective-selection.json (Git blob 3726eb59628711f7ea70df0c0198ae7501f44502)
- ecs-hypothesen/gse204702-reader-verification.json (Git blob 3864ffe40b3571d3e1cd8f03f77b6af48b019b83)
- ecs-hypothesen/gse204702-chemistry-followup-selection.json (Git blob 4791e82899d3163159277ac4ecd8ec74956abcbb)
- ecs-hypothesen/gse204702-chemistry-reader-results.json (Git blob 05b265c50e84f70cce6ac7801019c066df2af3dc)
- ecs-hypothesen/gse204702-technical-metadata-results.json (Git blob 3684217e54238d842cc18dbb7b576513b060de22)

## Additional workflows absent from the review ZIP
- .github/workflows/ecs-gse204702-prospective-analysis.yml
- .github/workflows/ecs-gse204702-chemistry-analysis.yml
- .github/workflows/ecs-gse204702-rarefaction.yml
- .github/workflows/ecs-gse204702-pathway-panel.yml

## Environment and external dependencies
Python 3.12; h5py 3.13.0; numpy 2.2.6; scipy 1.15.3. Git, curl and network access. The workflow retrieves the original author repository jtuddenham/single-cell-microglia-v2 at commit d54e6fc33141b57896f000b7f7202cf540753f63, verifies two annotation CSV checksums, and downloads public GEO H5 matrices with recorded checksums and barcode ordering. Do not redistribute third-party raw files by default. Dependencies and metadata require license and privacy review before inclusion in Zenodo. This is a static dependency audit, not a clean-room rerun. Future release should contain the additional approved dependencies or documented retrieval instructions, and be validated from a clean checkout.
