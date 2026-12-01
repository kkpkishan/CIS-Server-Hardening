# CIS Ubuntu 12.04 LTS Server Benchmark v1.1.0

[Back to index](../README.md)

## 1 Patching and Software Updates

<a id="rec-1-1"></a>

### 1.1 Install Updates, Patches and Additional Security Software (Not Scored)

*PDF pages 7-8*

> **Derived for automation** (not CIS text): packages update: apt-get

#### Profile Applicability

Level 1

#### Description

Periodically patches are released for included software either due to security flaws or to include additional functionality.

#### Rationale

Newer patches may contain security enhancements that would not be available through the latest full update. As a result, it is recommended that the latest software patches be used to take advantage of the latest functionality. As with any software installation, organizations need to determine if a given update meets their requirements and verify the compatibility and supportability of any additional software against the update revision that is selected.

#### Audit

Run the following commands to determine if there are packages to be updated:

```
# apt-get update
# apt-get --just-print upgrade
```

#### Remediation

Run the following command to update all packages on the system:

```
# apt-get upgrade
```
