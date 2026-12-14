# eLearnKit workflows

Shared GitHub Actions for public eLearnKit libraries. Build and test in the library
repository. These workflows check the package, generate attestations, and leave
publishing to the caller.

## Review pull requests

Replace each `COMMIT_SHA` below with a reviewed 40-character commit from this repository.
Use Dependabot to propose updates.

```yaml
on: pull_request
permissions:
  contents: read
jobs:
  dependencies:
    uses: elearnkit/workflows/.github/workflows/dependency-review.yml@COMMIT_SHA
```

The dependency review checks newly introduced dependencies at high severity and above.
For advanced CodeQL setup, call [codeql.yml](.github/workflows/codeql.yml) once per
language with `language`, `security-events: write`, `contents: read`, and `actions: read`.
It supports languages with build mode `none`. Keep custom builds in the caller.
Use either advanced or default CodeQL setup for a given repository.

## Validate and attest a package

Upload a single artifact called `release-input` from the current run, with files at its root:

- Exactly one nonempty package ending in .jar, .tgz, .whl, .nupkg, .zip, .tar.gz, or .crate.
- One CycloneDX JSON file ending in .cdx.json or -cyclonedx.json.
- Optionally a companion -cyclonedx.xml file.

Use simple filenames starting with a letter or digit. Do not include source or Javadoc JARs.
Pass the expected component name and version from the package manifest or release tag.
The validator checks the envelope, component identity, and component entries for CycloneDX
1.4 through 1.7. A library with no shipped dependencies may have an empty components array.
Run full schema validation in the generator when supported.

```yaml
jobs:
  # A preceding job named package uploads release-input and outputs version.
  attest:
    needs: package
    permissions:
      contents: read
      id-token: write
      attestations: write
    uses: elearnkit/workflows/.github/workflows/attest-release.yml@COMMIT_SHA
    with:
      component: example
      version: ${{ needs.package.outputs.version }}
```

Call the attestation workflow from a trusted release or manual dispatch only. It calls
[sbom-validate.yml](.github/workflows/sbom-validate.yml) and attests the checked package.
For a build without signing, call the validator directly with read access. Neither workflow
checks out caller code or needs registry credentials.

Both return `manifest`, a base64-encoded checksum file. In a dependent job, download the
same artifact, set `MANIFEST` from `${{ needs.attest.outputs.manifest }}` through step
`env`, and run these commands inside the artifact directory before publishing:

```sh
printf '%s' "$MANIFEST" | base64 --decode > SHA256SUMS
sha256sum --check --strict SHA256SUMS
```

Publish only the named files you verified. See the [release requirements](docs/release-requirements.md).

## Maintenance

- [Security baseline](docs/security-baseline.md)
- [Dependency policy and templates](docs/dependency-policy.md)
- Run `actionlint` and `python3 tests/check.py` with PyYAML, Bash, jq and GNU coreutils.
  [Release workflow tests](.github/workflows/release-checks.yml) exercise a synthetic
  package without publishing or signing it.
