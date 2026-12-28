# Release Notes

## Latest Changes

### Internal

* 🔒 Generate attestations for PyPI releases. PR [#405](https://github.com/fastapilabs/fastapi-cloud-cli/pull/405) by [@tiangolo](https://github.com/tiangolo).

## 0.29.3 (2026-12-17)

### Features

* ✨ Add a FastAPI Cloud skill for AI agents. PR [#402](https://github.com/fastapilabs/fastapi-cloud-cli/pull/402) by [@tiangolo](https://github.com/tiangolo).

### Internal

* 🔨 Get rid of `pull_request_target` trigger in GH workflows. PR [#398](https://github.com/fastapilabs/fastapi-cloud-cli/pull/398) by [@YuriiMotov](https://github.com/YuriiMotov).

## 0.29.2 (2026-12-11)

### Refactors

* ♻️ Log in through the standard device grant routes. PR [#400](https://github.com/fastapilabs/fastapi-cloud-cli/pull/400) by [@patrick91](https://github.com/patrick91).
* 🔥 Stop expiring logins locally. PR [#399](https://github.com/fastapilabs/fastapi-cloud-cli/pull/399) by [@patrick91](https://github.com/patrick91).

## 0.29.1 (2026-12-08)

### Features

* ✨ Support the scaling-from-zero deployment status. PR [#396](https://github.com/fastapilabs/fastapi-cloud-cli/pull/396) by [@DoctorJohn](https://github.com/DoctorJohn).

### Internal

* 🔧 Publish coverage reports with Artifact Viewer. PR [#395](https://github.com/fastapilabs/fastapi-cloud-cli/pull/395) by [@tiangolo](https://github.com/tiangolo).

## 0.29.0 (2026-12-04)

### Features

* ✨ Revoke the previous login when logging in again. PR [#393](https://github.com/fastapilabs/fastapi-cloud-cli/pull/393) by [@patrick91](https://github.com/patrick91).
* ✨ Support the scaled-to-zero deployment status. PR [#392](https://github.com/fastapilabs/fastapi-cloud-cli/pull/392) by [@DoctorJohn](https://github.com/DoctorJohn).

### Internal

* ⬆ Bump sentry-sdk from 2.73.0 to 3.0.1. PR [#390](https://github.com/fastapilabs/fastapi-cloud-cli/pull/390) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump the python-packages group across 1 directory with 6 updates. PR [#389](https://github.com/fastapilabs/fastapi-cloud-cli/pull/389) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump typer from 0.27.3 to 0.29.2. PR [#391](https://github.com/fastapilabs/fastapi-cloud-cli/pull/391) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump the github-actions group with 2 updates. PR [#388](https://github.com/fastapilabs/fastapi-cloud-cli/pull/388) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump pre-commit hooks. PR [#387](https://github.com/fastapilabs/fastapi-cloud-cli/pull/387) by [@pr-submit[bot]](https://github.com/apps/pr-submit).
* 🔒️ Generate GH actions workflow lockfile and bump Zizmor. PR [#386](https://github.com/fastapilabs/fastapi-cloud-cli/pull/386) by [@YuriiMotov](https://github.com/YuriiMotov).

## 0.28.1 (2026-11-26)

### Breaking Changes

* 💥 Drop Python 3.10 support. PR [#383](https://github.com/fastapilabs/fastapi-cloud-cli/pull/383) by [@tiangolo](https://github.com/tiangolo).

### Internal

* 👷 Limit the full test matrix to Python 3.15. PR [#384](https://github.com/fastapilabs/fastapi-cloud-cli/pull/384) by [@tiangolo](https://github.com/tiangolo).

## 0.28.0 (2026-11-11)

### Features

* ✨ Revoke logins on logout and stop reading tokens locally. PR [#381](https://github.com/fastapilabs/fastapi-cloud-cli/pull/381) by [@patrick91](https://github.com/patrick91).

### Upgrades

* ⬆️ Add support for Python 3.15 and 3.15t. PR [#379](https://github.com/fastapilabs/fastapi-cloud-cli/pull/379) by [@tiangolo](https://github.com/tiangolo).

## 0.27.1 (2026-11-08)

### Fixes

* 🐛 Preserve long lines in printed CI workflows. PR [#377](https://github.com/fastapilabs/fastapi-cloud-cli/pull/377) by [@tiangolo](https://github.com/tiangolo).
* 🐛 Handle declined OAuth device authorization. PR [#375](https://github.com/fastapilabs/fastapi-cloud-cli/pull/375) by [@patrick91](https://github.com/patrick91).

### Upgrades

* ⬆️ Use latest-known uv in generated workflows. PR [#376](https://github.com/fastapilabs/fastapi-cloud-cli/pull/376) by [@tiangolo](https://github.com/tiangolo).

### Internal

* 🔧 Allow certifi in spellchecker. PR [#374](https://github.com/fastapilabs/fastapi-cloud-cli/pull/374) by [@patrick91](https://github.com/patrick91).

## 0.27.0 (2026-11-05)

### Features

* 🥅 Stop deploys that can't work and report unconfirmed ones correctly. PR [#363](https://github.com/fastapilabs/fastapi-cloud-cli/pull/363) by [@patrick91](https://github.com/patrick91).

### Upgrades

* ⬆ Bump rich-toolkit from 0.20.5 to 0.20.6. PR [#369](https://github.com/fastapilabs/fastapi-cloud-cli/pull/369) by [@dependabot[bot]](https://github.com/apps/dependabot).

### Internal

* ⬆ Bump sentry-sdk from 2.70.0 to 2.73.0. PR [#370](https://github.com/fastapilabs/fastapi-cloud-cli/pull/370) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump typer from 0.27.2 to 0.27.3. PR [#368](https://github.com/fastapilabs/fastapi-cloud-cli/pull/368) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump certifi from 2026.7.22 to 2026.10.19. PR [#364](https://github.com/fastapilabs/fastapi-cloud-cli/pull/364) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump the python-packages group across 1 directory with 6 updates. PR [#372](https://github.com/fastapilabs/fastapi-cloud-cli/pull/372) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump the github-actions group with 6 updates. PR [#366](https://github.com/fastapilabs/fastapi-cloud-cli/pull/366) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump pre-commit hooks. PR [#365](https://github.com/fastapilabs/fastapi-cloud-cli/pull/365) by [@pr-submit[bot]](https://github.com/apps/pr-submit).
* ✨ Add build skipped deployment statuses and handle unknown statuses. PR [#371](https://github.com/fastapilabs/fastapi-cloud-cli/pull/371) by [@buurro](https://github.com/buurro).
* 👷 Fix deprecated command in `bump-pre-commit-hooks` workflow. PR [#362](https://github.com/fastapilabs/fastapi-cloud-cli/pull/362) by [@YuriiMotov](https://github.com/YuriiMotov).
* ⬆ Bump urllib3 from 2.7.0 to 2.8.0. PR [#361](https://github.com/fastapilabs/fastapi-cloud-cli/pull/361) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump sentry-sdk from 2.69.1 to 2.70.0. PR [#360](https://github.com/fastapilabs/fastapi-cloud-cli/pull/360) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump the python-packages group with 5 updates. PR [#359](https://github.com/fastapilabs/fastapi-cloud-cli/pull/359) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump the github-actions group with 2 updates. PR [#358](https://github.com/fastapilabs/fastapi-cloud-cli/pull/358) by [@dependabot[bot]](https://github.com/apps/dependabot).

## 0.26.0 (2026-09-10)

### Features

* ✨ Show backend build failure guidance. PR [#354](https://github.com/fastapilabs/fastapi-cloud-cli/pull/354) by [@patrick91](https://github.com/patrick91).

### Fixes

* 🐛 Handle Unicode output with Rich Toolkit 0.20.5. PR [#353](https://github.com/fastapilabs/fastapi-cloud-cli/pull/353) by [@patrick91](https://github.com/patrick91).

### Refactors

* ♻️ Use batch endpoint for environment variable updates and deletions. PR [#356](https://github.com/fastapilabs/fastapi-cloud-cli/pull/356) by [@patrick91](https://github.com/patrick91).

## 0.25.0 (2026-09-02)

### Features

* ✨ Add `fastapi cloud domains restart`. PR [#336](https://github.com/fastapilabs/fastapi-cloud-cli/pull/336) by [@patrick91](https://github.com/patrick91).
* ✨ Add `fastapi cloud domains remove`. PR [#335](https://github.com/fastapilabs/fastapi-cloud-cli/pull/335) by [@patrick91](https://github.com/patrick91).
* ✨ Add `fastapi cloud domains add`. PR [#334](https://github.com/fastapilabs/fastapi-cloud-cli/pull/334) by [@patrick91](https://github.com/patrick91).
* ✨ Add `fastapi cloud domains get`. PR [#333](https://github.com/fastapilabs/fastapi-cloud-cli/pull/333) by [@patrick91](https://github.com/patrick91).
* ✨ Add `fastapi cloud domains list`. PR [#332](https://github.com/fastapilabs/fastapi-cloud-cli/pull/332) by [@patrick91](https://github.com/patrick91).

### Refactors

* ♻️ Improve how we handle auth on each command. PR [#349](https://github.com/fastapilabs/fastapi-cloud-cli/pull/349) by [@patrick91](https://github.com/patrick91).
* ✅ Use inline-snapshots for tests. PR [#348](https://github.com/fastapilabs/fastapi-cloud-cli/pull/348) by [@patrick91](https://github.com/patrick91).
* ♻️ Split API client internals. PR [#339](https://github.com/fastapilabs/fastapi-cloud-cli/pull/339) by [@patrick91](https://github.com/patrick91).
* ♻️ Move API client into a package. PR [#338](https://github.com/fastapilabs/fastapi-cloud-cli/pull/338) by [@patrick91](https://github.com/patrick91).

### Upgrades

* ⬆️ Bump Typer min version to `0.26.1`. PR [#331](https://github.com/fastapilabs/fastapi-cloud-cli/pull/331) by [@YuriiMotov](https://github.com/YuriiMotov).

### Internal

* ⬆️ Bump dependencies. PR [#351](https://github.com/fastapilabs/fastapi-cloud-cli/pull/351) by [@patrick91](https://github.com/patrick91).
* ⬆️ Bump dependencies. PR [#350](https://github.com/fastapilabs/fastapi-cloud-cli/pull/350) by [@patrick91](https://github.com/patrick91).
* ⬆ Bump sentry-sdk from 2.66.1 to 2.68.1. PR [#344](https://github.com/fastapilabs/fastapi-cloud-cli/pull/344) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump rignore from 0.8.0 to 0.8.1. PR [#347](https://github.com/fastapilabs/fastapi-cloud-cli/pull/347) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump typer from 0.27.0 to 0.27.1. PR [#345](https://github.com/fastapilabs/fastapi-cloud-cli/pull/345) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump the python-packages group with 6 updates. PR [#343](https://github.com/fastapilabs/fastapi-cloud-cli/pull/343) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump fastar from 0.11.0 to 0.12.0. PR [#346](https://github.com/fastapilabs/fastapi-cloud-cli/pull/346) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump the github-actions group with 3 updates. PR [#342](https://github.com/fastapilabs/fastapi-cloud-cli/pull/342) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump pre-commit hooks. PR [#341](https://github.com/fastapilabs/fastapi-cloud-cli/pull/341) by [@pr-submit[bot]](https://github.com/apps/pr-submit).

## 0.24.0 (2026-08-27)

### Features

* ✨ Add `fastapi cloud integrations resources disconnect`. PR [#329](https://github.com/fastapilabs/fastapi-cloud-cli/pull/329) by [@patrick91](https://github.com/patrick91).
* ✨ Add `fastapi cloud integrations resources connect`. PR [#328](https://github.com/fastapilabs/fastapi-cloud-cli/pull/328) by [@patrick91](https://github.com/patrick91).
* ✨ Add `fastapi cloud integrations resources get`. PR [#326](https://github.com/fastapilabs/fastapi-cloud-cli/pull/326) by [@patrick91](https://github.com/patrick91).
* ✨ Add `fastapi cloud integrations resources list`. PR [#325](https://github.com/fastapilabs/fastapi-cloud-cli/pull/325) by [@patrick91](https://github.com/patrick91).
* ✨ Add `fastapi cloud integrations providers list`. PR [#322](https://github.com/fastapilabs/fastapi-cloud-cli/pull/322) by [@patrick91](https://github.com/patrick91).
* ✨ Detect when user is using agents. PR [#323](https://github.com/fastapilabs/fastapi-cloud-cli/pull/323) by [@patrick91](https://github.com/patrick91).

### Internal

* ✨ Update deployment statuses. PR [#324](https://github.com/fastapilabs/fastapi-cloud-cli/pull/324) by [@buurro](https://github.com/buurro).
* ⬆️ Bump setup-uv action to 10.0.1. PR [#321](https://github.com/fastapilabs/fastapi-cloud-cli/pull/321) by [@YuriiMotov](https://github.com/YuriiMotov).
* 👷 Migrate automatic labels to Latest Changes. PR [#320](https://github.com/fastapilabs/fastapi-cloud-cli/pull/320) by [@tiangolo](https://github.com/tiangolo).
* 👷 Remove legacy label check. PR [#319](https://github.com/fastapilabs/fastapi-cloud-cli/pull/319) by [@tiangolo](https://github.com/tiangolo).
* 🔐 Use PR Submit for pull requests. PR [#318](https://github.com/fastapilabs/fastapi-cloud-cli/pull/318) by [@tiangolo](https://github.com/tiangolo).
* 👷 Use GitHub CLI for Git authentication. PR [#317](https://github.com/fastapilabs/fastapi-cloud-cli/pull/317) by [@tiangolo](https://github.com/tiangolo).
* 👷 Use PR Push commit identity. PR [#316](https://github.com/fastapilabs/fastapi-cloud-cli/pull/316) by [@tiangolo](https://github.com/tiangolo).
* 🔒 Replace pre-commit PAT with PR Push. PR [#314](https://github.com/fastapilabs/fastapi-cloud-cli/pull/314) by [@tiangolo](https://github.com/tiangolo).
* 🔥 Remove the old latest-changes workflow. PR [#313](https://github.com/fastapilabs/fastapi-cloud-cli/pull/313) by [@tiangolo](https://github.com/tiangolo).
* ⬆ Bump the python-packages group with 5 updates. PR [#308](https://github.com/fastapilabs/fastapi-cloud-cli/pull/308) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump typer from 0.26.8 to 0.27.0. PR [#310](https://github.com/fastapilabs/fastapi-cloud-cli/pull/310) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump sentry-sdk from 2.64.0 to 2.66.1. PR [#311](https://github.com/fastapilabs/fastapi-cloud-cli/pull/311) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump rignore from 0.7.6 to 0.8.0. PR [#309](https://github.com/fastapilabs/fastapi-cloud-cli/pull/309) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump the github-actions group with 5 updates. PR [#307](https://github.com/fastapilabs/fastapi-cloud-cli/pull/307) by [@dependabot[bot]](https://github.com/apps/dependabot).

## 0.23.0 (2026-07-28)

### Features

* ✨ Handle archive size limit. PR [#305](https://github.com/fastapilabs/fastapi-cloud-cli/pull/305) by [@buurro](https://github.com/buurro).

### Internal

* ⬆️ Upgrade latest-changes to 0.7.1. PR [#304](https://github.com/fastapilabs/fastapi-cloud-cli/pull/304) by [@tiangolo](https://github.com/tiangolo).

## 0.22.2 (2026-07-14)

### Upgrades

* ⬆️ Bump to rich-toolkit 0.20.3 to fix logs not being preserved in CI. PR [#299](https://github.com/fastapilabs/fastapi-cloud-cli/pull/299) by [@patrick91](https://github.com/patrick91).

### Internal

* ⬆ Bump pre-commit hooks. PR [#300](https://github.com/fastapilabs/fastapi-cloud-cli/pull/300) by [@tiangolo](https://github.com/tiangolo).
* ⬆ Bump the github-actions group across 1 directory with 4 updates. PR [#298](https://github.com/fastapilabs/fastapi-cloud-cli/pull/298) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump sentry-sdk from 2.63.0 to 2.64.0. PR [#296](https://github.com/fastapilabs/fastapi-cloud-cli/pull/296) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump the python-packages group across 1 directory with 2 updates. PR [#294](https://github.com/fastapilabs/fastapi-cloud-cli/pull/294) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump typer from 0.26.7 to 0.26.8. PR [#295](https://github.com/fastapilabs/fastapi-cloud-cli/pull/295) by [@dependabot[bot]](https://github.com/apps/dependabot).
* 👷 Add GH workflow to bump pre-commit hook versions. PR [#282](https://github.com/fastapilabs/fastapi-cloud-cli/pull/282) by [@YuriiMotov](https://github.com/YuriiMotov).
* 🔧 Set Dependabot schedule interval to "monthly". PR [#283](https://github.com/fastapilabs/fastapi-cloud-cli/pull/283) by [@YuriiMotov](https://github.com/YuriiMotov).
* ⬆ Bump the python-packages group across 1 directory with 4 updates. PR [#285](https://github.com/fastapilabs/fastapi-cloud-cli/pull/285) by [@dependabot[bot]](https://github.com/apps/dependabot).
* 👷 Fix latest-changes checkout target. PR [#292](https://github.com/fastapilabs/fastapi-cloud-cli/pull/292) by [@tiangolo](https://github.com/tiangolo).
* ⬆️ Update issue-manager to 0.8.1. PR [#290](https://github.com/fastapilabs/fastapi-cloud-cli/pull/290) by [@tiangolo](https://github.com/tiangolo).
* ⬆️ Update latest-changes to 0.6.1. PR [#289](https://github.com/fastapilabs/fastapi-cloud-cli/pull/289) by [@tiangolo](https://github.com/tiangolo).

## 0.22.1 (2026-07-01)

### Fixes

* 🐛 Validate app logs tail limit before request. PR [#287](https://github.com/fastapilabs/fastapi-cloud-cli/pull/287) by [@patrick91](https://github.com/patrick91).

## 0.22.0 (2026-06-30)

### Features

* ✨ Add cloud apps update command. PR [#280](https://github.com/fastapilabs/fastapi-cloud-cli/pull/280) by [@patrick91](https://github.com/patrick91).

### Refactors

* ♻️ Remove `src` from `directory` option description and error message. PR [#279](https://github.com/fastapilabs/fastapi-cloud-cli/pull/279) by [@YuriiMotov](https://github.com/YuriiMotov).

### Upgrades

* ⬆ Bump the python-packages group with 4 updates. PR [#276](https://github.com/fastapilabs/fastapi-cloud-cli/pull/276) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump sentry-sdk from 2.62.0 to 2.63.0. PR [#277](https://github.com/fastapilabs/fastapi-cloud-cli/pull/277) by [@dependabot[bot]](https://github.com/apps/dependabot).

### Internal

* ⬆ Bump actions/checkout from 6.0.3 to 7.0.0 in the github-actions group. PR [#275](https://github.com/fastapilabs/fastapi-cloud-cli/pull/275) by [@dependabot[bot]](https://github.com/apps/dependabot).
* 👷 Simplify pull request workflow triggers. PR [#278](https://github.com/fastapilabs/fastapi-cloud-cli/pull/278) by [@tiangolo](https://github.com/tiangolo).

## 0.21.0 (2026-06-24)

### Features

* ✨ Add --json support for logout command. PR [#269](https://github.com/fastapilabs/fastapi-cloud-cli/pull/269) by [@patrick91](https://github.com/patrick91).
* ✨ Add cloud ci setup command. PR [#268](https://github.com/fastapilabs/fastapi-cloud-cli/pull/268) by [@patrick91](https://github.com/patrick91).
* ✨ Add cloud ci print-workflow command. PR [#267](https://github.com/fastapilabs/fastapi-cloud-cli/pull/267) by [@patrick91](https://github.com/patrick91).
* ✨ Add tokens delete command. PR [#264](https://github.com/fastapilabs/fastapi-cloud-cli/pull/264) by [@patrick91](https://github.com/patrick91).
* ✨ Add tokens create command. PR [#263](https://github.com/fastapilabs/fastapi-cloud-cli/pull/263) by [@patrick91](https://github.com/patrick91).
* ✨ Add tokens list command. PR [#262](https://github.com/fastapilabs/fastapi-cloud-cli/pull/262) by [@patrick91](https://github.com/patrick91).

### Fixes

* 🐛 Handle invalid apps create --directory input. PR [#265](https://github.com/fastapilabs/fastapi-cloud-cli/pull/265) by [@patrick91](https://github.com/patrick91).

### Refactors

* ♻️ Use new deployment route to fetch deployment. PR [#266](https://github.com/fastapilabs/fastapi-cloud-cli/pull/266) by [@patrick91](https://github.com/patrick91).
* ♻️ Update deployment data when triggering upload complete. PR [#250](https://github.com/fastapilabs/fastapi-cloud-cli/pull/250) by [@patrick91](https://github.com/patrick91).
* ♻️ Improve error messages for logs. PR [#249](https://github.com/fastapilabs/fastapi-cloud-cli/pull/249) by [@patrick91](https://github.com/patrick91).

### Docs

* 📝 Update docs badges: remove Publish badge, it doesn't give extra information. PR [#260](https://github.com/fastapilabs/fastapi-cloud-cli/pull/260) by [@tiangolo](https://github.com/tiangolo).

### Internal

* 👷 Update issue-manager to 0.7.1. PR [#272](https://github.com/fastapilabs/fastapi-cloud-cli/pull/272) by [@tiangolo](https://github.com/tiangolo).
* ✅ Add test to make sure all commands support --json. PR [#270](https://github.com/fastapilabs/fastapi-cloud-cli/pull/270) by [@patrick91](https://github.com/patrick91).
* ⬆️ Update issue-manager to 0.7.0. PR [#271](https://github.com/fastapilabs/fastapi-cloud-cli/pull/271) by [@tiangolo](https://github.com/tiangolo).
* ⬆ Bump time-machine to 3.2.0. PR [#257](https://github.com/fastapilabs/fastapi-cloud-cli/pull/257) by [@YuriiMotov](https://github.com/YuriiMotov).
* 🔒️ Update zizmor workflow security checks. PR [#261](https://github.com/fastapilabs/fastapi-cloud-cli/pull/261) by [@tiangolo](https://github.com/tiangolo).
* 👷 Fix alls-green test dependency. PR [#259](https://github.com/fastapilabs/fastapi-cloud-cli/pull/259) by [@tiangolo](https://github.com/tiangolo).
* 🔧 Enable checking `release-notes.md` for typos. PR [#258](https://github.com/fastapilabs/fastapi-cloud-cli/pull/258) by [@YuriiMotov](https://github.com/YuriiMotov).
* ⬆ Bump the python-packages group across 1 directory with 3 updates. PR [#252](https://github.com/fastapilabs/fastapi-cloud-cli/pull/252) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump typer from 0.23.1 to 0.26.7. PR [#254](https://github.com/fastapilabs/fastapi-cloud-cli/pull/254) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump sentry-sdk from 2.61.0 to 2.62.0. PR [#253](https://github.com/fastapilabs/fastapi-cloud-cli/pull/253) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump https://github.com/crate-ci/typos from v1.46.0 to v1.47.2 in the pre-commit group. PR [#251](https://github.com/fastapilabs/fastapi-cloud-cli/pull/251) by [@dependabot[bot]](https://github.com/apps/dependabot).

## 0.20.0 (2026-06-11)

### Features

* ✨ Allow to filter apps and sort both apps and teams. PR [#246](https://github.com/fastapilabs/fastapi-cloud-cli/pull/246) by [@patrick91](https://github.com/patrick91).
* ✨ Add JSON support for env delete. PR [#235](https://github.com/fastapilabs/fastapi-cloud-cli/pull/235) by [@patrick91](https://github.com/patrick91).
* ✨ Add JSON support for env set. PR [#234](https://github.com/fastapilabs/fastapi-cloud-cli/pull/234) by [@patrick91](https://github.com/patrick91).
* ✨ Add env get command. PR [#233](https://github.com/fastapilabs/fastapi-cloud-cli/pull/233) by [@patrick91](https://github.com/patrick91).
* ✨ Add JSON output for env list. PR [#231](https://github.com/fastapilabs/fastapi-cloud-cli/pull/231) by [@patrick91](https://github.com/patrick91).
* ✨ Add build logs and json mode for logs. PR [#229](https://github.com/fastapilabs/fastapi-cloud-cli/pull/229) by [@patrick91](https://github.com/patrick91).
* ✨ Add deployments get command. PR [#228](https://github.com/fastapilabs/fastapi-cloud-cli/pull/228) by [@patrick91](https://github.com/patrick91).
* ✨ Add deployments list command. PR [#227](https://github.com/fastapilabs/fastapi-cloud-cli/pull/227) by [@patrick91](https://github.com/patrick91).
* ✨ Add auth command group with json support. PR [#225](https://github.com/fastapilabs/fastapi-cloud-cli/pull/225) by [@patrick91](https://github.com/patrick91).
* ✨ Add apps unlink command. PR [#224](https://github.com/fastapilabs/fastapi-cloud-cli/pull/224) by [@patrick91](https://github.com/patrick91).
* ✨ Add apps link command. PR [#223](https://github.com/fastapilabs/fastapi-cloud-cli/pull/223) by [@patrick91](https://github.com/patrick91).
* ✨ Add support for --json to the deploy command. PR [#222](https://github.com/fastapilabs/fastapi-cloud-cli/pull/222) by [@patrick91](https://github.com/patrick91).
* ✨ Add app create command. PR [#221](https://github.com/fastapilabs/fastapi-cloud-cli/pull/221) by [@patrick91](https://github.com/patrick91).
* ✨ Add get app command. PR [#220](https://github.com/fastapilabs/fastapi-cloud-cli/pull/220) by [@patrick91](https://github.com/patrick91).
* ✨ Add app list command. PR [#219](https://github.com/fastapilabs/fastapi-cloud-cli/pull/219) by [@patrick91](https://github.com/patrick91).
* ✨ Add get team command. PR [#218](https://github.com/fastapilabs/fastapi-cloud-cli/pull/218) by [@patrick91](https://github.com/patrick91).
* ✨ Add teams list command. PR [#217](https://github.com/fastapilabs/fastapi-cloud-cli/pull/217) by [@patrick91](https://github.com/patrick91).
* ✨ Add support for --json for whoami command. PR [#213](https://github.com/fastapilabs/fastapi-cloud-cli/pull/213) by [@patrick91](https://github.com/patrick91).

### Fixes

* 🩹 Fix cloud unlink JSON output and path scope. PR [#239](https://github.com/fastapilabs/fastapi-cloud-cli/pull/239) by [@patrick91](https://github.com/patrick91).
* 🐛 Show a proper error when running on CI and auth is missing. PR [#215](https://github.com/fastapilabs/fastapi-cloud-cli/pull/215) by [@patrick91](https://github.com/patrick91).

### Refactors

* 💄 Improve help menus. PR [#245](https://github.com/fastapilabs/fastapi-cloud-cli/pull/245) by [@patrick91](https://github.com/patrick91).
* 💄 Show deployments creation time. PR [#244](https://github.com/fastapilabs/fastapi-cloud-cli/pull/244) by [@patrick91](https://github.com/patrick91).
* 💄 Use #ffffff for our titles' colour. PR [#243](https://github.com/fastapilabs/fastapi-cloud-cli/pull/243) by [@patrick91](https://github.com/patrick91).
* 💄 Always show device login url. PR [#242](https://github.com/fastapilabs/fastapi-cloud-cli/pull/242) by [@patrick91](https://github.com/patrick91).
* 💄 Improve CLI design consistency. PR [#241](https://github.com/fastapilabs/fastapi-cloud-cli/pull/241) by [@patrick91](https://github.com/patrick91).
* 💄 Add option to animate titles. PR [#240](https://github.com/fastapilabs/fastapi-cloud-cli/pull/240) by [@patrick91](https://github.com/patrick91).
* ♻️ Resolve app ID consistently across commands. PR [#236](https://github.com/fastapilabs/fastapi-cloud-cli/pull/236) by [@patrick91](https://github.com/patrick91).
* ♻️ Split env command into package. PR [#232](https://github.com/fastapilabs/fastapi-cloud-cli/pull/232) by [@patrick91](https://github.com/patrick91).
* 💄 Update CLI styles. PR [#230](https://github.com/fastapilabs/fastapi-cloud-cli/pull/230) by [@patrick91](https://github.com/patrick91).
* 🔥 Remove waitlist prompt. PR [#226](https://github.com/fastapilabs/fastapi-cloud-cli/pull/226) by [@patrick91](https://github.com/patrick91).
* 💄 Improve how we show the update message. PR [#216](https://github.com/fastapilabs/fastapi-cloud-cli/pull/216) by [@patrick91](https://github.com/patrick91).
* ♻️ Refactor deploy command into multiple files. PR [#214](https://github.com/fastapilabs/fastapi-cloud-cli/pull/214) by [@patrick91](https://github.com/patrick91).

### Internal

* 👷 Add pre-commit hook to catch typos. PR [#208](https://github.com/fastapilabs/fastapi-cloud-cli/pull/208) by [@YuriiMotov](https://github.com/YuriiMotov).
* ⬆ Bump the python-packages group across 1 directory with 7 updates. PR [#238](https://github.com/fastapilabs/fastapi-cloud-cli/pull/238) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump sentry-sdk from 2.52.0 to 2.61.0. PR [#206](https://github.com/fastapilabs/fastapi-cloud-cli/pull/206) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump pytest from 8.4.2 to 9.0.3. PR [#186](https://github.com/fastapilabs/fastapi-cloud-cli/pull/186) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump pygments from 2.19.2 to 2.20.0. PR [#185](https://github.com/fastapilabs/fastapi-cloud-cli/pull/185) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump idna from 3.11 to 3.15. PR [#200](https://github.com/fastapilabs/fastapi-cloud-cli/pull/200) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump python-dotenv from 1.2.1 to 1.2.2. PR [#184](https://github.com/fastapilabs/fastapi-cloud-cli/pull/184) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump the github-actions group with 3 updates. PR [#237](https://github.com/fastapilabs/fastapi-cloud-cli/pull/237) by [@dependabot[bot]](https://github.com/apps/dependabot).

## 0.19.0 (2026-06-01)

### Features

* ✨ Improve `env list` output. PR [#203](https://github.com/fastapilabs/fastapi-cloud-cli/pull/203) by [@patrick91](https://github.com/patrick91).
* 🔊 Add debug logging in `fastapi login` command. PR [#207](https://github.com/fastapilabs/fastapi-cloud-cli/pull/207) by [@YuriiMotov](https://github.com/YuriiMotov).

### Refactors

* ♻️ Do not suggest `src` as a directory that could contain a `pyproject.toml`. PR [#211](https://github.com/fastapilabs/fastapi-cloud-cli/pull/211) by [@tiangolo](https://github.com/tiangolo).

### Internal

* 👷 Automate release preparation. PR [#210](https://github.com/fastapilabs/fastapi-cloud-cli/pull/210) by [@tiangolo](https://github.com/tiangolo).
* ⬆ Bump the github-actions group with 2 updates. PR [#204](https://github.com/fastapilabs/fastapi-cloud-cli/pull/204) by [@dependabot[bot]](https://github.com/apps/dependabot).
* 👷 Configure Dependabot to group updates and update weekly. PR [#199](https://github.com/fastapilabs/fastapi-cloud-cli/pull/199) by [@YuriiMotov](https://github.com/YuriiMotov).

## 0.18.0 (2026-05-22)

### Features

* 🚸 Show Top-3 files larger than threshold on `deploy` command. PR [#190](https://github.com/fastapilabs/fastapi-cloud-cli/pull/190) by [@YuriiMotov](https://github.com/YuriiMotov).
* ✨ Show if there's a new fastapi-cloud-cli version available. PR [#201](https://github.com/fastapilabs/fastapi-cloud-cli/pull/201) by [@patrick91](https://github.com/patrick91).

### Refactors

* ♻️ Rename `app_slug` parameter of `_get_app` to `app_id`. PR [#192](https://github.com/fastapilabs/fastapi-cloud-cli/pull/192) by [@YuriiMotov](https://github.com/YuriiMotov).
* ♻️ Improve message around application directory. PR [#191](https://github.com/fastapilabs/fastapi-cloud-cli/pull/191) by [@patrick91](https://github.com/patrick91).

### Internal

* 🔒️ Only allow team members to modify dependencies. PR [#197](https://github.com/fastapilabs/fastapi-cloud-cli/pull/197) by [@svlandeg](https://github.com/svlandeg).
* ⬆ Bump urllib3 from 2.6.3 to 2.7.0. PR [#194](https://github.com/fastapilabs/fastapi-cloud-cli/pull/194) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump fastar from 0.10.0 to 0.11.0. PR [#188](https://github.com/fastapilabs/fastapi-cloud-cli/pull/188) by [@dependabot[bot]](https://github.com/apps/dependabot).
* 🔒️ Add zizmor and fix audit findings. PR [#183](https://github.com/fastapilabs/fastapi-cloud-cli/pull/183) by [@YuriiMotov](https://github.com/YuriiMotov).
* ⬆️ Bump `ty` from 0.0.21 to 0.0.35 and error on warnings. PR [#195](https://github.com/fastapilabs/fastapi-cloud-cli/pull/195) by [@svlandeg](https://github.com/svlandeg).
* ⬆ Bump actions/labeler from 6.0.1 to 6.1.0. PR [#193](https://github.com/fastapilabs/fastapi-cloud-cli/pull/193) by [@dependabot[bot]](https://github.com/apps/dependabot).

## 0.17.1 (2026-04-27)

### Fixes

* 🐛 Improve error message when receiving a 403. PR [#189](https://github.com/fastapilabs/fastapi-cloud-cli/pull/189) by [@patrick91](https://github.com/patrick91).

### Internal

* ⬆ Bump astral-sh/setup-uv from 7.6.0 to 8.1.0. PR [#182](https://github.com/fastapilabs/fastapi-cloud-cli/pull/182) by [@dependabot[bot]](https://github.com/apps/dependabot).

## 0.17.0 (2026-04-15)

### Features

* ✨ Add `--version` option. PR [#168](https://github.com/fastapilabs/fastapi-cloud-cli/pull/168) by [@YuriiMotov](https://github.com/YuriiMotov).
* ✨ Show help on `fastapi cloud` with no args. PR [#181](https://github.com/fastapilabs/fastapi-cloud-cli/pull/181) by [@buurro](https://github.com/buurro).

### Fixes

* 🐛 Fix `FASTAPI_CLOUD_TOKEN` always overrides user token. PR [#180](https://github.com/fastapilabs/fastapi-cloud-cli/pull/180) by [@YuriiMotov](https://github.com/YuriiMotov).

## 0.16.1 (2026-04-08)

### Fixes

* 🐛 Fix archive creation of Windows files inside WSL. PR [#178](https://github.com/fastapilabs/fastapi-cloud-cli/pull/178) by [@DoctorJohn](https://github.com/DoctorJohn).

## 0.16.0 (2026-04-07)

### Features

* ✨ Update deployment statuses. PR [#176](https://github.com/fastapilabs/fastapi-cloud-cli/pull/176) by [@DoctorJohn](https://github.com/DoctorJohn).
* 💄 Show deployment upload progress. PR [#171](https://github.com/fastapilabs/fastapi-cloud-cli/pull/171) by [@YuriiMotov](https://github.com/YuriiMotov).

### Internal

* 🔒 Pin GitHub actions by commit SHA. PR [#172](https://github.com/fastapilabs/fastapi-cloud-cli/pull/172) by [@YuriiMotov](https://github.com/YuriiMotov).
* 🔨 Add pre-commit hook to ensure latest release header has date. PR [#173](https://github.com/fastapilabs/fastapi-cloud-cli/pull/173) by [@YuriiMotov](https://github.com/YuriiMotov).

## 0.15.1 (2026-03-26)

### Features

* 💄 Allow filtering for teams and apps. PR [#169](https://github.com/fastapilabs/fastapi-cloud-cli/pull/169) by [@YuriiMotov](https://github.com/YuriiMotov).

### Internal

* 🔥 Remove unused `tests/assets`. PR [#170](https://github.com/fastapilabs/fastapi-cloud-cli/pull/170) by [@YuriiMotov](https://github.com/YuriiMotov).

## 0.15.0 (2026-03-11)

### Features

* ✨ Add `fastapi cloud setup-ci`. PR [#157](https://github.com/fastapilabs/fastapi-cloud-cli/pull/157) by [@savannahostrowski](https://github.com/savannahostrowski).

### Internal

* 👷 Add `ty` to precommit. PR [#167](https://github.com/fastapilabs/fastapi-cloud-cli/pull/167) by [@svlandeg](https://github.com/svlandeg).

## 0.14.1 (2026-03-07)

### Fixes

* 🐛 Fix nested progress in deploy causing weird output. PR [#166](https://github.com/fastapilabs/fastapi-cloud-cli/pull/166) by [@patrick91](https://github.com/patrick91).

### Docs

* 📝 Add dates to release notes. PR [#161](https://github.com/fastapilabs/fastapi-cloud-cli/pull/161) by [@YuriiMotov](https://github.com/YuriiMotov).

### Internal

* ⬆ Bump tiangolo/latest-changes from 0.4.0 to 0.4.1. PR [#162](https://github.com/fastapilabs/fastapi-cloud-cli/pull/162) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump actions/download-artifact from 6 to 8. PR [#163](https://github.com/fastapilabs/fastapi-cloud-cli/pull/163) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump actions/checkout from 5 to 6. PR [#164](https://github.com/fastapilabs/fastapi-cloud-cli/pull/164) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump actions/upload-artifact from 5 to 7. PR [#165](https://github.com/fastapilabs/fastapi-cloud-cli/pull/165) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump actions/checkout from 5 to 6. PR [#119](https://github.com/fastapilabs/fastapi-cloud-cli/pull/119) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump actions/download-artifact from 5 to 6. PR [#101](https://github.com/fastapilabs/fastapi-cloud-cli/pull/101) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump actions/upload-artifact from 4 to 5. PR [#102](https://github.com/fastapilabs/fastapi-cloud-cli/pull/102) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump tiangolo/issue-manager from 0.5.1 to 0.6.0. PR [#85](https://github.com/fastapilabs/fastapi-cloud-cli/pull/85) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump actions/setup-python from 5 to 6. PR [#84](https://github.com/fastapilabs/fastapi-cloud-cli/pull/84) by [@dependabot[bot]](https://github.com/apps/dependabot).

## 0.14.0 (2026-02-25)

### Features

* ✨ Wait for verification after building. PR [#160](https://github.com/fastapilabs/fastapi-cloud-cli/pull/160) by [@patrick91](https://github.com/patrick91).

### Refactors

* 💄 Update how we show messages. PR [#159](https://github.com/fastapilabs/fastapi-cloud-cli/pull/159) by [@patrick91](https://github.com/patrick91).

### Internal

* 👷 Add `windows-latest` to test matrix. PR [#158](https://github.com/fastapilabs/fastapi-cloud-cli/pull/158) by [@YuriiMotov](https://github.com/YuriiMotov).

## 0.13.0 (2026-02-17)

### Breaking Changes

* ➖ Drop support for Python 3.9. PR [#156](https://github.com/fastapilabs/fastapi-cloud-cli/pull/156) by [@tiangolo](https://github.com/tiangolo).

## 0.12.0 (2026-02-13)

### Features

* ✨ Allow to specify application directory. PR [#155](https://github.com/fastapilabs/fastapi-cloud-cli/pull/155) by [@patrick91](https://github.com/patrick91).

### Refactors

* ♻️ Improve how we handle invalid tokens. PR [#153](https://github.com/fastapilabs/fastapi-cloud-cli/pull/153) by [@patrick91](https://github.com/patrick91).
* ✅ Isolate tests from config. PR [#152](https://github.com/fastapilabs/fastapi-cloud-cli/pull/152) by [@patrick91](https://github.com/patrick91).

### Internal

* 👷 Run tests with lower bound uv sync, update minimum dependencies. PR [#154](https://github.com/fastapilabs/fastapi-cloud-cli/pull/154) by [@YuriiMotov](https://github.com/YuriiMotov).
* 👷 Run mypy by pre-commit instead of `lint.yml` workflow. PR [#151](https://github.com/fastapilabs/fastapi-cloud-cli/pull/151) by [@YuriiMotov](https://github.com/YuriiMotov).

## 0.11.0 (2026-01-15)

### Features

* ✨ Add link command. PR [#148](https://github.com/fastapilabs/fastapi-cloud-cli/pull/148) by [@patrick91](https://github.com/patrick91).

### Fixes

* 🐛 Exclude .env files from deployment uploads. PR [#150](https://github.com/fastapilabs/fastapi-cloud-cli/pull/150) by [@patrick91](https://github.com/patrick91).

## 0.10.1 (2026-01-13)

### Fixes

* 🐛 Fix `env list` for secret environment variables. PR [#147](https://github.com/fastapilabs/fastapi-cloud-cli/pull/147) by [@patrick91](https://github.com/patrick91).

## 0.10.0 (2026-01-13)

### Features

* `fastapi cloud logs`. PR [#132](https://github.com/fastapilabs/fastapi-cloud-cli/pull/132) by [@savannahostrowski](https://github.com/savannahostrowski).
* ✨ Add support for creating secrets. PR [#146](https://github.com/fastapilabs/fastapi-cloud-cli/pull/146) by [@patrick91](https://github.com/patrick91).

## 0.9.0 (2026-01-09)

### Features

* ✨ Add support for app ID in `fastapi deploy`. PR [#144](https://github.com/fastapilabs/fastapi-cloud-cli/pull/144) by [@buurro](https://github.com/buurro).
* ✨ Add support for FASTAPI_CLOUD_TOKEN environment variable auth. PR [#142](https://github.com/fastapilabs/fastapi-cloud-cli/pull/142) by [@patrick91](https://github.com/patrick91).
* ✨ Add a confirmation step to the first CLI deployment . PR [#140](https://github.com/fastapilabs/fastapi-cloud-cli/pull/140) by [@alejsdev](https://github.com/alejsdev).

### Fixes

* 🐛 Avoid archiving `.git` by default. PR [#143](https://github.com/fastapilabs/fastapi-cloud-cli/pull/143) by [@buurro](https://github.com/buurro).

### Refactors

* ♻️ Refactor authentication. PR [#141](https://github.com/fastapilabs/fastapi-cloud-cli/pull/141) by [@patrick91](https://github.com/patrick91).

### Internal

* 🔧 Add GitHub Actions workflow for linting. PR [#145](https://github.com/fastapilabs/fastapi-cloud-cli/pull/145) by [@patrick91](https://github.com/patrick91).
* 👷 Add pre-commit workflow. PR [#135](https://github.com/fastapilabs/fastapi-cloud-cli/pull/135) by [@YuriiMotov](https://github.com/YuriiMotov).

## 0.8.0 (2025-12-23)

### Fixes

* 🐛 Fix CI ran all tests on oldest supported Python. PR [#136](https://github.com/fastapilabs/fastapi-cloud-cli/pull/136) by [@DoctorJohn](https://github.com/DoctorJohn).

### Refactors

* ♻️ Reorder log messages for deployment readiness. PR [#137](https://github.com/fastapilabs/fastapi-cloud-cli/pull/137) by [@alejsdev](https://github.com/alejsdev).

### Upgrades

* ➖ Drop support for Pydantic v1. PR [#139](https://github.com/fastapilabs/fastapi-cloud-cli/pull/139) by [@patrick91](https://github.com/patrick91).
* 🔧 Drop support for Python 3.8. PR [#138](https://github.com/fastapilabs/fastapi-cloud-cli/pull/138) by [@patrick91](https://github.com/patrick91).

### Internal

* 👷 Configure coverage, error on main tests, don't wait for Smokeshow. PR [#134](https://github.com/fastapilabs/fastapi-cloud-cli/pull/134) by [@YuriiMotov](https://github.com/YuriiMotov).
* 👷 Run Smokeshow always, even on test failures. PR [#133](https://github.com/fastapilabs/fastapi-cloud-cli/pull/133) by [@YuriiMotov](https://github.com/YuriiMotov).

## 0.7.0 (2025-12-16)

### Features

* ✨ Add upload cancellation notification on keyboard interrupt. PR [#129](https://github.com/fastapilabs/fastapi-cloud-cli/pull/129) by [@patrick91](https://github.com/patrick91).

### Fixes

* 🐛 Handle TimeoutError when waiting for deployment. PR [#131](https://github.com/fastapilabs/fastapi-cloud-cli/pull/131) by [@buurro](https://github.com/buurro).

### Internal

* ✅ Fix test coverage. PR [#130](https://github.com/fastapilabs/fastapi-cloud-cli/pull/130) by [@patrick91](https://github.com/patrick91).

## 0.6.0 (2025-12-04)

### Features

* ⚡️ Compress code archives to speed up uploads. PR [#125](https://github.com/fastapilabs/fastapi-cloud-cli/pull/125) by [@DoctorJohn](https://github.com/DoctorJohn).

### Refactors

* ⬆️ Migrate to uv. PR [#127](https://github.com/fastapilabs/fastapi-cloud-cli/pull/127) by [@DoctorJohn](https://github.com/DoctorJohn).
* 🔥 Remove path confirmation on first deployment. PR [#123](https://github.com/fastapilabs/fastapi-cloud-cli/pull/123) by [@buurro](https://github.com/buurro).

## 0.5.2 (2025-11-25)

### Fixes

* 🐛 Fix archive file was not closed after upload. PR [#122](https://github.com/fastapilabs/fastapi-cloud-cli/pull/122) by [@DoctorJohn](https://github.com/DoctorJohn).

## 0.5.1 (2025-11-20)

### Fixes

* ✏️ Fix logout suggestion message. PR [#118](https://github.com/fastapilabs/fastapi-cloud-cli/pull/118) by [@buurro](https://github.com/buurro).

### Refactors

* ♻️ Improve waitlist success command. PR [#117](https://github.com/fastapilabs/fastapi-cloud-cli/pull/117) by [@patrick91](https://github.com/patrick91).

## 0.5.0 (2025-11-20)

### Features

* ✨ Resume build log stream if interrupted. PR [#109](https://github.com/fastapilabs/fastapi-cloud-cli/pull/109) by [@buurro](https://github.com/buurro).

### Internal

* 👷 Add support for Pydantic v1. PR [#116](https://github.com/fastapilabs/fastapi-cloud-cli/pull/116) by [@patrick91](https://github.com/patrick91).
* 🔧 Add labels to Dependabot updates. PR [#113](https://github.com/fastapilabs/fastapi-cloud-cli/pull/113) by [@alejsdev](https://github.com/alejsdev).

## 0.4.0 (2025-11-19)

### Features

* ✨ Add fastapi cloud sub-command. PR [#104](https://github.com/fastapilabs/fastapi-cloud-cli/pull/104) by [@buurro](https://github.com/buurro).
* ✨ Check if token is expired when checking if user is logged in. PR [#105](https://github.com/fastapilabs/fastapi-cloud-cli/pull/105) by [@patrick91](https://github.com/patrick91).
* ✨ Support the verification skipped status. PR [#99](https://github.com/fastapilabs/fastapi-cloud-cli/pull/99) by [@DoctorJohn](https://github.com/DoctorJohn).

### Fixes

* 🐛 Include hidden files in app archive. PR [#115](https://github.com/fastapilabs/fastapi-cloud-cli/pull/115) by [@buurro](https://github.com/buurro).
* ♻️  Clean up code archives after uploading. PR [#106](https://github.com/fastapilabs/fastapi-cloud-cli/pull/106) by [@DoctorJohn](https://github.com/DoctorJohn).

### Refactors

* 🧑‍💻 Handle already logged in state. PR [#103](https://github.com/fastapilabs/fastapi-cloud-cli/pull/103) by [@alejsdev](https://github.com/alejsdev).
* ⚡️ Speed up archive creation. PR [#111](https://github.com/fastapilabs/fastapi-cloud-cli/pull/111) by [@DoctorJohn](https://github.com/DoctorJohn).

## 0.3.1 (2025-10-09)

### Fixes

* 🐛 Fix login url not linked correctly. PR [#89](https://github.com/fastapilabs/fastapi-cloud-cli/pull/89) by [@patrick91](https://github.com/patrick91).

### Refactors

* ♻️ Refactor env vars creation . PR [#92](https://github.com/fastapilabs/fastapi-cloud-cli/pull/92) by [@alejsdev](https://github.com/alejsdev).
* 🔥 Remove env vars from deploy workflow. PR [#93](https://github.com/fastapilabs/fastapi-cloud-cli/pull/93) by [@alejsdev](https://github.com/alejsdev).

### Internal

* ♻️ Log files added to archive in debug mode (#91). PR [#96](https://github.com/fastapilabs/fastapi-cloud-cli/pull/96) by [@patrick91](https://github.com/patrick91).
* ✅ Add test to make sure .fastapicloudignore can override .gitignore (#90). PR [#95](https://github.com/fastapilabs/fastapi-cloud-cli/pull/95) by [@patrick91](https://github.com/patrick91).

## 0.3.0 (2025-10-02)

### Features

* ✨ Add support for `.fastapicloudignore` file. PR [#83](https://github.com/fastapilabs/fastapi-cloud-cli/pull/83) by [@patrick91](https://github.com/patrick91).

### Internal

* ⬆ Bump actions/download-artifact from 4 to 5. PR [#69](https://github.com/fastapilabs/fastapi-cloud-cli/pull/69) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Update pre-commit requirement from <4.0.0,>=2.17.0 to >=2.17.0,<5.0.0. PR [#28](https://github.com/fastapilabs/fastapi-cloud-cli/pull/28) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump ruff from 0.12.0 to 0.13.0. PR [#77](https://github.com/fastapilabs/fastapi-cloud-cli/pull/77) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump pypa/gh-action-pypi-publish from 1.9.0 to 1.13.0. PR [#73](https://github.com/fastapilabs/fastapi-cloud-cli/pull/73) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump actions/labeler from 5 to 6. PR [#72](https://github.com/fastapilabs/fastapi-cloud-cli/pull/72) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump actions/checkout from 4 to 5. PR [#68](https://github.com/fastapilabs/fastapi-cloud-cli/pull/68) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump tiangolo/latest-changes from 0.3.1 to 0.4.0. PR [#70](https://github.com/fastapilabs/fastapi-cloud-cli/pull/70) by [@dependabot[bot]](https://github.com/apps/dependabot).

## 0.2.1 (2025-09-25)

### Features

* ✨ Add support for verification statuses. PR [#82](https://github.com/fastapilabs/fastapi-cloud-cli/pull/82) by [@DoctorJohn](https://github.com/DoctorJohn).

## 0.2.0 (2025-09-18)

### Features

* ✨ Add unlink command to delete local FastAPI Cloud configuration. PR [#80](https://github.com/fastapilabs/fastapi-cloud-cli/pull/80) by [@alejsdev](https://github.com/alejsdev).
* ✨ Add support for granular failure statuses. PR [#75](https://github.com/fastapilabs/fastapi-cloud-cli/pull/75) by [@DoctorJohn](https://github.com/DoctorJohn).

## 0.1.5 (2025-07-28)

### Features

* 🧑‍💻 Handle HTTP errors when streaming build logs. PR [#65](https://github.com/fastapilabs/fastapi-cloud-cli/pull/65) by [@patrick91](https://github.com/patrick91).

### Refactors

* ♻️ Prompt user for login or waitlist option when not logged in. PR [#81](https://github.com/fastapilabs/fastapi-cloud-cli/pull/81) by [@alejsdev](https://github.com/alejsdev).
* ✅ Fix mocks in tests . PR [#78](https://github.com/fastapilabs/fastapi-cloud-cli/pull/78) by [@alejsdev](https://github.com/alejsdev).

## 0.1.4 (2025-07-11)

### Fixes

* 🐛 Always load settings lazily. PR [#64](https://github.com/fastapilabs/fastapi-cloud-cli/pull/64) by [@patrick91](https://github.com/patrick91).

## 0.1.3 (2025-07-10)

### Fixes

* 🐛 Remove redundant thank you message. PR [#63](https://github.com/fastapilabs/fastapi-cloud-cli/pull/63) by [@patrick91](https://github.com/patrick91).

### Refactors

* ✅ Refactor tests. PR [#62](https://github.com/fastapilabs/fastapi-cloud-cli/pull/62) by [@patrick91](https://github.com/patrick91).

### Upgrades

* ⬆️  Relax httpx dependency. PR [#61](https://github.com/fastapilabs/fastapi-cloud-cli/pull/61) by [@patrick91](https://github.com/patrick91).
