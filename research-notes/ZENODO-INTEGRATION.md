# Zenodo integration (production)

The token is stored only as GitHub Actions secret ZENODO_API_TOKEN. Never put it in a repository file, browser JavaScript, URL or logs. API requests are restricted to HTTPS zenodo.org/api/ and redirects are not followed. No automatic external write on push or schedule.

## Audit
The Zenodo metadata audit runs on setup changes, daily and on manual dispatch. It authenticates and reads only the known record IDs from publications.json. Download the zenodo-metadata-audit artifact for titles, DOI, date, license, author ORCID, file checksums and statistics. A title mismatch requires manual association review; a successful response alone is not evidence that the DOI belongs to the intended report. Do not copy private drafts to the public site.

## Upload
Create a rights-reviewed candidate ZIP using build_publication_archive.py. Review each file and metadata, including AI disclosure, limitations and license. Put only public-safe material in the public repository. Compute SHA-256 of the ZIP. In Actions > Zenodo controlled deposit > Run workflow, choose draft, provide repository paths to ZIP and metadata JSON (metadata object with creators including ORCID, title, description, upload_type, version, access_right=open, license), and enter UPLOAD followed by a space and the full SHA-256. This creates a draft and checks the remote checksum. Do not repeat a failed upload blindly; check Zenodo for an existing draft first.

## Publication
Run preview for the exact deposit ID; download the result artifact and review the full draft in Zenodo, including all files, version, license and scientific claims. Only the owner should run publish with the exact approval string from preview. Any intervening draft change invalidates the approval. The workflow never publishes on schedule or push. A publication request is not counted as public until the public record is read back. If it is not immediately available, check the existing record; never create a duplicate.

## Website and ORCID
Review the public record and reconcile the corresponding registry entry, remove candidate_doi only after the association is established, set verified_on and verification_source, then run generate_publications.py and validate_publications.py. Commit the registry and generated outputs together. Verify the Pages deployment. ORCID writing requires its own authorized connection; the Zenodo token does not authorize ORCID. Do not claim automatic ORCID updates.

References: https://developers.zenodo.org/ (REST API, authentication, deposit, files, publish).

## Public metrics and ORCID audit
The daily `publication-metrics.yml` workflow reads only public Zenodo and ORCID endpoints, writes `publication-metrics.json`, and reports public DOI matches. It does not write to ORCID or Zenodo. DataCite handles authorized ORCID updates. Missing public DOI matches are not proof of missing private works. Only transient network failures, HTTP 429 or server errors may retain previously verified counters, marked stale with their original timestamp. Cache reuse requires an exact association fingerprint of registry ID, DOI, normalized title and expected ORCID; legacy snapshots without that fingerprint are refreshed before reuse. A record-ID, DOI, title or author mismatch requires association review and suppresses cached statistics; invalid counters and permanent read failures also suppress counters. The workflow reports failure. The bilingual catalog distinguishes fresh, cached, unavailable, invalid and association-review states. Offline Python and JavaScript tests cover these cases. The publication catalog loads the snapshot. GitHub token pushes may not trigger a branch-based Pages rebuild; if so, use a dedicated Pages deployment or manually rebuild until configured. No secrets are passed to this workflow.
