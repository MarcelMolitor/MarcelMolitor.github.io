# MOLITOR Research — publication protocol

For every new research result, use a stable research ID, document the source accession/DOI, organism, study design, biological replicate unit, exact code and parameters, outputs, limitations, and AI assistance. Distinguish exploratory, computationally reproduced, independently replicated and peer-reviewed results. Never infer biological validation from successful software tests.

## Website-first workflow
1. Inspect latest main and existing work; avoid overwriting concurrent changes.
2. Run reproducible analysis and relevant tests. Record failures and negative results.
3. For public-ready material, create or update an accessible research report with English and German summaries; label evidence status and link source, code and exact revision. Preserve existing URLs and independently managed atlases.
4. Add its entry to publications.json and link the report from the relevant website research overview. For significant public outputs, add links to both homepage publication sections. Include canonical, language, and sitemap metadata for indexable new pages.
5. For archival candidates, create immutable release snapshot, input/output manifest and SHA-256 checksums, citation metadata and license review. Apply CC BY 4.0 only to original research content with confirmed rights; separate code licensing and third-party data terms.
6. Verify Zenodo title, creators, files, version, DOI and license against the actual record before asserting publication or DOI assignment. Keep unverified identifiers labeled as candidates. Never silently assign a DOI to another work. Deposits require author approval and authorized access.
7. Confirm ORCID work metadata against the verified record and request authorization if needed. No invented ORCID entries.
8. Check GitHub Actions and Pages deployment; report live HTTP verification separately. Communicate only supported claims, using report links and review status; social drafts follow AGENTS.md.

Each agent run should report actual changed files, commit/PR, tests, deployment status, DOI/ORCID verification and blockers. If no changes are justified, report why. Do not generate duplicate releases or unverified scientific claims.

Update both catalog pages and citation exports with the registry. For archive candidates run `python3 research-notes/build_publication_archive.py --ref COMMIT --version VERSION --id ID --manifest reviewed-files.json --output candidate.zip`. Manifest is a JSON array with path, license, rights_reviewed fields. Apply CC BY 4.0 only after rights review; code and third-party data require separate review. No external deposit without approval.
