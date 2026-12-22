# Change Log
 All notable changes to this project will be documented in this file.

 The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
 and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.9.18] - 2026-12-22
### Fixed
- Updated base python image to mitigate [CVE-2026-84786](https://nvd.nist.gov/vuln/detail/CVE-2026-84786), [CVE-2026-88823](https://nvd.nist.gov/vuln/detail/CVE-2026-88823), [CVE-2026-95691](https://nvd.nist.gov/vuln/detail/CVE-2026-95691), [CVE-2026-95692](https://nvd.nist.gov/vuln/detail/CVE-2026-95692), [CVE-2026-107493](https://nvd.nist.gov/vuln/detail/CVE-2026-107493), [CVE-2026-107494](https://nvd.nist.gov/vuln/detail/CVE-2026-107494), [CVE-2026-107496](https://nvd.nist.gov/vuln/detail/CVE-2026-107496), [CVE-2026-121482](https://nvd.nist.gov/vuln/detail/CVE-2026-121482), [CVE-2026-124709](https://nvd.nist.gov/vuln/detail/CVE-2026-124709), [CVE-2026-84243](https://nvd.nist.gov/vuln/detail/CVE-2026-84243), [CVE-2026-136270](https://nvd.nist.gov/vuln/detail/CVE-2026-136270), [CVE-2026-150246](https://nvd.nist.gov/vuln/detail/CVE-2026-150246)

## [2.9.17] - 2026-12-10
### Added
- Built-in list of supported WorkSpaces Regions, used together with the Region list from the AWS SDK
- Warning logs for unprocessed Regions and for WorkSpaces whose compute type has no hourly limit

### Changed
- Updated boto3 and botocore to 1.44.20 and s3transfer to 0.19.3

### Fixed
- WorkSpaces in us-east-2, eu-west-3 and ap-southeast-5 not being processed
- A connection error in one Region stopping the scan of the remaining Regions for that account

## [2.9.16] - 2026-12-02
### Security
- Hardened spoke account registration in the hub so that a spoke account can only register itself

### Changed
- Deleting a spoke stack no longer removes its entry from the hub. The hub skips spoke accounts it can no longer access and logs a warning

### Fixed
- Updated base python image to mitigate [CVE-2026-109518](https://nvd.nist.gov/vuln/detail/CVE-2026-109518), [CVE-2026-19499](https://nvd.nist.gov/vuln/detail/CVE-2026-19499), [CVE-2026-5435](https://nvd.nist.gov/vuln/detail/CVE-2026-5435), [CVE-2026-85091](https://nvd.nist.gov/vuln/detail/CVE-2026-85091)

## [2.9.15] - 2026-10-26
### Fixed
- Updated certifi to 2026.10.19 to mitigate [GHSA-6q48-6c7w-9gw2](https://github.com/advisories/GHSA-6q48-6c7w-9gw2)

## [2.9.14] - 2026-10-14
### Fixed
- Updated handlebars to 4.7.10 to mitigate [GHSA-xw65-4hp5-5hc7](https://github.com/advisories/GHSA-xw65-4hp5-5hc7), [GHSA-8r5x-fm3f-whwj](https://github.com/advisories/GHSA-8r5x-fm3f-whwj), and [GHSA-p8wg-vrv2-v86f](https://github.com/advisories/GHSA-p8wg-vrv2-v86f)
- Updated aws-cdk-lib to 2.273.0 to mitigate [CVE-2026-102276](https://nvd.nist.gov/vuln/detail/CVE-2026-102276), [CVE-2026-102277](https://nvd.nist.gov/vuln/detail/CVE-2026-102277), and [CVE-2026-102278](https://nvd.nist.gov/vuln/detail/CVE-2026-102278) in brace-expansion

## [2.9.13] - 2026-10-05
### Fixed
- Updated urllib3 to 2.8.0 to mitigate [CVE-2026-97687](https://nvd.nist.gov/vuln/detail/CVE-2026-97687) and [CVE-2026-97689](https://nvd.nist.gov/vuln/detail/CVE-2026-97689)
- Updated brace-expansion to mitigate [CVE-2026-102276](https://nvd.nist.gov/vuln/detail/CVE-2026-102276) and [CVE-2026-102278](https://nvd.nist.gov/vuln/detail/CVE-2026-102278)

## [2.9.12] - 2026-09-24
### Added
- S3 bucket owner verification to validate correct bucket ownership before writing reports

### Fixed
- Updated base python image to mitigate [CVE-2026-5450](https://nvd.nist.gov/vuln/detail/CVE-2026-5450), [CVE-2026-8376](https://nvd.nist.gov/vuln/detail/CVE-2026-8376), [CVE-2026-57433](https://nvd.nist.gov/vuln/detail/CVE-2026-57433), [CVE-2026-42496](https://nvd.nist.gov/vuln/detail/CVE-2026-42496), [CVE-2026-13221](https://nvd.nist.gov/vuln/detail/CVE-2026-13221), [CVE-2026-12087](https://nvd.nist.gov/vuln/detail/CVE-2026-12087), [CVE-2026-41992](https://nvd.nist.gov/vuln/detail/CVE-2026-41992), [CVE-2026-11824](https://nvd.nist.gov/vuln/detail/CVE-2026-11824), [CVE-2026-48959](https://nvd.nist.gov/vuln/detail/CVE-2026-48959), [CVE-2026-7017](https://nvd.nist.gov/vuln/detail/CVE-2026-7017), [CVE-2026-86145](https://nvd.nist.gov/vuln/detail/CVE-2026-86145), [CVE-2026-89161](https://nvd.nist.gov/vuln/detail/CVE-2026-89161), [CVE-2026-57432](https://nvd.nist.gov/vuln/detail/CVE-2026-57432), [CVE-2026-42497](https://nvd.nist.gov/vuln/detail/CVE-2026-42497), [CVE-2026-5928](https://nvd.nist.gov/vuln/detail/CVE-2026-5928), [CVE-2026-48961](https://nvd.nist.gov/vuln/detail/CVE-2026-48961), [CVE-2026-48962](https://nvd.nist.gov/vuln/detail/CVE-2026-48962), [CVE-2026-89157](https://nvd.nist.gov/vuln/detail/CVE-2026-89157), [CVE-2026-11822](https://nvd.nist.gov/vuln/detail/CVE-2026-11822)

## [2.9.11] - 2026-09-08
### Fixed
- Updated fast-uri to mitigate [GHSA-5jgf-p345-68v8](https://github.com/advisories/GHSA-5jgf-p345-68v8), [GHSA-f65p-4m7j-42xc](https://github.com/advisories/GHSA-f65p-4m7j-42xc), [GHSA-fph4-wmhf-6fwf](https://github.com/advisories/GHSA-fph4-wmhf-6fwf), [GHSA-jqff-g426-hqxp](https://github.com/advisories/GHSA-jqff-g426-hqxp)

## [2.9.10] - 2026-08-20
### Fixed
- Updated aws-cdk-lib to 2.265.0 to mitigate [CVE-2026-14257](https://nvd.nist.gov/vuln/detail/CVE-2026-14257) in brace-expansion

## [2.9.9] - 2026-08-12
### Fixed
- Updated js-yaml to 3.15.1 to mitigate [CVE-2026-59870](https://nvd.nist.gov/vuln/detail/CVE-2026-59870)

## [2.9.8] - 2026-08-03
### Fixed
- Updated aws-cdk-lib to 2.263.0 to mitigate [CVE-2026-14257](https://nvd.nist.gov/vuln/detail/CVE-2026-14257) in brace-expansion
- Added npm overrides for brace-expansion to resolve transitive dependency vulnerabilities in jest/ts-jest paths
- Replaced deprecated `addDependency` with `addResourceDependency` in vpc-resources

## [2.9.7] - 2026-07-23
### Fixed
- Updated aws-cdk-lib to 2.262.0 to mitigate [CVE-2026-13760](https://nvd.nist.gov/vuln/detail/CVE-2026-13760) and [GHSA-3jxr-9vmj-r5cp](https://github.com/advisories/GHSA-3jxr-9vmj-r5cp) in brace-expansion
- Updated fast-uri to mitigate [CVE-2026-13676](https://nvd.nist.gov/vuln/detail/CVE-2026-13676) and [CVE-2026-16221](https://nvd.nist.gov/vuln/detail/CVE-2026-16221)
- Updated js-yaml to mitigate [CVE-2026-53550](https://nvd.nist.gov/vuln/detail/CVE-2026-53550) and [CVE-2026-59869](https://nvd.nist.gov/vuln/detail/CVE-2026-59869)
- Updated pytest to 9.1.1 to mitigate [CVE-2025-71176](https://nvd.nist.gov/vuln/detail/CVE-2025-71176)

## [2.9.6] - 2026-07-08
### Fixed
- Updated base python image to mitigate [GHSA-6v7p-g79w-8964](https://github.com/advisories/GHSA-6v7p-g79w-8964)

## [2.9.5] - 2026-06-11
### Fixed
- Updated base python image to mitigate [CVE-2026-45447](https://nvd.nist.gov/vuln/detail/CVE-2026-45447), [CVE-2026-45445](https://nvd.nist.gov/vuln/detail/CVE-2026-45445), [CVE-2026-34180](https://nvd.nist.gov/vuln/detail/CVE-2026-34180), [CVE-2026-42764](https://nvd.nist.gov/vuln/detail/CVE-2026-42764), [CVE-2026-7383](https://nvd.nist.gov/vuln/detail/CVE-2026-7383), [CVE-2026-9076](https://nvd.nist.gov/vuln/detail/CVE-2026-9076), [CVE-2026-42496](https://nvd.nist.gov/vuln/detail/CVE-2026-42496), [CVE-2026-42497](https://nvd.nist.gov/vuln/detail/CVE-2026-42497), [CVE-2026-9538](https://nvd.nist.gov/vuln/detail/CVE-2026-9538), [GHSA-897w-fcg9-f6xj](https://github.com/advisories/GHSA-897w-fcg9-f6xj), [GHSA-9277-mp7x-85jf](https://github.com/advisories/GHSA-9277-mp7x-85jf), [GHSA-65pc-fj4g-8rjx](https://github.com/advisories/GHSA-65pc-fj4g-8rjx)
- Updated idna to mitigate [CVE-2026-45409](https://nvd.nist.gov/vuln/detail/CVE-2026-45409)

## [2.9.4] - 2026-05-21
### Fixed
- Update base python image to mitigate [CVE-2026-4437](https://security-tracker.debian.org/tracker/CVE-2026-4437), [CVE-2026-4046](https://security-tracker.debian.org/tracker/CVE-2026-4046), [CVE-2026-4878](https://security-tracker.debian.org/tracker/CVE-2026-4878)

## [2.9.3] - 2026-05-18
### Fixed
- Updated aws-cdk-lib to 2.254.0 to mitigate [CVE-2026-6321](https://nvd.nist.gov/vuln/detail/CVE-2026-6321) and [CVE-2026-6322](https://nvd.nist.gov/vuln/detail/CVE-2026-6322) in fast-uri

## [2.9.2] - 2026-05-13
### Fixed
- Updated openssl to mitigate [CVE-2026-31789](https://nvd.nist.gov/vuln/detail/CVE-2026-31789), [CVE-2026-28390](https://nvd.nist.gov/vuln/detail/CVE-2026-28390), [CVE-2026-31790](https://nvd.nist.gov/vuln/detail/CVE-2026-31790), [CVE-2026-28389](https://nvd.nist.gov/vuln/detail/CVE-2026-28389), [CVE-2026-28388](https://nvd.nist.gov/vuln/detail/CVE-2026-28388), [CVE-2026-28387](https://nvd.nist.gov/vuln/detail/CVE-2026-28387), [CVE-2026-2673](https://nvd.nist.gov/vuln/detail/CVE-2026-2673)
- Updated urllib3 to 2.7.0 to mitigate [GHSA-qccp-gfcp-xxvc](https://github.com/advisories/GHSA-qccp-gfcp-xxvc) and [GHSA-mf9v-mfxr-j63j](https://github.com/advisories/GHSA-mf9v-mfxr-j63j)
- Updated aws-cdk-lib to 2.253.1 to mitigate [CVE-2026-33750](https://nvd.nist.gov/vuln/detail/CVE-2026-33750) in brace-expansion

## [2.9.1] - 2026-04-09
### Fixed
- Fixed KeyError for workspace_type when upgrading from v2.7.x to v2.9.0 due to missing field in existing DynamoDB records

## [2.9.0] - 2026-04-01
### Added
- Support for GeneralPurpose.4xlarge and GeneralPurpose.8xlarge WorkSpaces bundle types

### Changed
- Updated operational metrics data collection and documentation
- Upgraded Docker base image from Debian 12 (Bookworm) to Debian 13 (Trixie)
- Updated NOTICE.txt with missing transitive dependency attributions

### Fixed
- Updated requests to 2.33.1 to mitigate [CVE-2026-25645](https://nvd.nist.gov/vuln/detail/CVE-2026-25645)
- Updated handlebars to 4.7.9 to mitigate [CVE-2026-33937](https://nvd.nist.gov/vuln/detail/CVE-2026-33937), [CVE-2026-33938](https://nvd.nist.gov/vuln/detail/CVE-2026-33938), [CVE-2026-33940](https://nvd.nist.gov/vuln/detail/CVE-2026-33940), [CVE-2026-33941](https://nvd.nist.gov/vuln/detail/CVE-2026-33941), [GHSA-442j-39wm-28r2](https://github.com/advisories/GHSA-442j-39wm-28r2), [GHSA-7rx3-28cr-v5wh](https://github.com/advisories/GHSA-7rx3-28cr-v5wh)
- Updated flatted to 3.4.2 to mitigate [CVE-2026-33228](https://nvd.nist.gov/vuln/detail/CVE-2026-33228)
- Updated picomatch to mitigate [CVE-2026-33671](https://nvd.nist.gov/vuln/detail/CVE-2026-33671) and [CVE-2026-33672](https://nvd.nist.gov/vuln/detail/CVE-2026-33672)
- Updated path-to-regexp to 8.4.0 to mitigate [CVE-2024-45296](https://nvd.nist.gov/vuln/detail/CVE-2024-45296)
- Updated brace-expansion to mitigate [CVE-2025-5889](https://nvd.nist.gov/vuln/detail/CVE-2025-5889)

## [2.8.8] - 2026-03-17
### Fixed
- Updated flatted to 3.4.1 to mitigate [CVE-2026-32141](https://avd.aquasec.com/nvd/cve-2026-32141)

## [2.8.7] - 2026-03-04
### Fixed
- Updated package-lock.json to fix [CVE-2026-27903](https://avd.aquasec.com/nvd/cve-2026-27903) and [CVE-2026-27904](https://avd.aquasec.com/nvd/cve-2026-27904) in minimatch

## [2.8.6] - 2026-02-24
### Fixed
- Upgraded ESLint from v8 to v10, Jest from v29 to v30, and typescript-eslint to v8.56.1 to mitigate [CVE-2026-26996](https://avd.aquasec.com/nvd/2026/cve-2026-26996/) in minimatch

## [2.8.5] - 2026-02
### Fixed
- Updated openssl to mitigate [CVE-2025-15467](https://avd.aquasec.com/nvd/cve-2025-15467), [CVE-2025-69419](https://avd.aquasec.com/nvd/cve-2025-69419), [CVE-2025-69420](https://avd.aquasec.com/nvd/cve-2025-69420), [CVE-2025-69421](https://avd.aquasec.com/nvd/cve-2025-69421), [CVE-2026-22796](https://avd.aquasec.com/nvd/cve-2026-22796), [CVE-2025-69418](https://avd.aquasec.com/nvd/cve-2025-69418), [CVE-2025-68160](https://avd.aquasec.com/nvd/cve-2025-68160), [CVE-2026-22795](https://avd.aquasec.com/nvd/cve-2026-22795)


## [2.8.4] - 2026-01
### Fixed
- Updated aws-cdk-lib to version 2.210.0 to mitigate [CVE-2025-5889](https://avd.aquasec.com/nvd/cve-2025-5889) in brace-expansion
- Updated aws-cdk CLI to version 2.1033.0
- Updated urllib3 to mitigate [CVE-2026-21441](https://avd.aquasec.com/nvd/cve-2026-21441)
- Updated base python image to mitigate [CVE-2025-6020](https://avd.aquasec.com/nvd/cve-2025-6020), [CVE-2025-68973](https://avd.aquasec.com/nvd/cve-2025-68973), [CVE-2025-68146](https://avd.aquasec.com/nvd/cve-2025-68146), [CVE-2024-22365](https://avd.aquasec.com/nvd/cve-2024-22365)

## [2.8.3] - 2025-12
### Fixed
- Updated urllib3 to 2.6.1 to mitigate [CVE-2025-66471](https://avd.aquasec.com/nvd/cve-2025-66471) and [CVE-2025-66418](https://avd.aquasec.com/nvd/cve-2025-66418)

## [2.8.2] - 2025-11
### Fixed
- Updated openssl to mitigate [CVE-2025-9232](https://avd.aquasec.com/nvd/cve-2025-9232) and [CVE-2025-9230](https://avd.aquasec.com/nvd/cve-2025-9230)
- Updated js-yaml to mitigate [CVE-2025-64718](https://avd.aquasec.com/nvd/cve-2025-64718)

## [2.8.1] - 2025-09
### Fixed
- Updated the base python image in the Dockerfile to address package vulnerabilities

## [2.8.0] - 2025-07
### Added
- Support for standby workspaces identification and management
- Maintenance mode billing support for AUTO_STOP workspaces
- Billable hours increment cap to prevent abnormal usage spikes
- WorkspaceType column in usage reports to distinguish PRIMARY/STANDBY workspaces

### Removed
- AppRegistry application resources and components
- Associated AppRegistry tags and configurations

### Fixed
- Updated urllib3 to mitigate [CVE-2025-50181](https://avd.aquasec.com/nvd/cve-2025-50181), [CVE-2025-50182](https://avd.aquasec.com/nvd/cve-2025-50182)
- Updated requests to mitigate [CVE-2024-47081 ](https://avd.aquasec.com/nvd/cve-2024-47081)

## [2.7.7] - 2025-05
### Updated
- Update base python image to mitigate [CVE-2024-56406](https://nvd.nist.gov/vuln/detail/CVE-2024-56406)
- Upgraded aws-cdk-lib to version 2.189.1


## [2.7.6] - 2025-04
### Added
- Updated AppRegistry implementation to use tag-based approach instead of CFN-based association.

### Fixed
- Update base python image to mitigate [CVE-2025-0395](https://nvd.nist.gov/vuln/detail/CVE-2025-0395), [CVE-2024-12133](https://nvd.nist.gov/vuln/detail/CVE-2024-12133), [CVE-2024-12243](https://nvd.nist.gov/vuln/detail/CVE-2024-12243)

## [2.7.5] - 2025-01
### Fixed
- Updated aws-lambda-powertools from version 2.39.1 to 3.4.1
- Improved handling of workspace termination logic

## [2.7.4] - 2024-11
### Fixed
- Upgrade cross-spawn to mitigate [CVE-2024-21538](https://nvd.nist.gov/vuln/detail/CVE-2024-21538)
- Migrated from pip to poetry

## [2.7.3] - 2024-10
### Fixed
- Update base python image to mitigate [CVE-2024-45490](https://security-tracker.debian.org/tracker/CVE-2024-45490), [CVE-2024-45491](https://security-tracker.debian.org/tracker/CVE-2024-45491), [CVE-2024-45492](https://security-tracker.debian.org/tracker/CVE-2024-45492), [CVE-2023-7104](https://security-tracker.debian.org/tracker/CVE-2023-7104)

## [2.7.2] - 2024-09
### Fixed
- Some user sesssions not appearing in session table due to batchWrite API limit being reached

## [2.7.1] - 2024-08
### Added
- Security.md file

### Fixed
- Workspace analysis failing when pervious data is recorded in database but empty.
- Workspace analysis failing when timestamps from user connected data doesn't exist in other metric data.
- Workspace only reporting 24 hour period
- Workspace not reporting tags
- Updated micromatch to mitigate [CVE-2024-4067](https://avd.aquasec.com/nvd/2024/cve-2024-4067).

## [2.7.0] - 2024-07
### Added
- Workspace performance metrics
- DynamoDB tables for workspace data and for individual user sessions
- Auto-updating container image for most recent patches up to next minor release
- Private subnets for Fargate container
- Powertools logging
- Operational insights CloudWatch dashboard
- Support for G4DN workspaces

### Fixed
- sts token expired after one hour

## [2.6.6] - 2024-07
### Fixed
- Updated the base python image in the Dockerfile used to mitigate [CVE-2023-50387](https://security-tracker.debian.org/tracker/CVE-2023-50387), [CVE-2023-5678](https://security-tracker.debian.org/tracker/CVE-2023-5678), [CVE-2024-0727](https://security-tracker.debian.org/tracker/CVE-2024-0727), [CVE-2023-6129](https://security-tracker.debian.org/tracker/CVE-2023-6129) and several low severity vulnerabilities
- Updated braces to mitigate [CVE-2024-4068](https://nvd.nist.gov/vuln/detail/CVE-2024-4068).
- Updated IDNA to mitigate [CVE-2024-3651](https://nvd.nist.gov/vuln/detail/CVE-2024-3651).
- Updated urllib3 to mitigate [CVE-2024-37891](https://nvd.nist.gov/vuln/detail/CVE-2024-37891).
- Updated setuptools to mitigate [CVE-2024-6345](https://nvd.nist.gov/vuln/detail/CVE-2024-6345).
- Updated requests to mitigate [CVE-2024-35195](https://nvd.nist.gov/vuln/detail/CVE-2024-35195).
- Updated Certifi to mitigate [CVE-2024-39689](https://nvd.nist.gov/vuln/detail/CVE-2024-39689).
- Updated boto3, botocore, s3transfer to resolve conflicting dependencies.

## [2.6.5] - 2024-02
### Fixed
- Updated the base python image in the Dockerfile used to mitigate [CVE-2023-47038](https://security-tracker.debian.org/tracker/CVE-2023-47038).
- Update pip to mitigate [CVE-2023-5752](https://nvd.nist.gov/vuln/detail/CVE-2023-5752).
- Add dependency to route to mitigate race condition between internet gateway and the route to the internet gateway.

## [2.6.4] - 2023-10
 ### Fixed
 - Updated @babel/traverse to mitigate [CVE-2023-45133](https://github.com/aws-solutions/cost-optimizer-for-amazon-workspaces/pull/61)
 - Updated urllib3 to mitigate [CVE-2023-45803](https://github.com/aws-solutions/cost-optimizer-for-amazon-workspaces/pull/59)
 - Updated the base python image in the Dockerfile used to fix the following CVEs: [CVE-2023-29491](https://nvd.nist.gov/vuln/detail/CVE-2023-29491), [CVE-2023-4911](https://nvd.nist.gov/vuln/detail/CVE-2023-4911), [CVE-2023-36054](https://nvd.nist.gov/vuln/detail/CVE-2023-36054), [CVE-2023-3446](https://nvd.nist.gov/vuln/detail/CVE-2023-3446), [CVE-2023-3817](https://nvd.nist.gov/vuln/detail/CVE-2023-3817).

## [2.6.3] - 2023-09
 ### Fixed
 - Added the bugfix to skip the processing of the workspaces in error state.
 - Updated all the package versions to resolve security vulnerabilities.
 - Patch Certifi vulnerability. Removal of e-Tugra root certificate [CVE-2023-37920](https://github.com/advisories/GHSA-xqr8-7jwr-rhp7)
 - Patch Requests vulnerability. Leaking Proxy-Authorization headers [CVE-2023-32681](https://nvd.nist.gov/vuln/detail/CVE-2023-32681)
 - Patch aws-cdk-lib vulnerability. EKS overly permissive trust policies [CVE-2023-35165](https://nvd.nist.gov/vuln/detail/CVE-2023-35165)
 - Patch ECR base image vulnerabilities, fixing the following: [CVE-2023-2650](https://nvd.nist.gov/vuln/detail/CVE-2023-2650) [CVE-2022-29458](https://nvd.nist.gov/vuln/detail/CVE-2022-29458) [CVE-2022-3821](https://nvd.nist.gov/vuln/detail/CVE-2022-3821) [CVE-2023-0465](https://nvd.nist.gov/vuln/detail/CVE-2023-0465) [CVE-2022-4415](https://nvd.nist.gov/vuln/detail/CVE-2022-4415) [CVE-2023-0464](https://nvd.nist.gov/vuln/detail/CVE-2023-0464) [CVE-2023-0466](https://nvd.nist.gov/vuln/detail/CVE-2023-0466)
 - Updated the docker base image to the python 3.11.
 - Updated all the lambda runtimes to python 3.11.

## [2.6.2] - 2023-04
 ### Fixed
 - Changed the Object Ownership for logging bucket from 'Object writer' to 'Bucket owner enforced' to mitigate the impact caused by new S3 default settings.
 - Updated S3 bucket policy to support access logging.

## [2.6.1] - 2023-04
 ### Added
 - Added support to block customer misconfiguration for 'Terminate Unused Workspaces' feature. The feature will terminate workspaces only on the last day of the month to avoid accidental termination due to misconfiguration.

## [2.6.0] - 2023-03
 ### Added
 - Updated the solution to use CDK V2 to generate CloudFormation templates and support CDK deployments.
 - Updated the 'Terminate Workspace' feature to accept user input for number of months to check for before terminating unused workspaces.
 - Added a retention policy of 365 days to ECS logs to optimize the costs.

### Removed
- The CFN templates from the deployment folder as we are using CDK V2 to generate templates.

## [2.5.1] - 2023-01
 ### Fixed
 - Fixed vulnerabilities py [CVE-2022-42969](https://nvd.nist.gov/vuln/detail/CVE-2022-42969), pytest, requests, certifi [CVE-2022-23491](https://nvd.nist.gov/vuln/detail/CVE-2022-23491)

 ## [2.5] - 2022-08
 ### Added
 - Added support for AWS Organizations
 - Added VPC Endpoints for S3 and DynamoDB

 ## [2.4.1] - 2021-10
 - Fixed the bug to get all the workspaces in a directory

 ## [2.4] - 2021-09
 ### Fixed
 - Fixed the bug to correctly calculate billable hours if user disconnects workspace within autostop timeout

 ### Added
 - Feature to terminate unused workspaces
 - Generate aggregated reports
 - Feature to specify AWS Regions to monitor
 - Support for Gov cloud partition

 ## [2.3] - 2021-06
 ### Fixed
 - Fixed the bug to catch InvalidResourceException during the modify_workspace API Call
 - Fixed the bug to catch the Timeout error when sending solution metrics

 ### Added
 - Feature to support using existing VPC for ECS task
 - Calculate ADMIN_MAINTENANCE hours and add it to final billable hours
 - Added new columns to the daily report
 - Improved the accuracy to calculate billable hours

 ## [2.2.1] - 2020-04-22
 ### Fixed
 - Removed the the api call for describe_workspace_bundles to address the throttling issue
 - Changed the metric to calculate billable hours from "Stopped" to "UserConnected"

 ## [2.2.0] - 2019-11-12
 ### Added
- Made tagging case insensitive
- Removed duplicate handler in CF
