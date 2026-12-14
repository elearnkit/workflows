# Security baseline

New public repositories inherit the eLearnKit security configuration with CodeQL default
setup. For transfers with a custom CodeQL workflow, attach **eLearnKit Security Baseline**
manually and verify that advanced setup still runs. Check dependency graph, Dependabot
alerts and fixes, secret scanning, push protection, validity checks, and private reporting.

Start workflows with read permissions. Grant writes only to jobs that require them. Keep
registry access out of pull requests. Pin actions and reusable workflows to full commit
SHAs with a version comment. Review the publisher and changes before updating a pin.

Protect the default branch against deletion and force pushes. On code repositories,
require pull requests, resolved review conversations and the project's CI checks.
Verify the check names on a real pull request before requiring them. Test signed commits,
tag protections, and release automation together before enforcement. Document any
automation exception and keep its permissions limited to the target repository.

Use the affected repository's private vulnerability reporting form for security concerns.
