# CIS Microsoft Windows Server 2025 Benchmark v2.1.1

[Back to index](../README.md)

## 18 Administrative Templates (Computer)

This section contains computer-based recommendations from Group Policy Administrative Templates (ADMX).

## 18.1 Control Panel

This section contains recommendations for Control Panel settings.

This Group Policy section is provided by the Group Policy template `Windows.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

## 18.1.1 Personalization

This section contains recommendations for Control Panel personalization settings.

This Group Policy section is provided by the Group Policy template `ControlPanelDisplay.admx/adml` that is included with the Microsoft Windows 8.0 & Server 2012 (non-R2) Administrative Templates (or newer).

<a id="rec-18-1-1-1"></a>

### 18.1.1.1 Ensure 'Prevent enabling lock screen camera' is set to 'Enabled' (Automated)

*PDF pages 454-455*

> **Derived for automation** (not CIS text): Prevent enabling lock screen camera = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\Personalization:NoLockScreenCamera; REG_DWORD 1

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

Disables the lock screen camera toggle switch in PC Settings and prevents a camera from being invoked on the lock screen.

The recommended state for this setting is: `Enabled`.

#### Rationale

Disabling the lock screen camera extends the protection afforded by the lock screen to camera features.

#### Impact

If you enable this setting, users will no longer be able to enable or disable lock screen camera access in PC Settings, and the camera cannot be invoked on the lock screen.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\Personalization:NoLockScreenCamera
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Control Panel\Personalization\Prevent enabling lock screen camera
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `ControlPanelDisplay.admx/adml` that is included with the Microsoft Windows 8.1 & Server 2012 R2 Administrative Templates (or newer).

#### Default Value

Disabled. (Users can enable invocation of an available camera on the lock screen.)

#### References

1. GRID: MS-00000231

2. NIST SP 800-53:rev5:AC-11 b

3. NIST CSF 2.0: PR.DS

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-1-1-2"></a>

### 18.1.1.2 Ensure 'Prevent enabling lock screen slide show' is set to 'Enabled' (Automated)

*PDF pages 456-457*

> **Derived for automation** (not CIS text): Prevent enabling lock screen slide show = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\Personalization:NoLockScreenSlideshow; REG_DWORD 1

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

Disables the lock screen slide show settings in PC Settings and prevents a slide show from playing on the lock screen.

The recommended state for this setting is: `Enabled`.

#### Rationale

Disabling the lock screen slide show extends the protection afforded by the lock screen to slide show contents.

#### Impact

If you enable this setting, users will no longer be able to modify slide show settings in PC Settings, and no slide show will ever start.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\Personalization:NoLockScreenSlideshow
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Control Panel\Personalization\Prevent enabling lock screen slide show
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `ControlPanelDisplay.admx/adml` that is included with the Microsoft Windows 8.1 & Server 2012 R2 Administrative Templates (or newer).

#### Default Value

Disabled. (Users can enable a slide show that will run after they lock the machine.)

#### References

1. GRID: MS-00000232

2. NIST SP 800-53:rev5:AC-11 (1)

3. NIST CSF 2.0: PR.DS

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

## 18.1.2 Regional and Language Options

This section contains recommendation settings for Regional and Language Options.

This Group Policy section is provided by the Group Policy template `Globalization.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

## 18.1.2.1 Handwriting personalization

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

This Group Policy section is provided by the Group Policy template `Globalization.admx/adml` that is included with the Microsoft Windows 8.0 & Server 2012 (non-R2) Administrative Templates (or newer).

<a id="rec-18-1-2-2"></a>

### 18.1.2.2 Ensure 'Allow users to enable online speech recognition services' is set to 'Disabled' (Automated)

*PDF pages 459-460*

> **Derived for automation** (not CIS text): Allow users to enable online speech recognition services = Disabled; HKLM\SOFTWARE\Policies\Microsoft\InputPersonalization:AllowInputPersonalization; REG_DWORD 0

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy enables the automatic learning component of input personalization that includes speech, inking, and typing. Automatic learning enables the collection of speech and handwriting patterns, typing history, contacts, and recent calendar information. It is required for the use of Cortana. Some of this collected information may be stored on the user's OneDrive, in the case of inking and typing; some of the information will be uploaded to Microsoft to personalize speech.

The recommended state for this setting is: `Disabled`.

#### Rationale

If this setting is Enabled sensitive information could be stored in the cloud or sent to Microsoft.

#### Impact

Automatic learning of speech, inking, and typing stops and users cannot change its value via PC Settings.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0`.

```
HKLM\SOFTWARE\Policies\Microsoft\InputPersonalization:AllowInputPersonalization
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Control Panel\Regional and Language Options\Allow users to enable online speech recognition services
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `Globalization.admx/adml` that is included with the Microsoft Windows 10 RTM (version 1507) Administrative Templates (or newer).

**Note #2:** In older Microsoft Windows Administrative Templates, this setting was initially named Allow input personalization. It was renamed to Allow users to enable online speech recognition services starting with the Windows 10 v1809 & Server 2019 Administrative Templates.

#### Default Value

Enabled. (Automatic learning of speech, inking and typing is enabled, but users may change this value via PC Settings.)

#### References

1. GRID: MS-00000233

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.DS

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-1-3"></a>

### 18.1.3 Ensure 'Allow Online Tips' is set to 'Disabled' (Automated)

*PDF pages 461-462*

> **Derived for automation** (not CIS text): Allow Online Tips = Disabled; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\Explorer:AllowOnlineTips; REG_DWORD 0

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

This policy setting configures the retrieval of online tips and help for the Settings app.

The recommended state for this setting is: `Disabled`.

#### Rationale

In high-security environments, data must never be shared with third-parties without explicit consent, as it may contain sensitive information.

#### Impact

Settings will not contact Microsoft content services to retrieve tips and help content.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0`.

```
HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\Explorer:AllowOnlineTips
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Control Panel\Allow Online Tips
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `ControlPanel.admx/adml` that is included with the Microsoft Windows 10 version 1709 Administrative Templates (or newer).

#### Default Value

Enabled. (Settings will contact Microsoft content services to retrieve tips and help content.)

#### References

1. GRID: MS-00000230

2. NIST SP 800-53:rev5:AC-20 b

3. NIST CSF 2.0: PR.DS

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

## 18.2 Desktop

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

This Group Policy section is provided by the Group Policy template `Desktop.admx/adml` that is included with the Microsoft Windows 11 version 22H2 Administrative Templates v1.0 (or newer).

## 18.3 LAPS (legacy)

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

This older version of LAPS is still applicable to Windows Server 2016, which is not supported by the newer Windows LAPS.

This Group Policy section is provided by the Group Policy template `AdmPwd.admx/adml` that is included with older versions of the Microsoft Security Compliance Toolkit and Baselines. Regardless of Windows Operating System version, download the Security Baseline for Windows 11 22H2, which is the last Security Baseline to obtain the template.

Legacy Microsoft LAPS can be downloaded from Download LAPS from Official Microsoft Download Center.

## 18.4 MS Security Guide

This section contains recommendations for configuring additional settings from the MS Security Guide.

This Group Policy section is provided by the Group Policy template `SecGuide.admx/adml` that is available for download from the Microsoft Security Compliance Toolkit and Baselines website. Regardless of Windows Operating System version, download the latest Windows 11 Security Baseline to obtain the template.

<a id="rec-18-4-1"></a>

### 18.4.1 Ensure 'Apply UAC restrictions to local accounts on network logons' is set to 'Enabled' (MS only) (Automated)

*PDF pages 464-465*

> **Derived for automation** (not CIS text): Apply UAC restrictions to local accounts on network logons = Enabled; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:LocalAccountTokenFilterPolicy; REG_DWORD 0

#### Profile Applicability

- Level 1 - Member Server

#### Description

This setting controls whether local accounts can be used for remote administration via network logon (e.g., NET USE, connecting to C$, etc.). Local accounts are at high risk for credential theft when the same account and password is configured on multiple systems. Enabling this policy significantly reduces that risk.

**Enabled:** Applies UAC token-filtering to local accounts on network logons. Membership in powerful group such as Administrators is disabled and powerful privileges are removed from the resulting access token. This configures the `LocalAccountTokenFilterPolicy` registry value to `0`. This is the default behavior for Windows.

**Disabled:** Allows local accounts to have full administrative rights when authenticating via network logon, by configuring the `LocalAccountTokenFilterPolicy` registry value to `1`.

For more information about local accounts and credential theft, review the "Mitigating Pass-the-Hash (PtH) Attacks and Other Credential Theft Techniques" documents.

For more information about `LocalAccountTokenFilterPolicy`, see Microsoft Knowledge Base article 951016: Description of User Account Control and remote restrictions in Windows Vista.

The recommended state for this setting is: `Enabled`.

#### Rationale

Local accounts are at high risk for credential theft when the same account and password is configured on multiple systems. Ensuring this policy is Enabled significantly reduces that risk.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0`.

```
HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:LocalAccountTokenFilterPolicy
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\MS Security Guide\Apply UAC restrictions to local accounts on network logons
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`SecGuide.admx/adml`) is required - it is available from Microsoft at this link.

#### Default Value

Enabled. (UAC token-filtering is applied to local accounts on network logons. Membership in powerful groups such as Administrators and disabled and powerful privileges are removed from the resulting access token.)

#### References

1. GRID: MS-00000240

2. NIST SP 800-53:rev5:AC-6 (3)

3. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-4-2"></a>

### 18.4.2 Ensure 'Configure SMB v1 client driver' is set to 'Enabled: Disable driver (recommended)' (Automated)

*PDF pages 466-467*

> **Derived for automation** (not CIS text): Configure SMB v1 client driver = Enabled: Disable driver (recommended); HKLM\SYSTEM\CurrentControlSet\Services\mrxsmb10:Start; REG_DWORD 4

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This setting configures the start type for the Server Message Block version 1 (SMBv1) client driver service (`MRxSmb10`), which is recommended to be disabled.

The recommended state for this setting is: `Enabled: Disable driver` `(recommended)`.

**Note:** Do not, under any circumstances, configure this overall setting as `Disabled`, as doing so will delete the underlying registry entry altogether, which will cause serious problems.

#### Rationale

Since September 2016, Microsoft has strongly encouraged that SMBv1 be disabled and no longer used on modern networks, as it is a 30 year old design that is much more vulnerable to attacks then much newer designs such as SMBv2 and SMBv3.

More information on this can be found at the following links:

Stop using SMB1 | Storage at Microsoft

Disable SMB v1 in Managed Environments with Group Policy – "Stay Safe" Cyber Security Blog

Disabling SMBv1 through Group Policy – Microsoft Security Guidance blog

#### Impact

Some legacy OSes (e.g. Windows XP, Server 2003 or older), applications and appliances may no longer be able to communicate with the system once SMBv1 is disabled. We recommend careful testing be performed to determine the impact prior to configuring this as a widespread control, and where possible, remediate any incompatibilities found with the vendor of the incompatible system. Microsoft is also maintaining a thorough (although not comprehensive) list of known SMBv1 incompatibilities at this link: SMB1 Product Clearinghouse | Storage at Microsoft

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `4`.

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\mrxsmb10:Start
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: Disable driver (recommended)`:

```
Computer Configuration\Policies\Administrative Templates\MS Security Guide\Configure SMB v1 client driver
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`SecGuide.admx/adml`) is required - it is available from Microsoft at this link.

#### Default Value

**On Windows Server 2008 (non-R2), 2008 R2, and 2012 (non-R2):** Enabled: Manual start.

**On Windows Server 2012 R2 and Server 2016 (up to v1607):** Enabled: Automatic start.

**On Windows Server 2016 v1709 or newer:** Enabled: Disable driver.

#### References

1. GRID: MS-00000242

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-4-3"></a>

### 18.4.3 Ensure 'Configure SMB v1 server' is set to 'Disabled' (Automated)

*PDF pages 468-469*

> **Derived for automation** (not CIS text): Configure SMB v1 server = Disabled; HKLM\SYSTEM\CurrentControlSet\Services\LanmanServer\Parameters:SMB1; REG_DWORD 0

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This setting configures the server-side processing of the Server Message Block version 1 (SMBv1) protocol.

The recommended state for this setting is: `Disabled`.

#### Rationale

Since September 2016, Microsoft has strongly encouraged that SMBv1 be disabled and no longer used on modern networks, as it is a 30 year old design that is much more vulnerable to attacks then much newer designs such as SMBv2 and SMBv3.

More information on this can be found at the following links:

Stop using SMB1 | Storage at Microsoft

Disable SMB v1 in Managed Environments with Group Policy – "Stay Safe" Cyber Security Blog

Disabling SMBv1 through Group Policy – Microsoft Security Guidance blog

#### Impact

Some legacy OSes (e.g. Windows XP, Server 2003 or older), applications and appliances may no longer be able to communicate with the system once SMBv1 is disabled. We recommend careful testing be performed to determine the impact prior to configuring this as a widespread control, and where possible, remediate any incompatibilities found with the vendor of the incompatible system. Microsoft is also maintaining a thorough (although not comprehensive) list of known SMBv1 incompatibilities at this link: SMB1 Product Clearinghouse | Storage at Microsoft

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0`.

```
HKLM\SYSTEM\CurrentControlSet\Services\LanmanServer\Parameters:SMB1
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\MS Security Guide\Configure SMB v1 server
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`SecGuide.admx/adml`) is required - it is available from Microsoft at this link.

#### Default Value

**On Windows Server 2016 v1607 and older:** Enabled.

**On Windows Server 2016 v1709 or newer:** Disabled.

#### References

1. GRID: MS-00000243

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.IR-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-18-4-4"></a>

### 18.4.4 Ensure 'Enable Certificate Padding' is set to 'Enabled' (Automated)

*PDF pages 470-471*

> **Derived for automation** (not CIS text): Enable Certificate Padding = Enabled; HKLM\SOFTWARE\Microsoft\Cryptography\Wintrust\Config:EnableCertPaddingCheck; HKLM\SOFTWARE\Wow6432Node\Microsoft\Cryptography\Wintrust\Config:EnableCertPaddingCheck; REG_DWORD 1

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting configures whether the WinVerifyTrust function performs strict Windows Authenticode signature verification for Portable Executable files (PE files). If enabled, PE files will be considered "unsigned" if Windows identifies content in them that does not conform to the Authenticode specification.

The recommended state for this setting is: `Enabled`.

#### Rationale

A remote code execution vulnerability exists in the way that the WinVerifyTrust function handles Windows Authenticode signature verification for portable executable (PE) files. For more information on this vulnerability, visit CVE-2013-3900 - Security Update Guide

- Microsoft - WinVerifyTrust Signature Validation Vulnerability.

#### Impact

Microsoft recommends that installers are built to only extract content from validated portions of signed files. Some installers do not follow this guidance and therefore may be negatively impacted by this setting.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` or `REG_SZ` value of `1`.

```
HKLM\SOFTWARE\Microsoft\Cryptography\Wintrust\Config:EnableCertPaddingCheck
```

**32-bit subsystem on 64-bit OS**

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` or `REG_SZ` value of `1`.

```
HKLM\SOFTWARE\Wow6432Node\Microsoft\Cryptography\Wintrust\Config:EnableCertPaddingCheck
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\MS Security Guide\Enable Certificate Padding
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`SecGuide.admx/adml`) is required - it is available from Microsoft at this link.

#### Default Value

Disabled. (The WinVerifyTrust function does not perform strict Windows Authenticode signature verification for Portable Executable files (PE files).)

#### References

1. https://msrc.microsoft.com/update-guide/vulnerability/CVE-2013-3900

2. https://learn.microsoft.com/en-us/windows/win32/api/wintrust/nf-wintrust-winverifytrust

3. https://aaron-margosis.medium.com/enable-certificate-padding-check-reg-sz-or-reg-dword-675603f0790b

4. https://msrc.microsoft.com/update-guide/advisory/ADV2915720

5. GRID: MS-00000244

6. NIST SP 800-53:rev5:SI-7 (15)

7. NIST CSF 2.0: PR.DS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-4-5"></a>

### 18.4.5 Ensure 'Enable Structured Exception Handling Overwrite Protection (SEHOP)' is set to 'Enabled' (Automated)

*PDF pages 472-473*

> **Derived for automation** (not CIS text): Enable Structured Exception Handling Overwrite Protection (SEHOP) = Enabled; HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\kernel:DisableExceptionChainValidation; REG_DWORD 0

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

Windows includes support for Structured Exception Handling Overwrite Protection (SEHOP). We recommend enabling this feature to improve the security profile of the computer.

The recommended state for this setting is: `Enabled`.

#### Rationale

This feature is designed to block exploits that use the Structured Exception Handler (SEH) overwrite technique. This protection mechanism is provided at run-time. Therefore, it helps protect applications regardless of whether they have been compiled with the latest improvements, such as the /SAFESEH option.

#### Impact

After you enable SEHOP, existing versions of Cygwin, Skype, and Armadillo-protected applications may not work correctly.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0`.

