# CIS SUSE Linux Enterprise Server 12 v1.0.0

[Back to index](../README.md)

## 1 Patching and Software Updates

<a id="rec-1-1"></a>

### 1.1 Install Updates, Patches and Additional Security Software (Not Scored)

*PDF pages 9-9*

> **Derived for automation** (not CIS text): packages update: zypper

#### Profile Applicability

  Level 1

#### Description

Periodically patches are released for included software either due to security flaws or to include additional functionality.  The `zypper` tool provides automatic package management functionality through terminal while `YaST` provides management in a graphical environment.

#### Rationale

Newer patches may contain security enhancements that would not be available through the latest full update. As a result, it is recommended that the latest software patches be used to take advantage of the latest functionality. As with any software installation, organizations need to determine if a given update meets their requirements and verify the compatibility and supportability of any additional software against the update revision that is selected.

#### Audit

Run the following command to determine if there are packages to be updated:

```
# zypper list-updates
```

#### Remediation

Run the following command to update all packages on the system:

```
# zypper update
```
