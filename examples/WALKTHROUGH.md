# ClaimQuorum walkthrough

Serialize the matching object or array from `scenario.json` as a JSON string for each `_json` input. Use separate test accounts where called for.

1. Open a case with the sample claim and rules. Replace the sample witness addresses with the accounts participating in the test.
2. Each witness calls `submit_source` with a unique declared source digest and an evidence array. Save the returned evidence digest.
3. After the submission deadline, call `classify_source` for each witness using its evidence digest.
4. Call `finalize_case` when the outcome is locked or the review window expires. The sample threshold and opposed notices can produce `DISPUTED`.