```
HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\kernel:DisableExceptionChainValidation
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\MS Security Guide\Enable Structured Exception Handling Overwrite Protection (SEHOP)
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`SecGuide.admx/adml`) is required - it is available from Microsoft at this link.

More information is available at MSKB 956607: How to enable Structured Exception Handling Overwrite Protection (SEHOP) in Windows operating systems

#### Default Value

Disabled for 32-bit processes.

#### References

1. GRID: MS-00000245

2. NIST SP 800-53:rev5:SI-16

3. NIST CSF 2.0: PR.PS

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.5 Enable Anti-Exploitation Features<br>Enable anti-exploitation features on enterprise assets and software, where possible, such as Microsoft® Data Execution Prevention (DEP), Windows® Defender Exploit Guard (WDEG), or Apple® System Integrity Protection (SIP) and Gatekeeper™. |  | ● | ● |
| v7 | 8.3 Enable Operating System Anti-Exploitation Features/ Deploy Anti-Exploit Technologies<br>Enable anti-exploitation features such as Data Execution Prevention (DEP) or Address Space Layout Randomization (ASLR) that are available in an operating system or deploy appropriate toolkits that can be configured to apply protection to a broader set of applications and executables. |  | ● | ● |

<a id="rec-18-4-6"></a>

### 18.4.6 Ensure 'NetBT NodeType configuration' is set to 'Enabled: P-node (recommended)' (Automated)

*PDF pages 474-475*

> **Derived for automation** (not CIS text): NetBT NodeType configuration = Enabled: P-node (recommended); HKLM\SYSTEM\CurrentControlSet\Services\NetBT\Parameters:NodeType; REG_DWORD 2

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This setting determines which method NetBIOS over TCP/IP (NetBT) uses to register and resolve names. The available methods are:

- The B-node (broadcast) method only uses broadcasts.

- The P-node (point-to-point) method only uses name queries to a name server (WINS).

- The M-node (mixed) method broadcasts first, then queries a name server (WINS) if broadcast failed.

- The H-node (hybrid) method queries a name server (WINS) first, then broadcasts if the query failed.

The recommended state for this setting is: `Enabled: P-node (recommended)` (point-to-point).

**Note:** Resolution through LMHOSTS or DNS follows these methods. If the `NodeType` registry value is present, it overrides any `DhcpNodeType` registry value. If neither `NodeType` nor `DhcpNodeType` is present, the computer uses B-node (broadcast) if there are no WINS servers configured for the network, or H-node (hybrid) if there is at least one WINS server configured.

#### Rationale

In order to help mitigate the risk of NetBIOS Name Service (NBT-NS) poisoning attacks, setting the node type to P-node (point-to-point) will prevent the system from sending out NetBIOS broadcasts.

#### Impact

NetBIOS name resolution queries will require a defined and available WINS server for external NetBIOS name resolution. If a WINS server is not defined or not reachable, and the desired hostname is not defined in the local cache, local LMHOSTS or HOSTS files, NetBIOS name resolution will fail.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `2`.

```
HKLM\SYSTEM\CurrentControlSet\Services\NetBT\Parameters:NodeType
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: P-node (recommended)`:

```
Computer Configuration\Policies\Administrative Templates\MS Security Guide\NetBT NodeType configuration
```

**Note:** This change does not take effect until the computer has been restarted.

**Note #2:** This Group Policy path does not exist by default. An additional Group Policy template (`SecGuide.admx/adml`) is required - it is available from Microsoft at this link. Please note that this setting is **only** available in the Security baseline (FINAL) for Windows 10 v1903 and Windows Server v1903 (or newer) release of `SecGuide.admx/adml`, so if you previously downloaded this template, you may need to update it from a newer Microsoft baseline to get this new NetBT NodeType configuration setting.

#### Default Value

**If a WINS server is not configured in NIC properties:** B-node (broadcast only)

**If a WINS server is configured in NIC properties:** H-node (hybrid - point-to-point first, then broadcast)

#### References

1. GRID: MS-00000247

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

## 18.5 MSS (Legacy)

This section contains recommendations for the Microsoft Solutions for Security (MSS) settings.

This Group Policy section is provided by the Group Policy template `MSS-``legacy.admx/adml` that is available for download from the Microsoft Security Compliance Toolkit and Baselines website. Regardless of Windows Operating System version, download the latest Windows 11 Security Baseline to obtain the template.

<a id="rec-18-5-1"></a>

### 18.5.1 Ensure 'MSS: (AutoAdminLogon) Enable Automatic Logon' is set to 'Disabled' (Automated)

*PDF pages 477-478*

> **Derived for automation** (not CIS text): MSS: (AutoAdminLogon) Enable Automatic Logon = Disabled; HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon:AutoAdminLogon; REG_SZ 0

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This setting is separate from the Welcome screen feature in Windows XP and Windows Vista; if that feature is disabled, this setting is not disabled. If you configure a computer for automatic logon, anyone who can physically gain access to the computer can also gain access to everything that is on the computer, including any network or networks to which the computer is connected. Also, if you enable automatic logon, the password is stored in the registry in plaintext, and the specific registry key that stores this value is remotely readable by the Authenticated Users group.

For additional information, see Microsoft Knowledge Base article 324737: How to turn on automatic logon in Windows.

The recommended state for this setting is: `Disabled`.

#### Rationale

If you configure a computer for automatic logon, anyone who can physically gain access to the computer can also gain access to everything that is on the computer, including any network or networks that the computer is connected to. Also, if you enable automatic logon, the password is stored in the registry in plaintext. The specific registry key that stores this setting is remotely readable by the Authenticated Users group. As a result, this entry is appropriate only if the computer is physically secured and if you ensure that untrusted users cannot remotely see the registry.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_SZ` value of `0`.

```
HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon:AutoAdminLogon
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS: (AutoAdminLogon) Enable Automatic Logon
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is available from this TechNet blog post: The MSS settings – Microsoft Security Guidance blog

#### Default Value

Disabled.

#### References

1. GRID: MS-00000249

2. NIST SP 800-53:rev5:IA-2

3. NIST CSF 2.0: PR.AA-03

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

<a id="rec-18-5-2"></a>

### 18.5.2 Ensure 'MSS: (DisableIPSourceRouting IPv6) IP source routing protection level' is set to 'Enabled: Highest protection, source routing is completely disabled' (Automated)

*PDF pages 479-480*

> **Derived for automation** (not CIS text): MSS: (DisableIPSourceRouting IPv6) IP source routing protection level = Enabled: Highest protection, source routing is completely disabled; HKLM\SYSTEM\CurrentControlSet\Services\Tcpip6\Parameters:DisableIPSourceRouting; REG_DWORD 2

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

IP source routing is a mechanism that allows the sender to determine the IP route that a datagram should follow through the network.

The recommended state for this setting is: `Enabled: Highest protection,` `source routing is completely disabled`.

#### Rationale

A threat actor could use source routed packets to obscure their identity and location. Source routing allows a computer that sends a packet to specify the route that the packet takes.

#### Impact

All incoming source routed packets will be dropped.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `2`.

```
HKLM\SYSTEM\CurrentControlSet\Services\Tcpip6\Parameters:DisableIPSourceRouting
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: Highest protection, source routing is completely` `disabled`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS: (DisableIPSourceRouting IPv6) IP source routing protection level
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is available from this TechNet blog post: The MSS settings – Microsoft Security Guidance blog

#### Default Value

No additional protection, source routed packets are allowed.

#### References

1. GRID: MS-00000250

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-5-3"></a>

### 18.5.3 Ensure 'MSS: (DisableIPSourceRouting) IP source routing protection level' is set to 'Enabled: Highest protection, source routing is completely disabled' (Automated)

*PDF pages 481-482*

> **Derived for automation** (not CIS text): MSS: (DisableIPSourceRouting) IP source routing protection level = Enabled: Highest protection, source routing is completely disabled; HKLM\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters:DisableIPSourceRouting; REG_DWORD 2

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

IP source routing is a mechanism that allows the sender to determine the IP route that a datagram should take through the network. It is recommended to configure this setting to Not Defined for enterprise environments and to Highest Protection for high security environments to completely disable source routing.

The recommended state for this setting is: `Enabled: Highest protection,` `source routing is completely disabled`.

#### Rationale

A threat actor could use source routed packets to obscure their identity and location. Source routing allows a computer that sends a packet to specify the route that the packet takes.

#### Impact

All incoming source routed packets will be dropped.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `2`.

```
HKLM\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters:DisableIPSourceRouting
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: Highest protection, source routing is completely` `disabled`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS: (DisableIPSourceRouting) IP source routing protection level
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is available from this TechNet blog post: The MSS settings – Microsoft Security Guidance blog

#### Default Value

Medium, source routed packets ignored when IP forwarding is enabled.

#### References

1. GRID: MS-00000251

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-5-4"></a>

### 18.5.4 Ensure 'MSS: (EnableICMPRedirect) Allow ICMP redirects to override OSPF generated routes' is set to 'Disabled' (Automated)

*PDF pages 483-484*

> **Derived for automation** (not CIS text): MSS: (EnableICMPRedirect) Allow ICMP redirects to override OSPF generated routes = Disabled; HKLM\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters:EnableICMPRedirect; REG_DWORD 0

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

Internet Control Message Protocol (ICMP) redirects cause the IPv4 stack to plumb host routes. These routes override the Open Shortest Path First (OSPF) generated routes.

The recommended state for this setting is: `Disabled`.

#### Rationale

This behavior is expected. The problem is that the 10 minute time-out period for the ICMP redirect-plumbed routes temporarily creates a network situation in which traffic will no longer be routed properly for the affected host. Ignoring such ICMP redirects will limit the system's exposure to attacks that will impact its ability to participate on the network.

#### Impact

When Routing and Remote Access Service (RRAS) is configured as an autonomous system boundary router (ASBR), it does not correctly import connected interface subnet routes. Instead, this router injects host routes into the OSPF routes. However, the OSPF router cannot be used as an ASBR router, and when connected interface subnet routes are imported into OSPF the result is confusing routing tables with strange routing paths.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0`.

```
HKLM\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters:EnableICMPRedirect
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS: (EnableICMPRedirect) Allow ICMP redirects to override OSPF generated routes
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is available from this TechNet blog post: The MSS settings – Microsoft Security Guidance blog

#### Default Value

Enabled. (ICMP redirects can override OSPF-generated routes.)

#### References

1. GRID: MS-00000253

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-5-5"></a>

### 18.5.5 Ensure 'MSS: (KeepAliveTime) How often keep-alive packets are sent in milliseconds' is set to 'Enabled: 300,000 or 5 minutes' (Automated)

*PDF pages 485-486*

> **Derived for automation** (not CIS text): MSS: (KeepAliveTime) How often keep-alive packets are sent in milliseconds = Enabled: 300,000 or 5 minutes; HKLM\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters:KeepAliveTime; REG_DWORD 300000

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

This value controls how often TCP attempts to verify that an idle connection is still intact by sending a keep-alive packet. If the remote computer is still reachable, it acknowledges the keep-alive packet.

The recommended state for this setting is: `Enabled: 300,000 or 5 minutes`.

#### Rationale

A threat actor who is able to connect to network applications could establish numerous connections to cause a DoS condition.

#### Impact

Keep-alive packets are not sent by default by Windows. However, some applications may configure the TCP stack flag that requests keep-alive packets. For such configurations, you can lower this value from the default setting of two hours to five minutes to disconnect inactive sessions more quickly.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `300000`.

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters:KeepAliveTime
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: 300,000 or 5 minutes`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS: (KeepAliveTime) How often keep-alive packets are sent in milliseconds
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is available from this TechNet blog post: The MSS settings – Microsoft Security Guidance blog

#### Default Value

7,200,000 milliseconds or 120 minutes.

#### References

1. GRID: MS-00000254

2. NIST SP 800-53:rev5:SC-5 b

3. NIST CSF 2.0: PR.PS

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-5-6"></a>

### 18.5.6 Ensure 'MSS: (NoNameReleaseOnDemand) Allow the computer to ignore NetBIOS name release requests except from WINS servers' is set to 'Enabled' (Automated)

*PDF pages 487-488*

> **Derived for automation** (not CIS text): MSS: (NoNameReleaseOnDemand) Allow the computer to ignore NetBIOS name release requests except from WINS servers = Enabled; HKLM\SYSTEM\CurrentControlSet\Services\NetBT\Parameters:NoNameReleaseOnDemand; REG_DWORD 1

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

NetBIOS over TCP/IP is a network protocol that among other things provides a way to easily resolve NetBIOS names that are registered on Windows-based systems to the IP addresses that are configured on those systems. This setting determines whether the computer releases its NetBIOS name when it receives a name-release request.

The recommended state for this setting is: `Enabled`.

#### Rationale

The NetBT protocol is designed not to use authentication, and is therefore vulnerable to spoofing. Spoofing makes a transmission appear to come from a user other than the user who performed the action. A threat actor could exploit the unauthenticated nature of the protocol to send a name-conflict datagram to a target computer, which would cause the computer to relinquish its name and not respond to queries.

A threat actor could send a request over the network and query a computer to release its NetBIOS name. As with any change that could affect applications, it is recommended that you test this change in a non-production environment before you change the production environment.

The result of such an attack could be to cause intermittent connectivity issues on the target computer, or even to prevent the use of Network Neighborhood, domain logons, the NET SEND command, or additional NetBIOS name resolution.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SYSTEM\CurrentControlSet\Services\NetBT\Parameters:NoNameReleaseOnDemand
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS: (NoNameReleaseOnDemand) Allow the computer to ignore NetBIOS name release requests except from WINS servers
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is available from this TechNet blog post: The MSS settings – Microsoft Security Guidance blog

#### Default Value

Enabled.

#### References

1. GRID: MS-00000255

2. NIST SP 800-53:rev5:SC-5 a

3. NIST CSF 2.0: PR.IR-03

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-5-7"></a>

### 18.5.7 Ensure 'MSS: (PerformRouterDiscovery) Allow IRDP to detect and configure Default Gateway addresses' is set to 'Disabled' (Automated)

*PDF pages 489-490*

> **Derived for automation** (not CIS text): MSS: (PerformRouterDiscovery) Allow IRDP to detect and configure Default Gateway addresses = Disabled; HKLM\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters:PerformRouterDiscovery; REG_DWORD 0

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

This setting is used to enable or disable the Internet Router Discovery Protocol (IRDP), which allows the system to detect and configure default gateway addresses automatically as described in RFC 1256 on a per-interface basis.

The recommended state for this setting is: `Disabled`.

#### Rationale

A threat actor who has gained control of a computer on the same network segment could configure a computer on the network to impersonate a router. Other computers with IRDP enabled would then attempt to route their traffic through the already compromised computer.

#### Impact

Windows will not automatically detect and configure default gateway addresses on the computer.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0`.

```
HKLM\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters:PerformRouterDiscovery
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS: (PerformRouterDiscovery) Allow IRDP to detect and configure Default Gateway addresses
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is available from this TechNet blog post: The MSS settings – Microsoft Security Guidance blog

#### Default Value

Enable only if DHCP sends the Perform Router Discovery option.

#### References

1. GRID: MS-00000256

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-5-8"></a>

### 18.5.8 Ensure 'MSS: (SafeDllSearchMode) Enable Safe DLL search mode' is set to 'Enabled' (Automated)

*PDF pages 491-492*

