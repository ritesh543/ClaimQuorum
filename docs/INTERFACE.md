# ClaimQuorum interface

Constructor takes zero arguments. IDs start at zero. JSON inputs and JSON views use strings. Deadlines use Unix seconds.

## Lifecycle

- A case fixes the claim, invited witness addresses, threshold and submission and review windows. Each witness can submit one dossier.
- Repeated source digests or identical evidence arrays are rejected within a case. Source digests are witness attestations. Validators evaluate the submitted text.
- Each review has a support, refute or unknown verdict and a citation. The case is disputed when both sides independently reach threshold.
- Before review expiry, finalization requires an outcome that outstanding submitted sources can no longer change. At expiry, remaining unreviewed sources are recorded without a vote.

## Public methods

- `open_case(reference, claim, rules_json)` — transaction
- `submit_source(case_id, source_digest, evidence_json)` — transaction
- `classify_source(case_id, witness, evidence_hash)` — transaction
- `finalize_case(case_id)` — transaction
- `counts()` — read
- `get_case(case_id)` — read
- `get_source(case_id, witness)` — read
