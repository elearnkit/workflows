# Dependency policy

For a new repository, copy one [template](../templates/dependabot) to
`.github/dependabot.yml`. Each language template includes GitHub Actions. Merge entries
for multiple ecosystems and adjust directories for additional manifests and lockfiles.

| Package manager | Template |
| --- | --- |
| Maven | [maven](../templates/dependabot/maven.yml) |
| npm | [npm](../templates/dependabot/npm.yml) |
| pip | [pip](../templates/dependabot/pip.yml) |
| NuGet | [nuget](../templates/dependabot/nuget.yml) |
| Composer | [composer](../templates/dependabot/composer.yml) |
| Go modules | [gomod](../templates/dependabot/gomod.yml) |
| Cargo | [cargo](../templates/dependabot/cargo.yml) |
| Actions only | [github-actions](../templates/dependabot/github-actions.yml) |

Schedule version updates weekly. Keep security updates enabled independently. Group
related minor and patch updates and review major upgrades separately. Split broad groups
as the dependency list grows. Existing projects may need a toolchain group to maintain
a compatible pair of packages.

Require passing CI before merge. Keep Actions, publishing tools, and major upgrades under
manual review. For other changes, explicitly select eligible dependencies before enabling
auto-merge. Never let automation supply its own required approval.