> **Derived for automation** (not CIS text): MSS: (SafeDllSearchMode) Enable Safe DLL search mode = Enabled; HKLM\SYSTEM\CurrentControlSet\Control\Session Manager:SafeDllSearchMode; REG_DWORD 1

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

The DLL search order can be configured to search for DLLs that are requested by running processes in one of two ways:

- Search folders specified in the system path first, and then search the current working folder.

- Search current working folder first, and then search the folders specified in the system path.

When enabled, the registry value is set to 1. With a setting of 1, the system first searches the folders that are specified in the system path and then searches the current working folder. When disabled the registry value is set to 0 and the system first searches the current working folder and then searches the folders that are specified in the system path.

Applications will be forced to search for DLLs in the system path first. For applications that require unique versions of these DLLs that are included with the application, this entry could cause performance or stability problems.

The recommended state for this setting is: `Enabled`.

**Note:** More information on how Safe DLL search mode works is available at this link: Dynamic-Link Library Search Order - Windows applications | Microsoft Docs

#### Rationale

If a user unknowingly executes hostile code that was packaged with additional files that include modified versions of system DLLs, the hostile code could load its own versions of those DLLs and potentially increase the type and degree of damage the code can render.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SYSTEM\CurrentControlSet\Control\Session Manager:SafeDllSearchMode
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS: (SafeDllSearchMode) Enable Safe DLL search mode
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is available from this TechNet blog post: The MSS settings – Microsoft Security Guidance blog

#### Default Value

Enabled.

#### References

1. GRID: MS-00000257

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.PS

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.5 Enable Anti-Exploitation Features<br>Enable anti-exploitation features on enterprise assets and software, where possible, such as Microsoft® Data Execution Prevention (DEP), Windows® Defender Exploit Guard (WDEG), or Apple® System Integrity Protection (SIP) and Gatekeeper™. |  | ● | ● |
| v7 | 8.3 Enable Operating System Anti-Exploitation Features/ Deploy Anti-Exploit Technologies<br>Enable anti-exploitation features such as Data Execution Prevention (DEP) or Address Space Layout Randomization (ASLR) that are available in an operating system or deploy appropriate toolkits that can be configured to apply protection to a broader set of applications and executables. |  | ● | ● |

<a id="rec-18-5-9"></a>

### 18.5.9 Ensure 'MSS: (TcpMaxDataRetransmissions IPv6) How many times unacknowledged data is retransmitted' is set to 'Enabled: 3' (Automated)

*PDF pages 493-494*

> **Derived for automation** (not CIS text): MSS: (TcpMaxDataRetransmissions IPv6) How many times unacknowledged data is retransmitted = Enabled: 3; HKLM\SYSTEM\CurrentControlSet\Services\TCPIP6\Parameters:TcpMaxDataRetransmissions; REG_DWORD 3

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

This setting controls the number of times that TCP retransmits an individual data segment (non-connect segment) before the connection is aborted. The retransmission time-out is doubled with each successive retransmission on a connection. It is reset when responses resume. The base time-out value is dynamically determined by the measured round-trip time on the connection.

The recommended state for this setting is: `Enabled: 3`.

#### Rationale

A threat actor could exhaust a target computer's resources if it never sent any acknowledgment messages for data that was transmitted by the target computer.

#### Impact

TCP starts a retransmission timer when each outbound segment is passed to the IP. If no acknowledgment is received for the data in a given segment before the timer expires, then the segment is retransmitted up to three times.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `3`.

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\TCPIP6\Parameters:TcpMaxDataRetransmissions
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: 3`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS:(TcpMaxDataRetransmissions IPv6) How many times unacknowledged data is retransmitted
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is available from this TechNet blog post: The MSS settings – Microsoft Security Guidance blog

#### Default Value

5 times.

#### References

1. GRID: MS-00000259

2. NIST SP 800-53:rev5:SC-5 a

3. NIST CSF 2.0: PR.IR-03

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-5-10"></a>

### 18.5.10 Ensure 'MSS: (TcpMaxDataRetransmissions) How many times unacknowledged data is retransmitted' is set to 'Enabled: 3' (Automated)

*PDF pages 495-496*

> **Derived for automation** (not CIS text): MSS: (TcpMaxDataRetransmissions) How many times unacknowledged data is retransmitted = Enabled: 3; HKLM\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters:TcpMaxDataRetransmissions; REG_DWORD 3

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

This setting controls the number of times that TCP retransmits an individual data segment (non-connect segment) before the connection is aborted. The retransmission time-out is doubled with each successive retransmission on a connection. It is reset when responses resume. The base time-out value is dynamically determined by the measured round-trip time on the connection.

The recommended state for this setting is: `Enabled: 3`.

#### Rationale

A threat actor could exhaust a target computer's resources if it never sent any acknowledgment messages for data that was transmitted by the target computer.

#### Impact

TCP starts a retransmission timer when each outbound segment is passed to the IP. If no acknowledgment is received for the data in a given segment before the timer expires, then the segment is retransmitted up to three times.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `3`.

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters:TcpMaxDataRetransmissions
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: 3`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS:(TcpMaxDataRetransmissions) How many times unacknowledged data is retransmitted
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is available from this TechNet blog post: The MSS settings – Microsoft Security Guidance blog

#### Default Value

5 times.

#### References

1. GRID: MS-00000260

2. NIST SP 800-53:rev5:SC-5 a

3. NIST CSF 2.0: PR.IR-03

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-5-11"></a>

### 18.5.11 Ensure 'MSS: (WarningLevel) Percentage threshold for the security event log at which the system will generate a warning' is set to 'Enabled: 90% or less' (Automated)

*PDF pages 497-498*

> **Derived for automation** (not CIS text): MSS: (WarningLevel) Percentage threshold for the security event log at which the system will generate a warning = Enabled: 90% or less; HKLM\SYSTEM\CurrentControlSet\Services\Eventlog\Security:WarningLevel; REG_DWORD 90

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This setting can generate a security audit in the Security event log when the log reaches a user-defined threshold.

The recommended state for this setting is: `Enabled: 90% or less`.

**Note:** If log settings are configured to Overwrite events as needed or Overwrite events older than x days, this event will not be generated.

#### Rationale

If the Security log reaches 90 percent of its capacity and the computer has not been configured to overwrite events as needed, more recent events will not be written to the log. If the log reaches its capacity and the computer has been configured to shut down when it can no longer record events to the Security log, the computer will shut down and will no longer be available to provide network services.

#### Impact

An audit event will be generated when the Security log reaches the 90% percent full threshold (or whatever lower value may be set) unless the log is configured to overwrite events as needed.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `90`.

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Eventlog\Security:WarningLevel
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: 90% or less`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS: (WarningLevel) Percentage threshold for the security event log at which the system will generate a warning
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is available from this TechNet blog post: The MSS settings – Microsoft Security Guidance blog

#### Default Value

0%. (No warning event is generated.)

#### References

1. GRID: MS-00000261

2. NIST SP 800-53:rev5:AU-5 (1)

3. NIST CSF 2.0: PR.IR-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

## 18.6 Network

This section contains recommendations for network settings.

This Group Policy section is provided by the Group Policy template `Windows.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

## 18.6.1 Background Intelligent Transfer Service (BITS)

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

This Group Policy section is provided by the Group Policy template `Bits.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

## 18.6.2 BranchCache

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

This Group Policy section is provided by the Group Policy template `PeerToPeerCaching.admx/adml` that is included with the Microsoft Windows 7 & Server 2008 R2 Administrative Templates (or newer).

## 18.6.3 DirectAccess Client Experience Settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

This Group Policy section is provided by the Group Policy template `nca.admx/adml` that is included with the Microsoft 8.0 & Server 2012 (non-R2) Administrative Templates (or newer).

## 18.6.4 DNS Client

This section contains recommendations related to DNS Client.

This Group Policy section is provided by the Group Policy template `DnsClient.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

<a id="rec-18-6-4-1"></a>

### 18.6.4.1 Ensure 'Configure multicast DNS (mDNS) protocol' is set to 'Disabled' (Automated)

*PDF pages 500-501*

> **Derived for automation** (not CIS text): Configure multicast DNS (mDNS) protocol = Disabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\DNSClient:EnableMDNS; REG_DWORD 0

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines if the DNS client will perform name resolution over Multicast DNS (mDNS). mDNS performs local network name and service discoveries without the need for central DNS.

The recommended state for this setting is: `Disabled`.

#### Rationale

A threat actor can listen on a network over UDP port 5353 and respond to them, tricking the host into thinking that it knows the location of the requested system.

#### Impact

In the event DNS is unavailable a system will be unable to request it from other systems on the same subnet.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows NT\DNSClient:EnableMDNS
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\DNS Client\Configure multicast DNS (mDNS) protocol
```

**Note:** This Group Policy path is provided by the Group Policy template `DnsClient.admx/adml` that is included with the Microsoft Windows 11 version 24H2 Administrative Templates (or newer).

#### Default Value

Disabled. (The system will use locally configured settings.)

#### References

1. https://techcommunity.microsoft.com/blog/networkingblog/mdns-in-the-enterprise/3275777

2. https://www.wolfandco.com/resources/blog/penetration-testers-best-frienddns-llmnr-netbios-ns/

3. GRID: MS-00000574

4. NIST SP 800-53:rev5:CM-7 b

5. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-18-6-4-2"></a>

### 18.6.4.2 Ensure 'Configure NetBIOS settings' is set to 'Enabled: Disable NetBIOS name resolution on public networks' (Automated)

*PDF pages 502-503*

> **Derived for automation** (not CIS text): Configure NetBIOS settings = Enabled: Disable NetBIOS name resolution on public networks; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\DNSClient:EnableNetbios; REG_DWORD 0 or 2

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting specifies if the Domain Name System (DNS) client will perform name resolution over Network Basic Input/Output System (NetBIOS). NetBIOS is a legacy name resolution method for internal Microsoft networking that predates the use of DNS for that purpose (pre–Active Directory). Some legacy applications still require the use of NetBIOS for full functionality.

The recommended state for this setting is: `Enabled: Disable NetBIOS name` `resolution on public networks`. Configuring this setting to `Enabled:` `Disable NetBIOS name resolution` also conforms to the benchmark.

#### Rationale

NetBIOS does not perform authentication and can allow remote threat actors to cause a denial-of-service by sending spoofed Name Conflicts or Name Release datagrams. This is also known as "NetBIOS Name Server Protocol Spoofing". Preventing the use of NetBIOS on public networks reduces the attack surface.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0` or `2`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows NT\DNSClient:EnableNetbios
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: Disable NetBIOS name resolution on public networks`:

```
Computer Configuration\Policies\Administrative Templates\Network\DNS Client\Configure NetBIOS settings
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `DnsClient.admx/adml` that is included with the Microsoft Windows 11 version 22H2 Administrative Templates v1.0 (or newer).

#### Default Value

Enabled. (The DNS client will disable NetBIOS name resolution on public networks.)

#### References

1. GRID: MS-00000263

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.IR-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-18-6-4-3"></a>

### 18.6.4.3 Ensure 'Turn off default IPv6 DNS Servers' is set to 'Enabled' (Automated)

*PDF pages 504-505*

> **Derived for automation** (not CIS text): Turn off default IPv6 DNS Servers = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\DNSClient:DisableIPv6DefaultDnsServers; REG_DWORD 1

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

This policy setting controls whether the DNS client will use the default IPv6 DNS server addresses provided by Windows.

The recommended state for this setting is: `Enabled`.

#### Rationale

Since the vast majority of private enterprise managed networks have no need to utilize IPv6 (because they have access to private IPv4 addressing), disabling the use of IPv6 DNS server addresses removes a possible attack surface that is also harder to monitor the traffic on.

It is not recommended to use DNS servers that are controlled by an external entity without input from the organization’s IT department.

#### Impact

