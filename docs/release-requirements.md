# Release requirements

1. Confirm the release version, tag, source commit, supported runtimes and green checks.
2. Build once. Generate CycloneDX JSON from resolved production dependencies, including
   license information where available. Prefer `<project>-<version>.cdx.json` for new
   packages. Preserve established asset names for existing consumers.
3. Verify component identity and SHA-256 checksums. Generate build provenance and an
   SBOM attestation for the exact package destined for the registry. Fail the workflow
   on any error. Keep build tools out of the signing job.
4. Stage checksums and the SBOM before finalizing an immutable release. Use short-lived
   publishing identities where supported. Verify the public registry package against
   the checksum and check both attestations with GitHub CLI.
5. If a publish partially succeeds, inspect the registry and release assets before
   retrying. Resume the missing steps without mutating a published version.

For transfers, validate trusted publisher ownership, branch permissions, repository
URLs, release assets and documentation routing before the first release. Enable release
immutability only after testing the draft-to-published flow.
