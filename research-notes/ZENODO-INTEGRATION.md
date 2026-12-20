# Zenodo integration (production)

The token is stored only as GitHub Actions secret ZENODO_API_TOKEN. Never put it in a repository file, browser JavaScript, URL or logs. API requests are restricted to HTTPS zenodo.org/api/ and redirects are not followed. No automatic external write on push or schedule.

## Audit
The Zenodo metadata audit runs on setup changes, daily and on manual dispatch. It authenticates and reads only the known record IDs from publications.json. Download the zenodo-metadata-audit artifact for titles, DOI, date, license, author ORCID, file checksums and statistics. A title mismatch requires manual association review; a successful response alone is not evidence that the DOI belongs to the intended report. Do not copy private drafts to the public site.

## Upload
Create a rights-reviewed candidate ZIP using build_publication_archive.py. Review each file and metadata, including AI disclosure, limitations and license. Put only public-safe material in the public repository. Compute SHA-256 of the ZIP. In Actions > Zenodo controlled deposit > Run workflow, choose draft, provide repository paths to ZIP and metadata JSON (metadata object with creators including ORCID, title, description, upload_type, version, access_right=open, license), and enter UPLOAD followed by a space and the full SHA-256. This creates a draft and checks the remote checksum. Do not repeat a failed upload blindly; check Zenodo for an existing draft first.

## Publication
Run preview for the exact deposit ID; download the result artifact and review the full draft in Zenodo, including all files, version, license and scientific claims. Only the owner should run publish with the exact approval string from preview. Any intervening draft change invalidates the approval. The workflow never publishes on schedule or push. A publication request is not counted as public until the public record is read back. If it is not immediately available, check the existing record; never create a duplicate.

## Website-first publication and ORCID reconciliation

Owner-approved sequence (2026-12-20), implementing the existing publication protocol without relaxing any release or deposit gate:

1. Finish and document the scientific, reproducibility, privacy, rights and bilingual checks. Release the exact approved website version and publication register according to MOLITOR-WEB-2026-12-16; verify Pages and both language links. A website release does not authorize a Zenodo deposit.
2. Prepare the version-pinned archive and creator metadata for the corresponding public work. Use Marcel Molitor's ORCID `0009-0001-4573-3131` in the Zenodo creator field. Check the registry and existing Zenodo records/drafts for the same work and version before preparing a new deposit; use Zenodo versioning for an update to an existing work where appropriate. Preserve the existing owner-controlled draft, preview and publication approvals.
3. After the approved deposit is published, read the public record back and verify the version DOI, concept DOI where available, title, creator ORCID, license, filenames/checksums and version against the reviewed package. Reconcile only the corresponding registry entry, remove candidate_doi only after the association is established, set verified_on and verification_source, then run generate_publications.py and validate_publications.py. Verify the Pages deployment. Do not identify a reserved DOI or draft as a published record.
4. For approved Zenodo deposits with the correct creator ORCID, DataCite may add the work to ORCID through its authorized ORCID Auto-Update service. Confirm the service status in DataCite Profiles (https://profiles.datacite.org/) and do not infer that it is enabled merely because DataCite appears as the source of a previous ORCID entry. This integration is separate from GitHub profile authentication. Do not create a duplicate manual work; compare verified version and concept DOI identifiers to the public ORCID works before considering a separately approved manual correction. The Zenodo token cannot authorize ORCID writes.
5. The existing public metrics/ORCID audit independently checks the published association and DOI presence; distinguish an exact version match from a concept match, missing public match and unavailable data. Record observed status, date and source. Report ORCID propagation as pending until confirmed. The existing outreach agent uses the live, eligible version and canonical publication link per the standing publication policy; no new schedule or automatic external deposit.

Official documentation:
- https://help.zenodo.org/docs/deposit/describe-records/creators/
- https://help.zenodo.org/docs/deposit/describe-records/reserve-doi/
- https://support.datacite.org/docs/how-can-i-automatically-link-my-works-with-a-datacite-doi-to-my-orcid-id
- https://support.datacite.org/docs/orcid-auto-update-not-working

References: https://developers.zenodo.org/ (REST API, authentication, deposit, files, publish).

## Public metrics and ORCID audit
The daily `publication-metrics.yml` workflow reads only public Zenodo and ORCID endpoints, writes `publication-metrics.json`, and reports public DOI matches. It does not write to ORCID or Zenodo. DataCite handles authorized ORCID updates. Missing public DOI matches are not proof of missing private works. Only transient network failures, HTTP 429 or server errors may retain previously verified counters, marked stale with their original timestamp. Cache reuse requires an exact association fingerprint of registry ID, DOI, normalized title and expected ORCID; legacy snapshots without that fingerprint are refreshed before reuse. A record-ID, DOI, title or author mismatch requires association review and suppresses cached statistics; invalid counters and permanent read failures also suppress counters. The workflow reports failure. The bilingual catalog distinguishes fresh, cached, unavailable, invalid and association-review states. Offline Python and JavaScript tests cover these cases. The publication catalog loads the snapshot. GitHub token pushes may not trigger a branch-based Pages rebuild; if so, use a dedicated Pages deployment or manually rebuild until configured. No secrets are passed to this workflow.