Default IPv6 DNS server addresses will not be utilized by Windows.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows NT\DNSClient:DisableIPv6DefaultDnsServers
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\DNS Client\Turn off default IPv6 DNS Servers
```

**Note:** This Group Policy path is provided by the Group Policy template `DnsClient.admx/adml` that is included with the Microsoft Windows 11 version 24H2 Administrative Templates (or newer).

#### Default Value

Disabled. (The default IPv6 DNS server addresses provided by Windows will be utilized.)

#### References

1. GRID: MS-00000575

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.PS-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-6-4-4"></a>

### 18.6.4.4 Ensure 'Turn off multicast name resolution' is set to 'Enabled' (Automated)

*PDF pages 506-507*

> **Derived for automation** (not CIS text): Turn off multicast name resolution = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\DNSClient:EnableMulticast; REG_DWORD 0

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Link-Local Multicast Name Resolution (LLMNR) is a secondary name resolution protocol. With LLMNR, queries are sent using multicast over a local network link on a single subnet from a client computer to another client computer on the same subnet that also has LLMNR enabled. LLMNR does not require a DNS server or DNS client configuration and provides name resolution in scenarios in which conventional DNS name resolution is not possible.

The recommended state for this setting is: `Enabled`.

#### Rationale

A threat actors can listen on a network for these LLMNR (UDP/5355) or NBT-NS (UDP/137) broadcasts and respond to them, tricking the host into thinking that it knows the location of the requested system.

**Note:** To completely mitigate local name resolution poisoning, in addition to this setting, the properties of each installed NIC should also be set to `Disable NetBIOS over` `TCP/IP` (on the WINS tab in the NIC properties). Unfortunately, there is no global setting to achieve this that automatically applies to all NICs - it is a per-NIC setting that varies with different NIC hardware installations.

#### Impact

In the event DNS is unavailable a system will be unable to request it from other systems on the same subnet.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows NT\DNSClient:EnableMulticast
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\DNS Client\Turn off multicast name resolution
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `DnsClient.admx/adml` that is included with the Microsoft Windows 8.0 & Server 2012 (non-R2) Administrative Templates (or newer).

#### Default Value

Disabled. (LLMNR will be enabled on all available network adapters.)

#### References

1. GRID: MS-00000264

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

## 18.6.5 Fonts

This section contains recommendations related to Fonts.

This Group Policy section is provided by the Group Policy template `GroupPolicy.admx/adml` that is included with the Microsoft Windows 10 version 1607 & Server 2016 Administrative Templates (or newer).

<a id="rec-18-6-5-1"></a>

### 18.6.5.1 Ensure 'Enable Font Providers' is set to 'Disabled' (Automated)

*PDF pages 509-510*

> **Derived for automation** (not CIS text): Enable Font Providers = Disabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\System:EnableFontProviders; REG_DWORD 0

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

This policy setting determines whether Windows is allowed to download fonts and font catalog data from an online font provider.

The recommended state for this setting is: `Disabled`.

#### Rationale

In an enterprise managed environment the IT department should be managing the changes to the system configuration, to ensure all changes are tested and approved.

#### Impact

Windows will not connect to an online font provider and will only enumerate locally-installed fonts.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\System:EnableFontProviders
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Fonts\Enable Font Providers
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `GroupPolicy.admx/adml` that is included with the Microsoft Windows 10 version 1607 & Server 2016 Administrative Templates (or newer).

#### Default Value

Enabled. (Fonts that are included in Windows but that are not stored locally will be downloaded on demand from an online font provider.)

#### References

1. GRID: MS-00000265

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

## 18.6.6 Hotspot Authentication

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

This Group Policy section is provided by the Group Policy template `hotspotauth.admx/adml` that is included with the Microsoft Windows 8.0 & Server 2012 (non-R2) Administrative Templates (or newer).

## 18.6.7 Lanman Server

This section contains recommendations related to Lanman Server.

This Group Policy section is provided by the Group Policy template `LanmanServer.admx/adml` that is included with the Microsoft Windows 7 & Server 2008 R2 Administrative Templates (or newer).

<a id="rec-18-6-7-1"></a>

### 18.6.7.1 Ensure 'Audit client does not support encryption' is set to 'Enabled' (Automated)

*PDF pages 512-513*

> **Derived for automation** (not CIS text): Audit client does not support encryption = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanServer:AuditClientDoesNotSupportEncryption; REG_DWORD 1

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether the Server Message Block (SMB) server will log events when the SMB client doesn't support encryption.

Enabling this will create event log entries in **Applications and Services** **Logs\Microsoft\Windows\SMBClient\Audit**, with Event ID **31998**.

The recommended state for this setting is: `Enabled`.

#### Rationale

Organizations should be aware of all unencrypted SMB traffic in their environment. Older SMB protocols that do not use encryption can make an environment susceptible to many types of attacks, including SMB interception attacks.

#### Impact

All SMB traffic that is unencrypted will be logged as an event.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanServer:AuditClientDoesNotSupportEncryption
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Lanman Server\Audit client does not support encryption
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `LanmanServer.admx/adml` that is included with the Microsoft Windows 11 version 24H2 Administrative Templates (or newer).

#### Default Value

Disabled. (The SMB server will not log the event.)

#### References

1. https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-interception-defense?tabs=group-policy

2. https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-signing-overview#smb-signing-and-encryption-auditing

3. GRID: MS-00000576

4. NIST SP 800-53:rev5:AU-2 c

5. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-18-6-7-2"></a>

### 18.6.7.2 Ensure 'Audit client does not support signing' is set to 'Enabled' (Automated)

*PDF pages 514-515*

> **Derived for automation** (not CIS text): Audit client does not support signing = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanServer:AuditClientDoesNotSupportSigning; REG_DWORD 1

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether the Server Message Block (SMB) server will log events when the SMB client doesn't support signing.

Enabling this will create event log entries in **Applications and Services** **Logs\Microsoft\Windows\SMBClient\Audit**, with Event ID **31999**.

The recommended state for this setting is: `Enabled`.

#### Rationale

Organizations should be aware of all unsigned SMB traffic in their environment. Older SMB protocols that do not use signing can make an environment susceptible to many types of attacks, including SMB interception attacks.

#### Impact

All SMB traffic that is unsigned will be logged as an event.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanServer:AuditClientDoesNotSupportSigning
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Lanman Server\Audit client does not support signing
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `LanmanServer.admx/adml` that is included with the Microsoft Windows 11 version 24H2 Administrative Templates (or newer).

#### Default Value

Disabled. (The SMB server will not log the event.)

#### References

1. https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-interception-defense?tabs=group-policy

2. https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-signing-overview#smb-signing-and-encryption-auditing

3. GRID: MS-00000577

4. NIST SP 800-53:rev5:AU-2 c

5. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-18-6-7-3"></a>

### 18.6.7.3 Ensure 'Audit insecure guest logon' is set to 'Enabled' (Automated)

*PDF pages 516-517*

> **Derived for automation** (not CIS text): Audit insecure guest logon = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanServer:AuditInsecureGuestLogon; REG_DWORD 1

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy determines whether the Server Message Block (SMB) server will log events when the client is logged on as guest account.

Enabling this will create event log entries in **Applications and Service** **Logs\Microsoft\Windows\SMBServer\Security**, with Event IDs **3023**, **31017**, **31018**, and **31022**.

The recommended state for this setting is: `Enabled`.

#### Rationale

Insecure guest logons can be used by file servers to allow unauthenticated access to shared folders.

#### Impact

All insecure guest logons will be logged as an event.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanServer:AuditInsecureGuestLogon
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Lanman Server\Audit insecure guest logon
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `LanmanServer.admx/adml` that is included with the Microsoft Windows 11 version 24H2 Administrative Templates (or newer).

#### Default Value

Disabled. (The SMB server will not log the event.)

#### References

1. https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-interception-defense?tabs=group-policy

2. GRID: MS-00000608

3. https://learn.microsoft.com/en-us/windows-server/storage/file-server/enable-insecure-guest-logons-smb2-and-smb3?tabs=group-policy#audit-insecure-guest-logons

4. NIST SP 800-53:rev5:AU-2 c

5. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-18-6-7-4"></a>

### 18.6.7.4 Ensure 'Enable authentication rate limiter' is set to 'Enabled' (Automated)

*PDF pages 518-519*

> **Derived for automation** (not CIS text): Enable authentication rate limiter = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanServer:EnableAuthRateLimiter; REG_DWORD 1

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy settings configures the Server Message Block (SMB) server authentication rate limiter. The authentication rate limiter is a feature of SMB that is designed to address brute force attacks.

The recommended state for this setting is: `Enabled`.

**Note:** This setting should be used in conjunction with the setting Set authentication rate limiter delay (milliseconds).

#### Rationale

Authentication rate limiter considerably reduces the risk of brute force attacks by implementing a 2-second delay (default) between each failed NTLM or PKU2U-based authentication attempt.

According to Microsoft, if a threat actor sends 300 brute force attempts per second from a client for 5 minutes which equals 90,000 passwords, the same number of attempts would now take 50 hours or more.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanServer:EnableAuthRateLimiter
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Lanman Server\Enable authentication rate limiter
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `LanmanServer.admx/adml` that is included with the Microsoft Windows 11 version 24H2 Administrative Templates (or newer).

#### Default Value

Enabled. (2 seconds.)

#### References

1. https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-interception-defense?tabs=group-policy

2. https://techcommunity.microsoft.com/blog/filecab/smb-authentication-rate-limiter-now-on-by-default-in-windows-insider/3634244

3. GRID: MS-00000579

4. NIST SP 800-53:rev5:AC-7 b

5. NIST CSF 2.0: PR.AA-03

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-6-7-5"></a>

### 18.6.7.5 Ensure 'Enable remote mailslots' is set to 'Disabled' (Automated)

*PDF pages 520-521*

> **Derived for automation** (not CIS text): Enable remote mailslots = Disabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\Bowser:EnableMailslots; REG_DWORD 0

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy settings controls whether the SMB server will use remote mailslots over the computer browser service. The remote mailslots protocol is an old, simple, unreliable, and insecure inter-process communication method.

The recommended state for this setting is: `Disabled`.

#### Rationale

Remote mailslots is a legacy protocol that uses SMBv1 to function. This protocol is linked to known vulnerabilities, such as denial-of-service, buffer overflow, and remote code execution attacks.

#### Impact

If the remote mailslots feature was in operation, it will no longer function.

**Warning:** This setting may interfere with Windows Clustering.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\Bowser:EnableMailslots
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Lanman Server\Enable remote mailslots
```

**Note:** A reboot is required after the setting is applied.

**Note #2:** This Group Policy path may not exist by default. It is provided by the Group Policy template `LanmanServer.admx/adml` that is included with the Microsoft Windows 11 version 24H2 Administrative Templates (or newer).

#### Default Value

Enabled. (The computer browser may still be working with remote mailslots enabled.)

#### References

1. https://techcommunity.microsoft.com/blog/filecab/the-beginning-of-the-end-of-remote-mailslots-as-part-of-windows-insider/3762048

2. GRID: MS-00000580

3. NIST SP 800-53:rev5:CM-7 b

4. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-18-6-7-6"></a>

### 18.6.7.6 Ensure 'Mandate the minimum version of SMB' is set to 'Enabled: 3.1.1' (Automated)

*PDF pages 522-523*

> **Derived for automation** (not CIS text): Mandate the minimum version of SMB = Enabled: 3.1.1; HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanServer:MinSmb2Dialect; REG_DWORD 785

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy settings controls the minimum version of Server Message Block (SMB) protocol that can be used on the system.

The recommended state for this setting is: `Enabled: 3.1.1`.

**Note:** This group policy setting does not prevent the use of SMBv1 if it is installed and enabled on the system. If the following recommendations are configured as prescribed in this benchmark, SMBv1 will be disabled on the system: Configure SMB v1 client driver and Configure SMB v1 server.

#### Rationale

The newer, more modern version of SMB (v3) is supported and available on all currently supported Microsoft Windows OSes. SMBv1 is no longer enabled by default due to its security risks, and although SMBv2 is more robust than v1, it does not support encryption like its successor.

#### Impact

If older legacy (unsupported) Windows OSes that do not support SMB v3.1.1 are present in the environment, this setting may affect backward compatibility with them. For example, Windows 8.1 and Windows Server 2012 R2 and older. This setting may also prevent third-party clients that do not support SMB v3.1.1 from connecting.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `785`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanServer:MinSmb2Dialect
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: 3.1.1`:

```
Computer Configuration\Policies\Administrative Templates\Network\Lanman Server\Mandate the minimum version of SMB
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `LanmanServer.admx/adml` that is included with the Microsoft Windows 11 version 24H2 Administrative Templates (or newer).

#### Default Value

Disabled. (SMB v2.0 or higher are enabled by default.)

#### References

1. GRID: MS-00000581

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-6-7-7"></a>

### 18.6.7.7 Ensure 'Set authentication rate limiter delay (milliseconds)' is set to 'Enabled: 2000' or more (Automated)

*PDF pages 524-525*

> **Derived for automation** (not CIS text): Set authentication rate limiter delay (milliseconds) = Enabled: 2000; HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanServer:InvalidAuthenticationDelayTimeInMs; REG_DWORD 2000 or more

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy settings configures the SMB server invalid authentication delay value in milliseconds.

The recommended state for this setting is: `Enabled: 2000` or more.

**Note:** This setting should be used in conjunction with the setting Enable authentication rate limiter.

#### Rationale

Authentication rate limiter considerably reduces the risk of brute force attacks by implementing a 2-second delay (default) between each failed NTLM or PKU2U-based authentication attempt.

According to Microsoft, if a threat actor sends 300 brute force attempts per second from a client for 5 minutes which equals 90,000 passwords, the same number of attempts would now take 50 hours or more.

#### Impact

None - 2,000 milliseconds (2 seconds) is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `2000` or more.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanServer:InvalidAuthenticationDelayTimeInMs
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: 2000` or more:

```
Computer Configuration\Policies\Administrative Templates\Network\Lanman Server\Set authentication rate limiter delay (milliseconds)
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `LanmanServer.admx/adml` that is included with the Microsoft Windows 11 version 24H2 Administrative Templates (or newer).

#### Default Value

Enabled. (2 seconds)

#### References

1. https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-interception-defense?tabs=group-policy

2. https://techcommunity.microsoft.com/blog/filecab/smb-authentication-rate-limiter-now-on-by-default-in-windows-insider/3634244

3. GRID: MS-00000582

4. NIST SP 800-53:rev5:AC-7 b

5. NIST CSF 2.0: PR.AA

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

## 18.6.8 Lanman Workstation

This section contains recommendations related to Lanman Workstation.

This Group Policy section is provided by the Group Policy template `LanmanWorkstation.admx/adml` that is included with the Microsoft Windows 10 RTM (version 1507) Administrative Templates (or newer).

<a id="rec-18-6-8-1"></a>

### 18.6.8.1 Ensure 'Audit insecure guest logon' is set to 'Enabled' (Automated)

*PDF pages 527-528*

> **Derived for automation** (not CIS text): Audit insecure guest logon = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanWorkstation:AuditInsecureGuestLogon; REG_DWORD 1

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy determines whether the Server Message Block (SMB) client will log events when the client is logged on as guest account.

Enabling this will create event log entries in **Applications and Service** **Logs\Microsoft\Windows\SMBClient\Security**, with Event IDs **3023**, **31017**, **31018**, and **31022**.

The recommended state for this setting is: `Enabled`.

#### Rationale

Insecure guest logons can be used by file servers to allow unauthenticated access to shared folders.

#### Impact

All insecure guest logons will be logged as an event.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanWorkstation:AuditInsecureGuestLogon
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Lanman Workstation\Audit insecure guest logon
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `LanmanWorkstation.admx/adml` that is included with the Microsoft Windows 11 version 24H2 Administrative Templates (or newer).

#### Default Value

Disabled. (The SMB client will not log the event.)

#### References

1. https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-interception-defense?tabs=group-policy

2. GRID: MS-00000578

3. https://learn.microsoft.com/en-us/windows-server/storage/file-server/enable-insecure-guest-logons-smb2-and-smb3?tabs=group-policy#audit-insecure-guest-logons

4. NIST SP 800-53:rev5:AU-2 c

5. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-18-6-8-2"></a>

### 18.6.8.2 Ensure 'Audit server does not support encryption' is set to 'Enabled' (Automated)

*PDF pages 529-530*

> **Derived for automation** (not CIS text): Audit server does not support encryption = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanWorkstation:AuditServerDoesNotSupportEncryption; REG_DWORD 1

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether the Server Message Block (SMB) client will log events when the SMB server doesn't support encryption.

Enabling this will create event log entries in **Applications and Services** **Logs\Microsoft\Windows\SMBServer\Audit**, with Event ID **3021**.

The recommended state for this setting is: `Enabled`.

#### Rationale

Organizations should be aware of all unencrypted SMB traffic in their environment. Older SMB protocols that do not use encryption can make an environment susceptible to many types of attacks, including SMB interception attacks.

#### Impact

All SMB traffic that is unencrypted will be logged as an event.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanWorkstation:AuditServerDoesNotSupportEncryption
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Lanman Workstation\Audit server does not support encryption
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `LanmanWorkstation.admx/adml` that is included with the Microsoft Windows 11 version 24H2 Administrative Templates (or newer).

#### Default Value

Disabled. (The SMB client will not log the event.)

#### References

1. https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-interception-defense?tabs=group-policy

2. https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-signing-overview#smb-signing-and-encryption-auditing

3. GRID: MS-00000609

4. NIST SP 800-53:rev5:AU-2 c

5. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-18-6-8-3"></a>

### 18.6.8.3 Ensure 'Audit server does not support signing' is set to 'Enabled' (Automated)

*PDF pages 531-532*

> **Derived for automation** (not CIS text): Audit server does not support signing = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanWorkstation:AuditServerDoesNotSupportSigning; REG_DWORD 1

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether the Server Message Block (SMB) client will log events when the SMB server doesn't support signing.

Enabling this will create event log entries in **Applications and Services** **Logs\Microsoft\Windows\SMBServer\Audit**, with Event ID **3022**.

The recommended state for this setting is: `Enabled`.

#### Rationale

Organizations should be aware of all unsigned SMB traffic in their environment. Older SMB protocols that do not use signing can make an environment susceptible to many types of attacks, including SMB interception attacks.

#### Impact

All SMB traffic that is unsigned will be logged as an event.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanWorkstation:AuditServerDoesNotSupportSigning
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Lanman Workstation\Audit server does not support signing
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `LanmanWorkstation.admx/adml` that is included with the Microsoft Windows 11 version 24H2 Administrative Templates (or newer).

#### Default Value

Disabled. (The SMB client will not log the event.)

#### References

1. https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-interception-defense?tabs=group-policy

2. https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-signing-overview#smb-signing-and-encryption-auditing

3. GRID: MS-00000610

4. NIST SP 800-53:rev5:AU-2 c

5. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-18-6-8-4"></a>

### 18.6.8.4 Ensure 'Enable insecure guest logons' is set to 'Disabled' (Automated)

*PDF pages 533-534*

> **Derived for automation** (not CIS text): Enable insecure guest logons = Disabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanWorkstation:AllowInsecureGuestAuth; REG_DWORD 0

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines if the SMB client will allow insecure guest logons to an SMB server.

The recommended state for this setting is: `Disabled`.

#### Rationale

Insecure guest logons are used by file servers to allow unauthenticated access to shared folders.

#### Impact

The SMB client will reject insecure guest logons. This was not originally the default behavior in older versions of Windows, but Microsoft changed the default behavior starting with Windows Server 2016 v1709: Guest access in SMB2 disabled by default in Windows 10 and Windows Server 2016

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanWorkstation:AllowInsecureGuestAuth
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled:`

```
Computer Configuration\Policies\Administrative Templates\Network\Lanman Workstation\Enable insecure guest logons
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `LanmanWorkstation.admx/adml` that is included with the Microsoft Windows 10 version 1511 Administrative Templates (or newer).

#### Default Value

**On Server 2016 RTM (v1607) or older:** Enabled. (The SMB client will allow insecure guest logons.)

**On Server 2016 v1709, Server 2019 or newer:** Disabled. (The SMB client will reject insecure guest logons.)

#### References

1. GRID: MS-00000266

2. NIST SP 800-53:rev5:SC-23

3. NIST CSF 2.0: PR.AA-03

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-6-8-5"></a>

### 18.6.8.5 Ensure 'Enable remote mailslots' is set to 'Disabled' (Automated)

*PDF pages 535-536*

> **Derived for automation** (not CIS text): Enable remote mailslots = Disabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\NetworkProvider:EnableMailslots; REG_DWORD 0

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy settings controls whether the SMB client will use remote mailslots over Multiple UNC Provider (MUP). The remote mailslots protocol is an old, simple, unreliable, and insecure inter-process communication method.

The recommended state for this setting is: `Disabled`.

#### Rationale

Remote mailslots is a legacy protocol that uses SMBv1 to function. This protocol is linked to known vulnerabilities, such as denial-of-service, buffer overflow, and remote code execution attacks.

#### Impact

If the remote mailslots feature was in operation, it will no longer function.

**Warning:** This setting may interfere with Windows Clustering.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\NetworkProvider:EnableMailslots
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Lanman Workstation\Enable remote mailslots
```

**Note:** A reboot is required after the setting is applied.

**Note #2:** This Group Policy path may not exist by default. It is provided by the Group Policy template `LanmanWorkstation.admx/adml` that is included with the Microsoft Windows 11 version 24H2 Administrative Templates (or newer).

#### Default Value

Enabled. (Remote mailslots may be allowed through MUP.)

#### References

1. https://techcommunity.microsoft.com/blog/filecab/the-beginning-of-the-end-of-remote-mailslots-as-part-of-windows-insider/3762048

2. GRID: MS-00000611

3. NIST SP 800-53:rev5:CM-7 b

4. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-6-8-6"></a>

### 18.6.8.6 Ensure 'Mandate the minimum version of SMB' is set to 'Enabled: 3.1.1' (Automated)

*PDF pages 537-538*

> **Derived for automation** (not CIS text): Mandate the minimum version of SMB = Enabled: 3.1.1; HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanWorkstation:MinSmb2Dialect; REG_DWORD 785

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy settings controls the minimum version of Server Message Block (SMB) protocol that can be used on the system.

The recommended state for this setting is: `Enabled: 3.1.1`.

**Note:** This group policy setting does not prevent the use of SMBv1 if it is installed and enabled on the system. If the following recommendations are configured as prescribed in this benchmark, SMBv1 will be disabled on the system: Configure SMB v1 client driver and Configure SMB v1 server.

#### Rationale

The newer, more modern version of SMB (v3) is supported and available on all currently supported Microsoft Windows OSes. SMBv1 is no longer enabled by default due to its security risks, and although SMBv2 is more robust than v1, it does not support encryption like its successor.

#### Impact

If older legacy (unsupported) Windows OSes that do not support SMB v3.1.1 are present in the environment, this setting may affect backward compatibility with them. For example, Windows 8.1 and Windows Server 2012 R2 and older. This setting may also affect connecting to third-party devices and appliances that do not support SMB v3.1.1.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `785`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanWorkstation:MinSmb2Dialect
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: 3.1.1`:

```
Computer Configuration\Policies\Administrative Templates\Network\Lanman Workstation\Mandate the minimum version of SMB
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `LanmanWorkstation.admx/adml` that is included with the Microsoft Windows 11 version 24H2 Administrative Templates (or newer).

#### Default Value

Disabled. (SMB v2.0 or higher are enabled by default.)

#### References

1. GRID: MS-00000612

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-6-8-7"></a>

### 18.6.8.7 Ensure 'Require Encryption' is set to 'Enabled' (Automated)

*PDF pages 539-540*

> **Derived for automation** (not CIS text): Require Encryption = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanWorkstation:RequireEncryption; REG_DWORD 1

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls whether the SMB client will require encryption.

The recommended state for this setting is: `Enabled`.

**Warning:** The SMB server must support and have SMB encryption enabled (requires SMB v3.0 or newer).

#### Rationale

The newer, more modern version of SMB (v3) is supported and available on all currently supported Microsoft Windows OSes. SMBv1 is no longer enabled by default due to its security risks, and although SMBv2 is more robust than v1, it does not support encryption like its successor.

#### Impact

If older legacy (unsupported) Windows OSes that do not support encryption are present in the environment, this setting may affect backward compatibility with them. For example, Windows 7 and Windows Server 2008 R2 and older. This setting may also affect connecting to third-party devices and appliances that do not support SMB v3.0.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\LanmanWorkstation:RequireEncryption
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Lanman Workstation\Require Encryption
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `LanmanWorkstation.admx/adml` that is included with the Microsoft Windows 11 version 24H2 Administrative Templates (or newer).

#### Default Value

Disabled. (The SMB client will not require encryption. However, SMB encryption may still be required by the server.)

#### References

1. GRID: MS-00000613

2. NIST SP 800-53:rev5:SC-8 (1)

3. NIST CSF 2.0: PR.DS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

## 18.6.9 Link-Layer Topology Discovery

This section contains recommendations for Link-Layer Topology Discovery settings.

This Group Policy section is provided by the Group Policy template `LinkLayerTopologyDiscovery.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

<a id="rec-18-6-9-1"></a>

### 18.6.9.1 Ensure 'Turn on Mapper I/O (LLTDIO) driver' is set to 'Disabled' (Automated)

*PDF pages 542-543*

> **Derived for automation** (not CIS text): Turn on Mapper I/O (LLTDIO) driver = Disabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\LLTD:AllowLLTDIOOnDomain HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\LLTD:AllowLLTDIOOnPublicNet HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\LLTD:EnableLLTDIO HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\LLTD:ProhibitLLTDIOOnPrivateNet; REG_DWORD 0

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

This policy setting changes the operational behavior of the Mapper I/O network protocol driver.

LLTDIO allows a computer to discover the topology of a network it's connected to. It also allows a computer to initiate Quality-of-Service requests such as bandwidth estimation and network health analysis.

The recommended state for this setting is: `Disabled`.

#### Rationale

To help protect from potentially discovering and connecting to unauthorized devices, this setting should be disabled to prevent responding to network traffic for network topology discovery.

#### Impact

Some real-time applications could have issues with short network disconnections. For more information visit: Network disconnection after configuring the LLTDIO and RSPNDR group policy objects - Windows Server | Microsoft Learn.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry locations with a `REG_DWORD` value of `0`.

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\LLTD:AllowLLTDIOOnDomain HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\LLTD:AllowLLTDIOOnPublicNet HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\LLTD:EnableLLTDIO HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\LLTD:ProhibitLLTDIOOnPrivateNet
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Link-Layer Topology Discovery\Turn on Mapper I/O (LLTDIO) driver
```

**Note:** This Group Policy path is provided by the Group Policy template `LinkLayerTopologyDiscovery.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

#### Default Value

Disabled. (The Mapper I/O (LLTDIO) network protocol driver is turned off.)

#### References

1. GRID: MS-00000267

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-6-9-2"></a>

### 18.6.9.2 Ensure 'Turn on Responder (RSPNDR) driver' is set to 'Disabled' (Automated)

*PDF pages 544-545*

> **Derived for automation** (not CIS text): Turn on Responder (RSPNDR) driver = Disabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\LLTD:AllowRspndrOnDomain HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\LLTD:AllowRspndrOnPublicNet HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\LLTD:EnableRspndr HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\LLTD:ProhibitRspndrOnPrivateNet; REG_DWORD 0

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

This policy setting changes the operational behavior of the Responder network protocol driver.

The Responder allows a computer to participate in Link Layer Topology Discovery requests so that it can be discovered and located on the network. It also allows a computer to participate in Quality-of-Service activities such as bandwidth estimation and network health analysis.

The recommended state for this setting is: `Disabled`.

#### Rationale

To help protect from potentially discovering and connecting to unauthorized devices, this setting should be disabled to prevent responding to network traffic for network topology discovery.

#### Impact

Some real-time applications could have issues with short network disconnections. For more information visit: Network disconnection after configuring the LLTDIO and RSPNDR group policy objects - Windows Server | Microsoft Learn.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry locations with a `REG_DWORD` value of `0`.

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\LLTD:AllowRspndrOnDomain HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\LLTD:AllowRspndrOnPublicNet HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\LLTD:EnableRspndr HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\LLTD:ProhibitRspndrOnPrivateNet
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Link-Layer Topology Discovery\Turn on Responder (RSPNDR) driver
```

**Note:** This Group Policy path is provided by the Group Policy template `LinkLayerTopologyDiscovery.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

#### Default Value

Disabled. (The Responder (RSPNDR) network protocol driver is turned off.)

#### References

1. GRID: MS-00000268

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.IR-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

## 18.6.10 Microsoft Peer-to-Peer Networking Services

This section contains recommendations for Microsoft Peer-to-Peer Networking Services settings.

This Group Policy section is provided by the Group Policy template `P2P-``pnrp.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

## 18.6.10.1 Peer Name Resolution Protocol

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

This Group Policy section is provided by the Group Policy template `P2P-``pnrp.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

<a id="rec-18-6-10-2"></a>

### 18.6.10.2 Ensure 'Turn off Microsoft Peer-to-Peer Networking Services' is set to 'Enabled' (Automated)

*PDF pages 547-548*

> **Derived for automation** (not CIS text): Turn off Microsoft Peer-to-Peer Networking Services = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Peernet:Disabled; REG_DWORD 1

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

The Peer Name Resolution Protocol (PNRP) allows for distributed resolution of a name to an IPv6 address and port number. The protocol operates in the context of clouds. A cloud is a set of peer computers that can communicate with each other by using the same IPv6 scope.

Peer-to-Peer protocols allow for applications in the areas of RTC, collaboration, content distribution and distributed processing.

The recommended state for this setting is: `Enabled`.

#### Rationale

This setting enhances the security of the environment and reduces the overall risk exposure related to peer-to-peer networking.

#### Impact

Microsoft Peer-to-Peer Networking Services are turned off in their entirety, and all applications dependent on them will stop working.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Peernet:Disabled
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Microsoft Peer-to-Peer Networking Services\Turn off Microsoft Peer-to-Peer Networking Services
```

**Note:** This Group Policy path is provided by the Group Policy template `P2P-``pnrp.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

#### Default Value

Disabled. (Peer-to-peer protocols are turned on.)

#### References

1. GRID: MS-00000269

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

## 18.6.11 Network Connections

This section contains recommendations for Network Connections settings.

This Group Policy section is provided by the Group Policy template `NetworkConnections.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

## 18.6.11.1 Windows Defender Firewall (formerly Windows Firewall)

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

This Group Policy section is provided by the Group Policy template `WindowsFirewall.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

**Note:** This section was initially named Windows Firewall but was renamed by Microsoft to Windows Defender Firewall starting with the Microsoft Windows 10 version 1709 Administrative Templates.

<a id="rec-18-6-11-2"></a>

### 18.6.11.2 Ensure 'Prohibit installation and configuration of Network Bridge on your DNS domain network' is set to 'Enabled' (Automated)

*PDF pages 550-551*

> **Derived for automation** (not CIS text): Prohibit installation and configuration of Network Bridge on your DNS domain network = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\Network Connections:NC_AllowNetBridge_NLA; REG_DWORD 0

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

You can use this procedure to control a user's ability to install and configure a Network Bridge.

The recommended state for this setting is: `Enabled`.

#### Rationale

The Network Bridge setting, if enabled, allows users to create a Layer 2 Media Access Control (MAC) bridge, enabling them to connect two or more physical network segments together. A Network Bridge thus allows a computer that has connections to two different networks to share data between those networks.

In an enterprise managed environment, where there is a need to control network traffic to only authorized paths, allowing users to create a Network Bridge increases the risk and attack surface from the bridged network.

#### Impact

Users cannot create or configure a Network Bridge.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\Network Connections:NC_AllowNetBridge_NLA
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Network Connections\Prohibit installation and configuration of Network Bridge on your DNS domain network
```

**Note:** This Group Policy path is provided by the Group Policy template `NetworkConnections.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

#### Default Value

Disabled. (Users are able create and modify the configuration of Network Bridges. Membership in the local Administrators group, or equivalent, is the minimum required to complete this procedure.)

#### References

1. GRID: MS-00000270

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.IR-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-6-11-3"></a>

### 18.6.11.3 Ensure 'Prohibit use of Internet Connection Sharing on your DNS domain network' is set to 'Enabled' (Automated)

*PDF pages 552-553*

> **Derived for automation** (not CIS text): Prohibit use of Internet Connection Sharing on your DNS domain network = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\Network Connections:NC_ShowSharedAccessUI; REG_DWORD 0

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

Although this "legacy" setting traditionally applied to the use of Internet Connection Sharing (ICS) in Windows 2000, Windows XP & Server 2003, this setting now freshly applies to the Mobile Hotspot feature in Windows 10 & Server 2016.

The recommended state for this setting is: `Enabled`.

#### Rationale

Non-administrators should not be able to turn on the Mobile Hotspot feature and open their Internet connectivity up to nearby mobile devices.

#### Impact

Mobile Hotspot cannot be enabled or configured by Administrators and non-Administrators alike.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\Network Connections:NC_ShowSharedAccessUI
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Network Connections\Prohibit use of Internet Connection Sharing on your DNS domain network
```

**Note:** This Group Policy path is provided by the Group Policy template `NetworkConnections.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

#### Default Value

Disabled. (All users are allowed to turn on Mobile Hotspot.)

#### References

1. GRID: MS-00000271

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.IR-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-18-6-11-4"></a>

### 18.6.11.4 Ensure 'Require domain users to elevate when setting a network's location' is set to 'Enabled' (Automated)

*PDF pages 554-555*

> **Derived for automation** (not CIS text): Require domain users to elevate when setting a network's location = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\Network Connections:NC_StdDomainUserSetLocation; REG_DWORD 1

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether to require domain users to elevate when setting a network's location.

The recommended state for this setting is: `Enabled`.

#### Rationale

Allowing regular users to set a network location increases the risk and attack surface.

#### Impact

Domain users must elevate when setting a network's location.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\Network Connections:NC_StdDomainUserSetLocation
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Network Connections\Require domain users to elevate when setting a network's location
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `NetworkConnections.admx/adml` that is included with the Microsoft Windows 7 & Server 2008 R2 Administrative Templates (or newer).

#### Default Value

Disabled. (Users can set a network's location without elevating.)

#### References

1. GRID: MS-00000272

2. NIST SP 800-53:rev5:AC-6 (10)

3. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

## 18.6.12 Network Connectivity Status Indicator

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

This Group Policy section is provided by the Group Policy template `NCSI.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

## 18.6.13 Network Isolation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

This Group Policy section is provided by the Group Policy template `NetworkIsolation.admx/adml` that is included with the Microsoft Windows 8.0 & Server 2012 (non-R2) Administrative Templates (or newer).

## 18.6.14 Network Provider

This section contains recommendations for Network Provider settings.

This Group Policy section is provided by the Group Policy template `NetworkProvider.admx/adml` that is included with the MS15-011 / MSKB 3000483 security update and the Microsoft Windows 10 RTM (version 1507) Administrative Templates (or newer).

<a id="rec-18-6-14-1"></a>

### 18.6.14.1 Ensure 'Hardened UNC Paths' is set to 'Enabled, with "Require Mutual Authentication", "Require Integrity", and "Require Privacy" set for all NETLOGON and SYSVOL shares' (Automated)

*PDF pages 557-560*

> **Derived for automation** (not CIS text): Hardened UNC Paths = Enabled, with "Require Mutual Authentication", "Require Integrity", and "Require Privacy" set for all NETLOGON and SYSVOL shares; HKLM\SOFTWARE\Policies\Microsoft\Windows\NetworkProvider\HardenedPaths:\\*\NETLOGON HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\NetworkProvider\HardenedPaths:\\*\SYSVOL; REG_SZ RequireMutualAuthentication=1, RequireIntegrity=1, RequirePrivacy=1

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting configures secure access to Universal Naming Convention (UNC) paths. UNC paths identify network resources using a specific notation. These names consist of three parts: a host device name, a share name, and an optional file path.

The recommended state for this setting is: `Enabled, with "Require Mutual` `Authentication", "Require Integrity", and "Require Privacy" set` `for all NETLOGON and SYSVOL shares`.

#### Rationale

In February 2015, Microsoft released a new control mechanism to mitigate a remote code execution vulnerability (MS15-011 / MSKB 3000483) in how Group Policy receives and applies connection data when a domain-joined system connects to a domain controller. A threat actor who successfully exploits this vulnerability could take complete control of the affected system. They could then install programs, view, change, or delete data, or create new accounts with full user rights. Users whose accounts are configured to have fewer user rights on the system could be less affected than users who operate with administrative user rights.

MS15-011 / MSKB 3000483 requires both the installation of the new security update and also the deployment of specific group policy settings to all computers on the domain from Windows Vista / Server 2008 (non-R2) or newer (the associated security patch to enable this feature was not released for Server 2003). A new group policy template (`NetworkProvider.admx/adml`) was also provided with the security update.

Once the new GPO template is in place, the following are the minimum requirements to remediate the Group Policy security risk:

`\\*\NETLOGON RequireMutualAuthentication=1, RequireIntegrity=1,` `RequirePrivacy=1`

`\\*\SYSVOL RequireMutualAuthentication=1, RequireIntegrity=1,` `RequirePrivacy=1`

**Note:** A reboot may be required after the setting is applied to a client machine to access the above paths.

Additional guidance on the deployment of this security setting is available from the Microsoft Premier Field Engineering (PFE) Platforms TechNet Blog here: Guidance on Deployment of MS15-011 and MS15-014.

#### Impact

Windows only allows access to the specified UNC paths after fulfilling additional security requirements.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry locations with a `REG_SZ` value of `RequireMutualAuthentication=1, RequireIntegrity=1,` `RequirePrivacy=1`.

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\NetworkProvider\HardenedPaths:\\*\NETLOGON HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\NetworkProvider\HardenedPaths:\\*\SYSVOL
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled` with the following paths configured, at a minimum:

`\\*\NETLOGON RequireMutualAuthentication=1, RequireIntegrity=1,` `RequirePrivacy=1 \\*\SYSVOL RequireMutualAuthentication=1,` `RequireIntegrity=1, RequirePrivacy=1`

```
Computer Configuration\Policies\Administrative Templates\Network\Network Provider\Hardened UNC Paths
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`NetworkProvider.admx/adml`) is required - it is included with the MS15-011 / MSKB 3000483 security update or with the Microsoft Windows 10 RTM (version 1507) Administrative Templates (or newer).

#### Default Value

Disabled. (No UNC paths are hardened.)

#### References

1. GRID: MS-00000273

2. NIST SP 800-53:rev5:SC-8 (1)

3. NIST CSF 2.0: PR.DS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

## 18.6.15 Offline Files

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

This Group Policy section is provided by the Group Policy template `OfflineFiles.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

## 18.6.16 QoS Packet Scheduler

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

This Group Policy section is provided by the Group Policy template `QOS.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

## 18.6.17 SNMP

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

This Group Policy section is provided by the Group Policy template `Snmp.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

## 18.6.18 SSL Configuration Settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

This Group Policy section is provided by the Group Policy template `CipherSuiteOrder.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

## 18.6.19 TCPIP Settings

This section contains TCP/IP configuration settings.

This Group Policy section is provided by the Group Policy template `tcpip.admx/adml` that is included with the Microsoft Windows 7 & Server 2008 R2 Administrative Templates (or newer).

## 18.6.19.1 IPv6 Transition Technologies

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

This Group Policy section is provided by the Group Policy template `tcpip.admx/adml` that is included with the Microsoft Windows 7 & Server 2008 R2 Administrative Templates (or newer).

## 18.6.19.2 Parameters

This section contains TCP/IP parameter configuration settings.

This Group Policy section is provided by the Group Policy template `tcpip.admx/adml` that is included with the Microsoft Windows 7 & Server 2008 R2 Administrative Templates (or newer).

<a id="rec-18-6-19-2-1"></a>

### 18.6.19.2.1 Disable IPv6 (Ensure TCPIP6 Parameter 'DisabledComponents' is set to '0xff (255)') (Automated)

*PDF pages 563-564*

> **Derived for automation** (not CIS text): DisabledComponents = 0xff (255); HKLM\SYSTEM\CurrentControlSet\Services\TCPIP6\Parameters:DisabledComponents; REG_DWORD 255

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

Internet Protocol version 6 (IPv6) is a set of protocols that computers use to exchange information over the Internet and over home and business networks. IPv6 allows for many more IP addresses to be assigned than IPv4 did. Older networking, hosts and operating systems may not support IPv6 natively.

The recommended state for this setting is: `DisabledComponents - 0xff (255)`.

#### Rationale

Since the vast majority of private enterprise managed networks have no need to utilize IPv6 (because they have access to private IPv4 addressing), disabling IPv6 components removes a possible attack surface that is also harder to monitor the traffic on. As a result, we recommend configuring IPv6 to a Disabled state when it is not needed.

Configuring this recommendation to the CIS suggested state mitigates CVE-2024-38063, a TCP/IP Remote Code Execution Vulnerability.

#### Impact

Connectivity to other systems using IPv6 will no longer operate, and software that depends on IPv6 will cease to function. Examples of Microsoft applications that may use IPv6 include: Remote Assistance, HomeGroup, DirectAccess, Windows Mail.

This registry change is documented in Microsoft Knowledge Base article 929852: How to disable IPv6 or its components in Windows.

**Note:** This registry change does not take effect until the next reboot.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `255`.

```
HKLM\SYSTEM\CurrentControlSet\Services\TCPIP6\Parameters:DisabledComponents
```

#### Remediation

To establish the recommended configuration, set the following Registry value to `0xff` `(255) (DWORD)`:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\TCPIP6\Parameters:DisabledComponents
```

**Note:** This change does not take effect until the computer has been restarted.

**Note #2:** Although Microsoft does not provide ADMX/ADML templates to configure this registry value, custom templates (`Configure-IPv6-Components-``KB929852.ADMX/ADML`) are provided in the CIS Benchmark Build Kit to facilitate its configuration. Be aware though that simply turning off (not configured) the group policy setting with the template will not "undo" the change once applied. Instead, the opposite setting must be applied to change the registry value to the opposite state.

#### Default Value

All IPv6 components are enabled and Windows prefers IPv6 over IPv4.

#### References

1. https://msrc.microsoft.com/update-guide/en-US/vulnerability/CVE-2024-38063

2. GRID: MS-00000275

3. NIST SP 800-53:rev5:CM-7 b

4. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

## 18.6.20 Windows Connect Now

This section contains recommendations for Windows Connect Now settings.

This Group Policy section is provided by the Group Policy template `WindowsConnectNow.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

<a id="rec-18-6-20-1"></a>

### 18.6.20.1 Ensure 'Configuration of wireless settings using Windows Connect Now' is set to 'Disabled' (Automated)

*PDF pages 566-568*

> **Derived for automation** (not CIS text): Configuration of wireless settings using Windows Connect Now = Disabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\WCN\Registrars:EnableRegistrars HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\WCN\Registrars:DisableUPnPRegistrar HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\WCN\Registrars:DisableInBand802DOT11Registrar HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\WCN\Registrars:DisableFlashConfigRegistrar HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\WCN\Registrars:DisableWPDRegistrar; REG_DWORD 0

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

This policy setting allows the configuration of wireless settings using Windows Connect Now (WCN). The WCN Registrar enables the discovery and configuration of devices over Ethernet (UPnP) over in-band 802.11 Wi-Fi through the Windows Portable Device API (WPD) and via USB Flash drives. Additional options are available to allow discovery and configuration over a specific medium.

The recommended state for this setting is: `Disabled`.

#### Rationale

This setting enhances the security of the environment and reduces the overall risk exposure related to user configuration of wireless settings. Additionally, according to Microsoft, Windows Connect Now was created as a solution for home networking and small businesses and is not intended for enterprise scenarios.

#### Impact

WCN operations are disabled over all media.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry locations with a `REG_DWORD` value of `0`.

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\WCN\Registrars:EnableRegistrars HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\WCN\Registrars:DisableUPnPRegistrar HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\WCN\Registrars:DisableInBand802DOT11Registrar HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\WCN\Registrars:DisableFlashConfigRegistrar HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\WCN\Registrars:DisableWPDRegistrar
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Windows Connect Now\Configuration of wireless settings using Windows Connect Now
```

**Note:** This Group Policy path is provided by the Group Policy template `WindowsConnectNow.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

#### Default Value

WCN operations are enabled and allowed over all media.

#### References

1. https://learn.microsoft.com/en-us/windows/win32/wcn/about-windows-connect-now

2. GRID: MS-00000276

3. NIST SP 800-53:rev5:AC-18 (4)

4. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 15.5 Limit Wireless Access on Client Devices<br>Configure wireless access on client machines that do have an essential wireless business purpose, to allow access only to authorized wireless networks and to restrict access to other wireless networks. |  |  | ● |

<a id="rec-18-6-20-2"></a>

### 18.6.20.2 Ensure 'Prohibit access of the Windows Connect Now wizards' is set to 'Enabled' (Automated)

*PDF pages 569-570*

> **Derived for automation** (not CIS text): Prohibit access of the Windows Connect Now wizards = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\WCN\UI:DisableWcnUi; REG_DWORD 1

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

This policy setting prohibits access to Windows Connect Now (WCN) wizards.

The recommended state for this setting is: `Enabled`.

#### Rationale

Allowing standard users to access the Windows Connect Now wizard increases the risk and attack surface. Additionally, according to Microsoft, Windows Connect Now was created as a solution for home networking and small businesses and is not intended for enterprise scenarios.

#### Impact

The WCN wizards are turned off and users have no access to any of the wizard tasks. All the configuration related tasks including "Set up a wireless router or access point" and "Add a wireless device" are disabled.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\WCN\UI:DisableWcnUi
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Windows Connect Now\Prohibit access of the Windows Connect Now wizards
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `WindowsConnectNow.admx/adml` that is included with the Microsoft Windows 8.0 & Server 2012 (non-R2) Administrative Templates (or newer).

#### Default Value

Disabled. (Users can access all WCN wizard tasks.)

#### References

1. https://learn.microsoft.com/en-us/windows/win32/wcn/about-windows-connect-now

2. GRID: MS-00000277

3. NIST SP 800-53:rev5:AC-18 (4)

4. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

## 18.6.21 Windows Connection Manager

This section contains recommendations for Windows Connection Manager settings.

This Group Policy section is provided by the Group Policy template `WCM.admx/adml` that is included with the Microsoft Windows 8.0 & Server 2012 (non-R2) Administrative Templates (or newer).

<a id="rec-18-6-21-1"></a>

### 18.6.21.1 Ensure 'Minimize the number of simultaneous connections to the Internet or a Windows Domain' is set to 'Enabled: 3 = Prevent Wi-Fi when on Ethernet' (Automated)

*PDF pages 572-573*

> **Derived for automation** (not CIS text): Minimize the number of simultaneous connections to the Internet or a Windows Domain = Enabled: 3 = Prevent Wi-Fi when on Ethernet; HKLM\SOFTWARE\Policies\Microsoft\Windows\WcmSvc\GroupPolicy:fMinimizeConnections; REG_DWORD 3

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting prevents computers from establishing multiple simultaneous connections to either the Internet or to a Windows domain.

The recommended state for this setting is: `Enabled: 3 = Prevent Wi-Fi when` `on Ethernet`.

#### Rationale

Preventing bridged network connections can help prevent a user unknowingly allowing traffic to route between internal and external networks, which risks exposure to sensitive internal data.

#### Impact

While connected to an Ethernet connection, Windows won't allow use of a WLAN (automatically or manually) until Ethernet is disconnected. However, if a cellular data connection is available, it will always stay connected for services that require it, but no Internet traffic will be routed over cellular if an Ethernet or WLAN connection is present.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `3`.

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\WcmSvc\GroupPolicy:fMinimizeConnections
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: 3 = Prevent Wi-Fi when on Ethernet`:

```
Computer Configuration\Policies\Administrative Templates\Network\Windows Connection Manager\Minimize the number of simultaneous connections to the Internet or a Windows Domain
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `WCM.admx/adml` that is included with the Microsoft Windows 8.0 & Server 2012 (non-R2) Administrative Templates. It was updated with a new Minimize Policy Options sub-setting starting with the Windows 10 version 1903 Administrative Templates.

#### Default Value

Enabled: 1 = Minimize simultaneous connections. (Any new automatic internet connection is blocked when the computer has at least one active internet connection to a preferred type of network. The order of preference (from most preferred to least preferred) is: Ethernet, WLAN, then cellular. Ethernet is always preferred when connected. Users can still manually connect to any network.)

#### References

1. GRID: MS-00000278

2. NIST SP 800-53:rev5:SC-7 (7)

3. NIST CSF 2.0: PR.IR-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-6-21-2"></a>

### 18.6.21.2 Ensure 'Prohibit connection to non-domain networks when connected to domain authenticated network' is set to 'Enabled' (MS only) (Automated)

*PDF pages 574-575*

> **Derived for automation** (not CIS text): Prohibit connection to non-domain networks when connected to domain authenticated network = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\WcmSvc\GroupPolicy:fBlockNonDomain; REG_DWORD 1

#### Profile Applicability

- Level 2 - Member Server

#### Description

This policy setting prevents computers from connecting to both a domain based network and a non-domain based network at the same time.

The recommended state for this setting is: `Enabled`.

#### Rationale

The potential concern is that a user would unknowingly allow network traffic to flow between the insecure public network and the enterprise managed network.

#### Impact

The computer responds to automatic and manual network connection attempts based on the following circumstances:

Automatic connection attempts - When the computer is already connected to a domain based network, all automatic connection attempts to non-domain networks are blocked.

- When the computer is already connected to a non-domain based network, automatic connection attempts to domain based networks are blocked.

Manual connection attempts - When the computer is already connected to either a non-domain based network or a domain based network over media other than Ethernet, and a user attempts to create a manual connection to an additional network in violation of this policy setting, the existing network connection is disconnected and the manual connection is allowed. - When the computer is already connected to either a non-domain based network or a domain based network over Ethernet, and a user attempts to create a manual connection to an additional network in violation of this policy setting, the existing Ethernet connection is maintained and the manual connection attempt is blocked.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\WcmSvc\GroupPolicy:fBlockNonDomain
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Windows Connection Manager\Prohibit connection to non-domain networks when connected to domain authenticated network
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `WCM.admx/adml` that is included with the Microsoft Windows 8.0 & Server 2012 (non-R2) Administrative Templates (or newer).

#### Default Value

Disabled. (Connections to both domain and non-domain networks are simultaneously allowed.)

#### References

1. GRID: MS-00000279

2. NIST SP 800-53:rev5:SC-7 (7)

3. NIST CSF 2.0: PR.IR-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

## 18.7 Printers

This section contains recommendations for printer settings.

This Group Policy section is provided by the Group Policy template `Printing.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

<a id="rec-18-7-1"></a>

### 18.7.1 Ensure 'Allow Print Spooler to accept client connections' is set to 'Disabled' (Automated)

*PDF pages 577-578*

> **Derived for automation** (not CIS text): Allow Print Spooler to accept client connections = Disabled; HKLM\Software\Policies\Microsoft\Windows NT\Printers:RegisterSpoolerRemoteRpcEndPoint; REG_DWORD 2

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls whether the Print Spooler service will accept client connections.

The recommended state for this setting is: `Disabled`.

**Note:** The Print Spooler service must be restarted for changes to this policy to take effect.

**Warning:** An exception to this recommendation must be made for print servers in order for them to function properly. Users will not be able to print to the server when client connections are disabled.

#### Rationale

Disabling the ability for the Print Spooler service to accept client connections mitigates **remote** attacks against the PrintNightmare vulnerability (CVE-2021-34527) and other **remote** Print Spooler attacks. However, this recommendation does not mitigate against **local** attacks on the Print Spooler service.

#### Impact

Provided that the Print Spooler service is not disabled, applications on and users logged in to servers will continue to be able to print from the server. However, the Print Spooler service will not accept client connections or allow users to share printers. Note that all printers that were already shared will continue to be shared.

**Warning:** An exception to this recommendation must be made for print servers in order for them to function properly. Users will not be able to print to the server when client connections are disabled.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `2`.

```
HKLM\Software\Policies\Microsoft\Windows NT\Printers:RegisterSpoolerRemoteRpcEndPoint
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Printers:Allow Print Spooler to accept client connections
```

**Note:** This Group Policy path is provided by the Group Policy template `Printing2.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

#### Default Value

Enabled. (The Print Spooler will always accept client connections.)

#### References

1. https://msrc.microsoft.com/update-guide/vulnerability/CVE-2021-34527

2. GRID: MS-00000281

3. NIST SP 800-53:rev5:CM-7 b

4. NIST CSF 2.0: PR.IR-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-18-7-2"></a>

### 18.7.2 Ensure 'Configure Redirection Guard' is set to 'Enabled: Redirection Guard Enabled' (Automated)

*PDF pages 579-580*

> **Derived for automation** (not CIS text): Configure Redirection Guard = Enabled: Redirection Guard Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers:RedirectionguardPolicy; REG_DWORD 1

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether Redirection Guard is enabled for the print spooler. Redirection Guard can prevent file redirections from being used within the print spooler.

The recommended state for this setting is: `Enabled: Redirection Guard` `Enabled`.

#### Rationale

This setting prevents non-administrators from redirecting files within the print spooler process.

#### Impact

None - this is default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers:RedirectionguardPolicy
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: Redirection Guard Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Printers\Configure Redirection Guard
```

**Note:** This Group Policy path is provided by the Group Policy template `Printing.admx/adml` that is included with the Microsoft Windows 11 version 22H2 Administrative Templates v1.0 (or newer).

#### Default Value

Disabled. (Redirection Guard will default to being "Enabled".)

#### References

1. https://techcommunity.microsoft.com/t5/microsoft-security-baselines/windows-11-version-22h2-security-baseline/ba-p/3632520

2. GRID: MS-00000282

3. NIST SP 800-53:rev5:AC-6 (8)

4. NIST CSF 2.0: PR.PS

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.5 Enable Anti-Exploitation Features<br>Enable anti-exploitation features on enterprise assets and software, where possible, such as Microsoft® Data Execution Prevention (DEP), Windows® Defender Exploit Guard (WDEG), or Apple® System Integrity Protection (SIP) and Gatekeeper™. |  | ● | ● |
| v7 | 8.3 Enable Operating System Anti-Exploitation Features/ Deploy Anti-Exploit Technologies<br>Enable anti-exploitation features such as Data Execution Prevention (DEP) or Address Space Layout Randomization (ASLR) that are available in an operating system or deploy appropriate toolkits that can be configured to apply protection to a broader set of applications and executables. |  | ● | ● |

<a id="rec-18-7-3"></a>

### 18.7.3 Ensure 'Configure RPC connection settings: Protocol to use for outgoing RPC connections' is set to 'Enabled: RPC over TCP' (Automated)

*PDF pages 581-582*

> **Derived for automation** (not CIS text): Configure RPC connection settings: Protocol to use for outgoing RPC connections = Enabled: RPC over TCP; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\RPC:RpcUseNamedPipeProtocol; REG_DWORD 0

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls which protocol and protocol settings to use for outgoing Remote Procedure Call (RPC) connections to a remote print spooler.

The recommended state for this setting is: `Enabled: RPC over TCP`

#### Rationale

This setting prevents the use of named pipes for RPC connections to the print spooler and forces the use of TCP which is a more secure communication method.

#### Impact

**Warning:** Many existing print configurations may be using the older named pipes protocol and therefore will cease to function.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\RPC:RpcUseNamedPipeProtocol
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: RPC over TCP`:

```
Computer Configuration\Policies\Administrative Templates\Printers\Configure RPC connection settings: Protocol to use for outgoing RPC connections
```

**Note:** This Group Policy path is provided by the Group Policy template `Printing.admx/adml` that is included with the Microsoft Windows 11 version 22H2 Administrative Templates v1.0 (or newer).

#### Default Value

Disabled. (By default, RPC over TCP is used. For RPC over named pipes, authentication is always enabled for domain joined machines but disabled for non-domain joined machines.)

#### References

1. https://learn.microsoft.com/en-us/troubleshoot/windows-client/printing/windows-11-rpc-connection-updates-for-print#allow-rpc-over-tcp-communication

2. GRID: MS-00000283

3. NIST SP 800-53:rev5:CM-7 b

4. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-7-4"></a>

### 18.7.4 Ensure 'Configure RPC connection settings: Use authentication for outgoing RPC connections' is set to 'Enabled: Default' (Automated)

*PDF pages 583-584*

> **Derived for automation** (not CIS text): Configure RPC connection settings: Use authentication for outgoing RPC connections = Enabled: Default; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\RPC:RpcAuthentication; REG_DWORD 0

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls which protocol and protocol settings to use for outgoing Remote Procedure Call (RPC) connections to a remote print spooler.

The recommended state for this setting is: `Enabled: Default`

#### Rationale

This setting can prevent the use of named pipes for RPC connections to the print spooler and forces the use of TCP which is a more secure communication method.

#### Impact

**Warning:** Many existing print configurations may be using the older named pipes protocol and therefore will cease to function.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\RPC:RpcAuthentication
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: Default`:

```
Computer Configuration\Policies\Administrative Templates\Printers\Configure RPC connection settings: Use authentication for outgoing RPC connections
```

**Note:** This Group Policy path is provided by the Group Policy template `Printing.admx/adml` that is included with the Microsoft Windows 11 version 22H2 Administrative Templates v1.0 (or newer).

#### Default Value

Disabled. (By default, RPC over TCP is used. For RPC over named pipes, authentication is always enabled for domain joined machines but disabled for non-domain joined machines.)

#### References

1. https://learn.microsoft.com/en-us/troubleshoot/windows-client/printing/windows-11-rpc-connection-updates-for-print#allow-rpc-over-tcp-communication

2. GRID: MS-00000284

3. NIST SP 800-53:rev5:SC-23

4. NIST CSF 2.0: PR.AA-03

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-7-5"></a>

### 18.7.5 Ensure 'Configure RPC listener settings: Protocols to allow for incoming RPC connections' is set to 'Enabled: RPC over TCP' (Automated)

*PDF pages 585-586*

> **Derived for automation** (not CIS text): Configure RPC listener settings: Protocols to allow for incoming RPC connections = Enabled: RPC over TCP; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\RPC:RpcProtocols; REG_DWORD 5

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls which protocols incoming Remote Procedure Call (RPC) connections to the print spooler are allowed to use.

The recommended state for this setting is: `Enabled: RPC over TCP`.

#### Rationale

This setting can prevent the use of named pipes for RPC connections to the print spooler and forces the use of TCP which is a more secure communication method.

#### Impact

**Warning:** Many existing print configurations may be using the older named pipes protocol and therefore will cease to function.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `5`.

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Printers\RPC:RpcProtocols
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: RCP over TCP`:

```
Computer Configuration\Policies\Administrative Templates\Printers\Configure RPC listener settings: Configure protocol options for incoming RPC connections
```

**Note:** This Group Policy path is provided by the Group Policy template `Printing.admx/adml` that is included with the Microsoft Windows 11 version 22H2 Administrative Templates v1.0 (or newer).

#### Default Value

Enabled. (RPC over TCP is enabled and Negotiate is used for the authentication protocol.)

#### References

1. GRID: MS-00000285

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-18-7-6"></a>

### 18.7.6 Ensure 'Configure RPC listener settings: Authentication protocol to use for incoming RPC connections:' is set to 'Enabled: Negotiate' or higher (Automated)

*PDF pages 587-588*

> **Derived for automation** (not CIS text): Configure RPC listener settings: Authentication protocol to use for incoming RPC connections: = Enabled: Negotiate; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\RPC:ForceKerberosForRpc; REG_DWORD 0 or 1

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls which protocols incoming Remote Procedure Call (RPC) connections to the print spooler are allowed to use.

The recommended state for this setting is: `Enabled: Negotiate` or `Enabled:` `Kerberos`.

#### Rationale

This setting can prevent the use of named pipes for RPC connections to the print spooler and forces the use of TCP which is a more secure communication method.

#### Impact

**Warning:** Many existing print configurations may be using the older named pipes protocol and therefore will cease to function.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0` or `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\RPC:ForceKerberosForRpc
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: Negotiate` or `Enabled: Kerberos`:

```
Computer Configuration\Policies\Administrative Templates\Printers\Configure RPC listener settings: Configure protocol options for incoming RPC connections
```

**Note:** This Group Policy path is provided by the Group Policy template `Printing.admx/adml` that is included with the Microsoft Windows 11 version 22H2 Administrative Templates v1.0 (or newer).

#### Default Value

Enabled. (RPC over TCP is enabled and Negotiate is used for the authentication protocol.)

#### References

1. GRID: MS-00000286

2. NIST SP 800-53:rev5:SC-23

3. NIST CSF 2.0: PR.AA-03

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-7-7"></a>

### 18.7.7 Ensure 'Configure RPC over TCP port' is set to 'Enabled: 0' (Automated)

*PDF pages 589-590*

> **Derived for automation** (not CIS text): Configure RPC over TCP port = Enabled: 0; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\RPC:RpcTcpPort; REG_DWORD 0

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls which port is used for RPC over TCP for incoming connections to the print spooler and outgoing connections to remote print spoolers.

The recommended state for this setting is: `Enabled: 0`.

#### Rationale

Using dynamic ports for printing makes it more difficult for a threat actor to know which port is being used and therefore which port to attack.

#### Impact

If your current print environment is configured for a specific TCP port, this setting may require a firewall change (if applicable) for continued printing.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\RPC:RpcTcpPort
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: 0`:

```
Computer Configuration\Policies\Administrative Templates\Printers\Configure RPC over TCP port
```

**Note:** This Group Policy path is provided by the Group Policy template `Printing.admx/adml` that is included with the Microsoft Windows 11 version 22H2 Administrative Templates v1.0 (or newer).

#### Default Value

Disabled. (Dynamic TCP ports are used)

#### References

1. GRID: MS-00000287

2. NIST SP 800-53:rev5:SC-30

3. NIST CSF 2.0: PR.PS

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-7-8"></a>

### 18.7.8 Ensure 'Configure RPC packet level privacy setting for incoming connections' is set to 'Enabled' (Automated)

*PDF pages 591-592*

> **Derived for automation** (not CIS text): Configure RPC packet level privacy setting for incoming connections = Enabled; HKLM\SYSTEM\CurrentControlSet\Control\Print:RpcAuthnLevelPrivacyEnabled; REG_DWORD 1

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls packet level privacy for Remote Procedure Call (RPC) incoming connections.

The recommended state for this setting is: `Enabled`.

#### Rationale

A security bypass vulnerability (CVE-2021-1678 | Windows Print Spooler Spoofing Vulnerability) exists in the way the Printer RPC binding handles authentication for the remote Winspool interface. Enabling the RPC packet level privacy setting for incoming connections enforces the server-side to increase the authentication level to minimize this vulnerability.

#### Impact

None - this is default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SYSTEM\CurrentControlSet\Control\Print:RpcAuthnLevelPrivacyEnabled
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\MS Security Guide\Configure RPC packet level privacy setting for incoming connections
```

**Note:** This Group Policy path is provided by the Group Policy template `Printing.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

#### Default Value

Enabled. (Packet level privacy is enabled for RPC for incoming connections.)

#### References

1. https://support.microsoft.com/en-us/topic/managing-deployment-of-printer-rpc-binding-changes-for-cve-2021-1678-kb4599464-12a69652-30b9-3d61-d9f7-7201623a8b25

2. https://msrc.microsoft.com/update-guide/vulnerability/CVE-2021-1678

3. GRID: MS-00000241

4. NIST SP 800-53:rev5:SC-8 (1)

5. NIST CSF 2.0: PR.DS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

<a id="rec-18-7-9"></a>

### 18.7.9 Ensure 'Configure Windows protected print' is set to 'Enabled' (Automated)

*PDF pages 593-594*

> **Derived for automation** (not CIS text): Configure Windows protected print = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\WPP:WindowsProtectedPrintGroupPolicyState; REG_DWORD 1

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

This policy setting controls whether Windows protected print is enabled on the system. Windows protected print uses the modern print platform and Windows protected print mode. Modern print is designed to work only with Mopria-certified printers. Mopria is a collection of printer manufacturers and software vendors that define standards for IPP printing and eSCL scanning.

The recommended state for this setting is: `Enabled`.

**Note:** Windows protected print will not prohibit administrators or users from installing third-party print drivers through an installation package provided by the print device manufacturer.

#### Rationale

In September of 2023, Microsoft announced an end of servicing plan for legacy third-party printer drivers. In July of 2025, Microsoft will not publish new printer drivers to Windows Update, and by July 2027 (except for security-related fixes), third-party printer driver updates will no longer be deployed.

Windows protected print also hardens the entire print stack against attacks. According to Microsoft, Windows protected print can mitigate over half of past reported security issues for Windows print.

#### Impact

The use of use any printer which does not support Mopra will be prohibited. In addition, only Mopria-certified print drivers will continue to be deployed via Windows Update.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\WPP:WindowsProtectedPrintGroupPolicyState
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Policies\Administrative Templates\Printers\Configure Windows protected print
```

**Note:** This Group Policy path is provided by the Group Policy template `Printing.admx/adml` that is included with the Microsoft Windows 11 version 24H2 Administrative Templates (or newer).

#### Default Value

Disabled. (There are no restrictions on the print drivers that can be installed or print functionality.)

#### References

1. https://learn.microsoft.com/en-us/windows-hardware/drivers/print/windows-protected-print-mode

2. https://techcommunity.microsoft.com/blog/microsoft-security-blog/a-new-modern-and-secure-print-experience-from-windows/4002645

3. GRID: MS-00000584

4. NIST SP 800-53:rev5:CM-7 b

5. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-7-10"></a>

### 18.7.10 Ensure 'Limits print driver installation to Administrators' is set to 'Enabled' (Automated)

*PDF pages 595-596*

> **Derived for automation** (not CIS text): Limits print driver installation to Administrators = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\PointAndPrint:RestrictDriverInstallationToAdministrators; REG_DWORD 1

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls whether users who aren't Administrators can install print drivers on the system.

The recommended state for this setting is: `Enabled`.

**Note:** On August 10, 2021, Microsoft announced a Point and Print Default Behavior Change which modifies the default Point and Print driver installation and update behavior to require Administrator privileges. This is documented in KB5005652—Manage new Point and Print default driver installation behavior (CVE-2021-34481).

#### Rationale

Restricting the installation of print drives to Administrators can help mitigate the PrintNightmare vulnerability (CVE-2021-34527) and other Print Spooler attacks.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\PointAndPrint:RestrictDriverInstallationToAdministrators
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Policies\Administrative Templates\Printers\Limits print driver installation to Administrators
```

**Note:** This Group Policy path is provided by the Group Policy template `Printing.admx/adml` that is included with the Microsoft Windows 10 version 21H2 Administrative Templates (or newer).

#### Default Value

Enabled. (The system will limit installation of print drivers to Administrators of the computer.)

#### References

1. https://support.microsoft.com/en-us/topic/kb5005010-restricting-installation-of-new-printer-drivers-after-applying-the-july-6-2021-updates-31b91c02-05bc-4ada-a7ea-183b129578a7

2. https://support.microsoft.com/en-gb/topic/kb5005652-manage-new-point-and-print-default-driver-installation-behavior-cve-2021-34481-873642bf-2634-49c5-a23b-6d8e9a302872

3. GRID: MS-00000288

4. NIST SP 800-53:rev5:CM-11 (2)

5. NIST CSF 2.0: PR.PS-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-7-11"></a>

### 18.7.11 Ensure 'Manage processing of Queue-specific files' is set to 'Enabled: Limit Queue-specific files to Color profiles' (Automated)

*PDF pages 597-598*

> **Derived for automation** (not CIS text): Manage processing of Queue-specific files = Enabled: Limit Queue-specific files to Color profiles; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers:CopyFilesPolicy; REG_DWORD 1

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting manages how queue-specific files are processed during printer installation. At printer installation time, a vendor-supplied installation application can specify a set of files, of any type, to be associated with a particular print queue. The files are downloaded to each client that connects to the print server.

The recommended state for this setting is: `Enabled: Limit Queue-specific` `files to Color profiles`.

#### Rationale

A Windows Print Spooler Remote Code Execution Vulnerability (CVE-2021-36958) exists when the Windows Print Spooler service improperly performs privileged file operations. A threat actor who successfully exploits this vulnerability could run arbitrary code with SYSTEM privileges and then install programs; view, change, or delete data; or create new accounts with full user rights.

#### Impact

None - this is default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers:CopyFilesPolicy
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: Limit Queue-specific files to Color profiles`:

```
Computer Configuration\Policies\Administrative Templates\Printers\Manage processing of Queue-specific files
```

**Note:** This Group Policy path is provided by the Group Policy template `Printing.admx/adml` that is included with the Microsoft Windows 11 version 22H2 Administrative Templates v1.0 (or newer).

#### Default Value

Disabled. (Queue-specific files will be limited to Color profiles.)

#### References

1. https://learn.microsoft.com/en-us/windows-hardware/drivers/print/installing-queue-specific-files

2. https://msrc.microsoft.com/update-guide/vulnerability/CVE-2021-36958

3. GRID: MS-00000289

4. NIST SP 800-53:rev5:CM-7 b

5. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-7-12"></a>

### 18.7.12 Ensure 'Point and Print Restrictions: When installing drivers for a new connection' is set to 'Enabled: Show warning and elevation prompt' (Automated)

*PDF pages 599-600*

> **Derived for automation** (not CIS text): Point and Print Restrictions: When installing drivers for a new connection = Enabled: Show warning and elevation prompt; HKLM\Software\Policies\Microsoft\Windows NT\Printers\PointAndPrint:NoWarningNoElevationOnInstall; REG_DWORD 0

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting controls whether computers will show a warning and a security elevation prompt when users create a new printer connection using Point and Print.

The recommended state for this setting is: `Enabled: Show warning and` `elevation prompt`.

**Note:** On August 10, 2021, Microsoft announced a Point and Print Default Behavior Change which modifies the default Point and Print driver installation and update behavior to require Administrator privileges. This is documented in KB5005652—Manage new Point and Print default driver installation behavior (CVE-2021-34481). This change overrides all Point and Print Group Policy settings and ensures that only Administrators can install printer drivers from a print server using Point and Print.

#### Rationale

Enabling Windows User Account Control (UAC) for the installation of new print drivers can help mitigate the PrintNightmare vulnerability (CVE-2021-34527) and other Print Spooler attacks.

Although the Point and Print default driver installation behavior overrides this setting, it is important to configure this as a backstop in the event that behavior is reversed.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0`.

```
HKLM\Software\Policies\Microsoft\Windows NT\Printers\PointAndPrint:NoWarningNoElevationOnInstall
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: Show warning and elevation prompt`:

```
Computer Configuration\Policies\Administrative Templates\Printers\Point and Print Restrictions: When installing drivers for a new connection
```

**Note:** This Group Policy path is provided by the Group Policy template `Printing.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

#### Default Value

Enabled. (Windows computers will show a warning and a security elevation prompt when users create a new printer connection using Point and Print.)

#### References

1. https://msrc.microsoft.com/update-guide/vulnerability/CVE-2021-1675

2. https://msrc.microsoft.com/update-guide/vulnerability/CVE-2021-34481

3. https://msrc.microsoft.com/update-guide/vulnerability/CVE-2021-34527

4. https://msrc.microsoft.com/update-guide/vulnerability/CVE-2021-36958

5. https://msrc-blog.microsoft.com/2021/08/10/point-and-print-default-behavior-change/

6. https://support.microsoft.com/en-us/topic/kb5005652-manage-new-point-and-print-default-driver-installation-behavior-cve-2021-34481-873642bf-2634-49c5-a23b-6d8e9a302872

7. GRID: MS-00000290

8. NIST SP 800-53:rev5:CM-11 (2)

9. NIST CSF 2.0: PR.PS-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-7-13"></a>

### 18.7.13 Ensure 'Point and Print Restrictions: When updating drivers for an existing connection' is set to 'Enabled: Show warning and elevation prompt' (Automated)

*PDF pages 601-602*

> **Derived for automation** (not CIS text): Point and Print Restrictions: When updating drivers for an existing connection = Enabled: Show warning and elevation prompt; HKLM\Software\Policies\Microsoft\Windows NT\Printers\PointAndPrint:UpdatePromptSettings; REG_DWORD 0

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting controls whether computers will show a warning and a security elevation prompt when users are updating drivers for an existing connection using Point and Print.

The recommended state for this setting is: `Enabled: Show warning and` `elevation prompt`.

**Note:** On August 10, 2021, Microsoft announced a Point and Print Default Behavior Change which modifies the default Point and Print driver installation and update behavior to require Administrator privileges. This is documented in KB5005652—Manage new Point and Print default driver installation behavior (CVE-2021-34481). This change overrides all Point and Print Group Policy settings and ensures that only Administrators can install printer drivers from a print server using Point and Print.

#### Rationale

Enabling Windows User Account Control (UAC) for updating existing print drivers can help mitigate the PrintNightmare vulnerability (CVE-2021-34527) and other Print Spooler attacks.

Although the Point and Print default driver installation behavior overrides this setting, it is important to configure this as a backstop in the event that behavior is reversed.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `0`.

```
HKLM\Software\Policies\Microsoft\Windows NT\Printers\PointAndPrint:UpdatePromptSettings
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: Show warning and elevation prompt`:

```
Computer Configuration\Policies\Administrative Templates\Printers\Point and Print Restrictions: When updating drivers for an existing connection
```

**Note:** This Group Policy path is provided by the Group Policy template `Printing.admx/adml` that is included with all versions of the Microsoft Windows Administrative Templates.

#### Default Value

Enabled. (Windows computers will show a warning and a security elevation prompt when users are updating drivers for an existing connection using Point and Print.)

#### References

1. https://msrc.microsoft.com/update-guide/vulnerability/CVE-2021-1675

2. https://msrc.microsoft.com/update-guide/vulnerability/CVE-2021-34481

3. https://msrc.microsoft.com/update-guide/vulnerability/CVE-2021-34527

4. https://msrc.microsoft.com/update-guide/vulnerability/CVE-2021-36958

5. https://msrc-blog.microsoft.com/2021/08/10/point-and-print-default-behavior-change/

6. https://support.microsoft.com/en-us/topic/kb5005652-manage-new-point-and-print-default-driver-installation-behavior-cve-2021-34481-873642bf-2634-49c5-a23b-6d8e9a302872

7. GRID: MS-00000291

8. NIST SP 800-53:rev5:CM-11 (2)

9. NIST CSF 2.0: PR.PS-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-7-14"></a>

### 18.7.14 Ensure 'Require IPPS for IPP printers' is set to 'Enabled' (Automated)

*PDF pages 603-604*

> **Derived for automation** (not CIS text): Require IPPS for IPP printers = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\IPP:RequireIpps; REG_DWORD 1

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

This policy setting determines whether communication with printers using the Microsoft Internet Printing Protocol (IPP) Class Driver uses IPPS. IPPS uses TLS for secure communication.

The recommended state for this setting is: `Enabled`.

#### Rationale

To prevent interception or tampering with printer data, IPPS encrypts all communication between the client and the printer.

#### Impact

IPP printers which use self-signed or locally issued certificates will be affected and may not function properly. Any attempts to install non-compliant IPP printers will fail and generate an event in the Application log.

**Warning:** It is recommended that all printers are assessed, and if they meet the requirements, then enable this policy.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\IPP:RequireIpps
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Policies\Administrative Templates\Printers\Require IPPS for IPP printers
```

**Note:** This Group Policy path is provided by the Group Policy template `Printing.admx/adml` that is included with the Microsoft Windows 11 version 25H2 Administrative Templates (or newer).

#### Default Value

Disabled. (Allow the installation of IPP printers which do not support IPPS.)

#### References

1. GRID: MS-00000630

2. NIST SP 800-53:rev5:SC-8 (1)

3. NIST CSF 2.0: PR.DS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

<a id="rec-18-7-15"></a>

### 18.7.15 Ensure 'Set TLS/SSL security policy for IPP printers: Disallow invalid certificate authority' is set to 'Enabled: Checked' (Automated)

*PDF pages 605-606*

> **Derived for automation** (not CIS text): Set TLS/SSL security policy for IPP printers: Disallow invalid certificate authority = Enabled: Checked; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\IPP:SecurityFlagsBlockUnknownCA; REG_DWORD 1

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

This policy setting determines the TLS/SSL security policy (WINHTTP_OPTION_SECURITY_FLAGS) for printers using the Microsoft Internet Printing Protocol (IPP) Class Driver.

The recommended state for this setting is: `Enabled: Checked`.

#### Rationale

Certificate validation helps prevent spoofed or unauthorized printers, reduces the risk of credential theft, and protects sensitive print jobs from being redirected.

#### Impact

The system enforces certificate validation and blocks printing whenever certificate errors are detected.

**Warning:** It is recommended that all printers are assessed, and if they meet the requirements, then enable this policy.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\IPP:SecurityFlagsBlockUnknownCA
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: Checked`.

```
Computer Configuration\Policies\Administrative Templates\Printers\Set TLS/SSL security policy for IPP printers: Disallow invalid certificate authority
```

**Note:** This Group Policy path is provided by the Group Policy template `Printing.admx/adml` that is included with the Microsoft Windows 11 version 25H2 Administrative Templates (or newer).

#### Default Value

Disabled. (Ignore invalid certificate authorities (unchecked).)

#### References

1. GRID: MS-00000631

2. NIST SP 800-53:rev5:SC-23 (5)

3. NIST CSF 2.0: PR.AA-03

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-7-16"></a>

### 18.7.16 Ensure 'Set TLS/SSL security policy for IPP printers: Disallow non-server certificates' is set to 'Enabled: Checked' (Automated)

*PDF pages 607-608*

> **Derived for automation** (not CIS text): Set TLS/SSL security policy for IPP printers: Disallow non-server certificates = Enabled: Checked; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\IPP:SecurityFlagsBlockCertWrongUsage; REG_DWORD 1

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

This policy setting determines the TLS/SSL security policy (WINHTTP_OPTION_SECURITY_FLAGS) for printers using the Microsoft Internet Printing Protocol (IPP) Class Driver.

The recommended state for this setting is: `Enabled: Checked`.

#### Rationale

Certificate validation helps prevent spoofed or unauthorized printers, reduces the risk of credential theft, and protects sensitive print jobs from being redirected.

#### Impact

The system enforces certificate validation and blocks printing whenever certificate errors are detected.

**Warning:** It is recommended that all printers are assessed, and if they meet the requirements, then enable this policy.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\IPP:SecurityFlagsBlockCertWrongUsage
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: Checked`.

```
Computer Configuration\Policies\Administrative Templates\Printers\Set TLS/SSL security policy for IPP printers: Disallow non-server certificates
```

**Note:** This Group Policy path is provided by the Group Policy template `Printing.admx/adml` that is included with the Microsoft Windows 11 version 25H2 Administrative Templates (or newer).

#### Default Value

Disabled. (Allow non-server certificates (unchecked).)

#### References

1. GRID: MS-00000632

2. NIST SP 800-53:rev5:SC-23

3. NIST CSF 2.0: PR.AA-03

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-7-17"></a>

### 18.7.17 Ensure 'Set TLS/SSL security policy for IPP printers: Disallow invalid certificate common name' is set to 'Enabled: Checked' (Automated)

*PDF pages 609-610*

> **Derived for automation** (not CIS text): Set TLS/SSL security policy for IPP printers: Disallow invalid certificate common name = Enabled: Checked; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\IPP:SecurityFlagsBlockCertCNInvalid; REG_DWORD 1

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

This policy setting determines the TLS/SSL security policy (WINHTTP_OPTION_SECURITY_FLAGS) for printers using the Microsoft Internet Printing Protocol (IPP) Class Driver.

The recommended state for this setting is: `Enabled: Checked`.

#### Rationale

Certificate validation helps prevent spoofed or unauthorized printers, reduces the risk of credential theft, and protects sensitive print jobs from being redirected.

#### Impact

The system enforces certificate validation and blocks printing whenever certificate errors are detected.

**Warning:** It is recommended that all printers are assessed, and if they meet the requirements, then enable this policy.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\IPP:SecurityFlagsBlockCertCNInvalid
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: Checked`.

```
Computer Configuration\Policies\Administrative Templates\Printers\Set TLS/SSL security policy for IPP printers: Disallow invalid certificate common name
```

**Note:** This Group Policy path is provided by the Group Policy template `Printing.admx/adml` that is included with the Microsoft Windows 11 version 25H2 Administrative Templates (or newer).

#### Default Value

Disabled. (Allow invalid certificate common name (unchecked).)

#### References

1. GRID: MS-00000633

2. NIST SP 800-53:rev5:SC-23

3. NIST CSF 2.0: PR.AA-03

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-18-7-18"></a>

### 18.7.18 Ensure 'Set TLS/SSL security policy for IPP printers: Disallow invalid certificate date' is set to 'Enabled: Checked' (Automated)

*PDF pages 611-612*

> **Derived for automation** (not CIS text): Set TLS/SSL security policy for IPP printers: Disallow invalid certificate date = Enabled: Checked; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\IPP:SecurityFlagsBlockCertDateInvalid; REG_DWORD 1

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

This policy setting determines the TLS/SSL security policy (WINHTTP_OPTION_SECURITY_FLAGS) for printers using the Microsoft Internet Printing Protocol (IPP) Class Driver.

The recommended state for this setting is: `Enabled: Checked`.

#### Rationale

Certificate validation helps prevent spoofed or unauthorized printers, reduces the risk of credential theft, and protects sensitive print jobs from being redirected.

#### Impact

The system enforces certificate validation and blocks printing whenever certificate errors are detected.

**Warning:** It is recommended that all printers are assessed, and if they meet the requirements, then enable this policy.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\IPP:SecurityFlagsBlockCertDateInvalid
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled: Checked`.

```
Computer Configuration\Policies\Administrative Templates\Printers\Set TLS/SSL security policy for IPP printers: Disallow invalid certificate date
```

**Note:** This Group Policy path is provided by the Group Policy template `Printing.admx/adml` that is included with the Microsoft Windows 11 version 25H2 Administrative Templates (or newer).

#### Default Value

Disabled. (Allow invalid certificate date (unchecked).)

#### References

1. GRID: MS-00000634

2. NIST SP 800-53:rev5:IA-3

3. NIST CSF 2.0: PR.AA-03

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

## 18.8 Start Menu and Taskbar

This section contains recommendations for Start Menu and Taskbar.

This Group Policy section is provided by the Group Policy template `Windows.admx/adml` that is included with the Microsoft Windows 8.1 & Server 2012 R2 Administrative Templates (or newer).

## 18.8.1 Notifications

This section contains recommendations for Start Menu and Taskbar Notifications.

This Group Policy section is provided by the Group Policy template `WPN.admx/adml` that is included with the Microsoft 10 version 1803 Administrative Templates (or newer).

<a id="rec-18-8-1-1"></a>

### 18.8.1.1 Ensure 'Turn off notifications network usage' is set to 'Enabled' (Automated)

*PDF pages 614-615*

> **Derived for automation** (not CIS text): Turn off notifications network usage = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\CurrentVersion\PushNotifications:NoCloudApplicationNotification; REG_DWORD 1

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

This policy setting blocks applications from using the network to send notifications to update tiles, tile badges, toast, or raw notifications. This policy setting turns off the connection between Windows and the Windows Push Notification Service (WNS). This policy setting also stops applications from being able to poll application services to update tiles.

The recommended state for this setting is: `Enabled`.

#### Rationale

Windows Push Notification Services (WNS) is a mechanism to receive third-party notifications and updates from the cloud/Internet. In a high security environment, external systems, especially those hosted outside the organization, should be prevented from having an impact on the secure workstations.

#### Impact

Applications and system features will not be able receive notifications from the network from WNS or via notification polling APIs.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\SOFTWARE\Policies\Microsoft\Windows\CurrentVersion\PushNotifications:NoCloudApplicationNotification
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Start Menu and Taskbar\Turn off notifications network usage
```

**Note:** This Group Policy path may not exist by default. It is provided by the Group Policy template `WPN.admx/adml` that is included with the Microsoft Windows 10 version 1607 & Server 2016 Administrative Templates (or newer).

#### Default Value

Disabled.

#### References

1. GRID: MS-00000293

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

