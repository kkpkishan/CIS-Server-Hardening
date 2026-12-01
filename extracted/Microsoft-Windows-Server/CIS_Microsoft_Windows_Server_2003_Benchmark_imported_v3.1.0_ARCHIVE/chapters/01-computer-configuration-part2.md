# CIS Microsoft Windows Server 2003 Benchmark [imported] v3.1.0

[Back to index](../README.md)

<a id="rec-1-1-1-3-2"></a>

### 1.1.1.3.2 Set 'Maximum application log size' to '16384' (Automated)

*PDF pages 295-296*

> **Derived for automation** (not CIS text): Maximum application log size = 16384

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting specifies the maximum size of the Application event log. In Windows Vista and Windows Server 2008 this setting has been replaced by another called System, located at Computer Configuration\Administrative Templates\Windows Components\Event Log Service. If both this setting and the new one are configured the settingatComputer Configuration\Administrative Templates\Windows Components\Event Log Service will take precedence.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

#### Impact

When event logs fill to capacity, they will stop recording information unless the retention method for each is set so that the computer will overwrite the oldest entries with the most recent ones. To mitigate the risk of loss of recent data, you can configure the retention method so that older events are overwritten as needed. The consequence of this configuration is that older events will be removed from the logs. Attackers can take advantage of such a configuration, because they can generate a large number of extraneous events to overwrite any evidence of their attack. These risks can be somewhat reduced if you automate the archival and backup of event log data. Ideally, all specifically monitored events should be sent to a server that uses Microsoft Operations Manager (MOM) or some other automated monitoring tool. Such a configuration is particularly important because an attacker who successfully compromises a server could clear the Security log. If all events are sent to a monitoring server, then you will be able to gather forensic information about the attacker's activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `16384`.

```
Computer Configuration\Windows Settings\Security Settings\Event Log\Maximum application log size
```

#### Default Value

16384 KB

#### References

1. CCE-3550-1

<a id="rec-1-1-1-3-3"></a>

### 1.1.1.3.3 Set 'Retention method for security log' to 'Overwrites events as needed' (Automated)

*PDF pages 297-298*

> **Derived for automation** (not CIS text): Retention method for security log = Overwrites events as needed

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines the wrapping method for the Security log. It is imperative that the Security log is archived regularly if historical events are desirable for either forensics or troubleshooting purposes. Overwriting events as needed ensures that the log always stores the most recent events, although this configuration could result in a loss of historical data.

#### Rationale

If you significantly increase the number of objects to audit in your organization, there is a risk that the Security log will reach its capacity and force the computer to shut down. If such a shutdown occurs, the computer will be unusable until an administrator clears the Security log. To prevent such a shutdown, you can disable the Audit: Shut down system immediately if unable to log security audits setting that is described in Security Options and then increase the Security log size. If you set the Event log retention method to Manual or Overwrite events by days, it is possible for important recent events to not be recorded or for a DoS attack to occur.

#### Impact

When event logs fill to capacity, they will stop recording information unless the retention method is set so that the computer can overwrite the oldest entries with the most recent ones.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `WhenNeeded`.

```
Computer Configuration\Windows Settings\Security Settings\Event Log\Retention method for security log
```

#### References

1. CCE-3484-3

<a id="rec-1-1-1-3-4"></a>

### 1.1.1.3.4 Set 'Maximum system log size' to '16384' (Automated)

*PDF pages 299-300*

> **Derived for automation** (not CIS text): Maximum system log size = 16384

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting specifies the maximum size of the System event log. In Windows Vista and Windows Server 2008 this setting has been replaced by another called System, located at Computer Configuration\Administrative Templates\Windows Components\Event Log Service. If both this setting and the new one are configured the settingatComputer Configuration\Administrative Templates\Windows Components\Event Log Service will take precedence.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

#### Impact

When event logs fill to capacity, they will stop recording information unless the retention method for each is set so that the computer will overwrite the oldest entries with the most recent ones. To mitigate the risk of loss of recent data, you can configure the retention method so that older events are overwritten as needed. The consequence of this configuration is that older events will be removed from the logs. Attackers can take advantage of such a configuration, because they can generate a large number of extraneous events to overwrite any evidence of their attack. These risks can be somewhat reduced if you automate the archival and backup of event log data. Ideally, all specifically monitored events should be sent to a server that uses Microsoft Operations Manager (MOM) or some other automated monitoring tool. Such a configuration is particularly important because an attacker who successfully compromises a server could clear the Security log. If all events are sent to a monitoring server, then you will be able to gather forensic information about the attacker's activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `16384`.

```
Computer Configuration\Windows Settings\Security Settings\Event Log\Maximum system log size
```

#### Default Value

16384 KB

#### References

1. CCE-3506-3

<a id="rec-1-1-1-3-5"></a>

### 1.1.1.3.5 Set 'Maximum security log size' to '81920' (Automated)

*PDF pages 301-302*

> **Derived for automation** (not CIS text): Maximum security log size = 81920

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting specifies the maximum size of the System event log. In Windows Vista and Windows Server 2008 this setting has been replaced by another called System, located at Computer Configuration\Administrative Templates\Windows Components\Event Log Service. If both this setting and the new one are configured the settingatComputer Configuration\Administrative Templates\Windows Components\Event Log Service will take precedence.

#### Rationale

If you significantly increase the number of objects to audit in your organization, there is a risk that the Security log will reach its capacity and force the computer to shut down if you enabled the Audit: Shut down system immediately if unable to log security audits setting. If such a shutdown occurs, the computer will be unusable until an administrator clears the Security log. To prevent such a shutdown, you can disable the Audit: Shut down system immediately if unable to log security audits setting that is described in Chapter 5, "Security Options," and increase the Security log size. Alternatively, you can configure automatic log rotation as described in the Microsoft Knowledge Base article "The event log stops logging events before reaching the maximum log size" at http://support.microsoft.com/default.aspx?kbid=312571.

#### Impact

When event logs fill to capacity, they will stop recording information unless the retention method for each is set so that the computer will overwrite the oldest entries with the most recent ones. To mitigate the risk of loss of recent data, you can configure the retention method so that older events are overwritten as needed. The consequence of this configuration is that older events will be removed from the logs. Attackers can take advantage of such a configuration, because they can generate a large number of extraneous events to overwrite any evidence of their attack. These risks can be somewhat reduced if you automate the archival and backup of event log data. Ideally, all specifically monitored events should be sent to a server that uses Microsoft Operations Manager (MOM) or some other automated monitoring tool. Such a configuration is particularly important because an attacker who successfully compromises a server could clear the Security log. If all events are sent to a monitoring server, then you will be able to gather forensic information about the attacker's activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `81920`.

```
Computer Configuration\Windows Settings\Security Settings\Event Log\Maximum security log size
```

#### Default Value

16384 KB

#### References

1. CCE-3343-1

<a id="rec-1-1-1-3-6"></a>

### 1.1.1.3.6 Set 'Retention method for application log' to 'Overwrites events as needed' (Automated)

*PDF pages 303-304*

> **Derived for automation** (not CIS text): Retention method for application log = Overwrites events as needed

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines the wrapping method for the Application log. It is imperative that the Application log is archived regularly if historical events are desirable for either forensics or troubleshooting purposes. Overwriting events as needed ensures that the log always stores the most recent events, although this configuration could result in a loss of historical data.

#### Rationale

If you significantly increase the number of objects to audit in your organization, there is a risk that the Security log will reach its capacity and force the computer to shut down. If such a shutdown occurs, the computer will be unusable until an administrator clears the Security log. To prevent such a shutdown, you can disable the Audit: Shut down system immediately if unable to log security audits setting that is described in Security Options and then increase the Security log size. If you set the Event log retention method to Manual or Overwrite events by days, it is possible for important recent events to not be recorded or for a DoS attack to occur.

#### Impact

When event logs fill to capacity, they will stop recording information unless the retention method is set so that the computer can overwrite the oldest entries with the most recent ones.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `WhenNeeded`.

```
Computer Configuration\Windows Settings\Security Settings\Event Log\Retention method for application log
```

#### References

1. CCE-17457-3

<a id="rec-1-1-1-3-7"></a>

### 1.1.1.3.7 Configure 'Retain system log' (Manual)

*PDF pages 305-305*

> **Derived for automation** (not CIS text): Retain system log =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This setting turns on and off the option to retain the system log and works in conjunction with the Retention method for system log setting.

#### Rationale

If you archive the log at scheduled intervals: 1. Open the Properties dialog box for this policy setting. 2. Specify the appropriate number of days in the Retain application log setting. 3. Select Overwrite events by days for the event log retention method. Also, ensure that the maximum log size is large enough to accommodate the interval.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Event Log\Retain system log
```

#### Default Value

Not defined

#### References

1. CCE-3512-1

<a id="rec-1-1-1-3-8"></a>

### 1.1.1.3.8 Configure 'Retain security log' (Manual)

*PDF pages 306-306*

> **Derived for automation** (not CIS text): Retain security log =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This setting is the toggle setting to retain the security log and works with the Retention method for the security log setting.

#### Rationale

If you archive the log at scheduled intervals: 1. Open the Properties dialog box for this policy setting. 2. Specify the appropriate number of days in the Retain application log setting. 3. Select Overwrite events by days for the event log retention method. Also, ensure that the maximum log size is large enough to accommodate the interval.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Event Log\Retain security log
```

#### Default Value

Not defined

#### References

1. CCE-3127-8

<a id="rec-1-1-1-3-9"></a>

### 1.1.1.3.9 Configure 'Retain application log' (Manual)

*PDF pages 307-307*

> **Derived for automation** (not CIS text): Retain application log =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This setting is the toggle setting to retain the application log and works in conjunction with the retention method for application logs setting.

#### Rationale

If you archive the log at scheduled intervals: 1. Open the Properties dialog box for this policy setting. 2. Specify the appropriate number of days in the Retain application log setting. 3. Select Overwrite events by days for the event log retention method. Also, ensure that the maximum log size is large enough to accommodate the interval.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Event Log\Retain application log
```

#### Default Value

Not defined

#### References

1. CCE-3567-5

## 1.2 Administrative Templates

## 1.2.1 Network

## 1.2.1.1 Network Connections

## 1.2.1.1.1 Windows Firewall

## 1.2.1.1.1.1 Standard Profile

<a id="rec-1-2-1-1-1-1-1"></a>

### 1.2.1.1.1.1.1 Configure 'Windows Firewall: Allow ICMP exceptions' (Manual)

*PDF pages 309-310*

> **Derived for automation** (not CIS text): Windows Firewall: Allow ICMP exceptions =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile\IcmpSettings:AllowOutboundParameterProblem

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting defines the set of Internet Control Message Protocol (ICMP) message types that Windows Firewall allows. Utilities can use ICMP messages to determine the status of other computers. For example, Ping uses the echo request message.

#### Rationale

Many attacker tools take advantage of computers that accept ICMP message types and use these messages to mount a variety of attacks.

#### Impact

If you configure the Windows Firewall: Allow ICMP exceptions setting to Enabled, you must specify which ICMP message types Windows Firewall allows the computer to send or receive. When you configure this policy setting to Disabled, Windows Firewall blocks all unsolicited inbound ICMP message types and the listed outbound ICMP message types. As a result, utilities that rely on ICMP may fail. Some applications require some ICMP messages in order to function properly. Also, ICMP messages are used to estimate network performance when Group Policy is downloaded and processed; if ICMP messages are blocked, Group Policy may not be applied to affected systems. Note If any policy setting opens TCP port 445, Windows Firewall allows inbound ICMP echo request messages (such as those sent by the Ping utility), even if the Windows Firewall: Allow ICMP exceptions policy setting would block them. Policy settings that can open TCP port 445 include Windows Firewall: Allow inbound file and printer sharing exception, Windows Firewall: Allow inbound remote administration exception, and Windows Firewall: Define inbound port exceptions.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile\IcmpSettings:AllowOutboundParameterProblem
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Standard Profile\Windows Firewall: Allow ICMP exceptions
```

#### References

1. CCE-17102-5

<a id="rec-1-2-1-1-1-1-2"></a>

### 1.2.1.1.1.1.2 Configure 'Windows Firewall: Define inbound port exceptions' (Manual)

*PDF pages 311-312*

> **Derived for automation** (not CIS text): Windows Firewall: Define inbound port exceptions =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile\GloballyOpenPorts:Enabled

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Microsoft recommends that you avoid the use of this setting, unless required by your environment and your organization's business requirements. The Windows Firewall port exceptions list should be defined by Group Policy, which allows you to centrally manage and deploy your port exceptions and ensure that local administrators do not create less secure settings.

#### Rationale

Granting port exeptions could expose the computer to network-based attacks, however not allowing any exceptions is likely to break some applications such as computer management tools

#### Impact

If you enable the Windows Firewall: Define inbound port exceptions setting, you can view and change the port exceptions list that is defined by Group Policy. To view and modify the port exceptions list, configure the setting to Enabled and then click the Show button. Note that if you type an invalid definition string, Windows Firewall adds it to the list without checking for errors, which means that you can accidentally create multiple entries for the same port with Scope or Status values that conflict. If you disable the Windows Firewall: Define inbound port exceptions setting, the port exceptions list that is defined by Group Policy is deleted but other settings can continue to open or block ports. Also, if a local port exceptions list exists, it is ignored unless you enable the Windows Firewall: Allow local port exceptions setting. Note If any policy setting opens TCP port 445, Windows Firewall allows inbound ICMP echo request messages (such as those sent by the Ping utility), even if the Windows Firewall: Allow ICMP exceptions policy setting would block them. Policy settings that can open TCP port 445 include Windows Firewall: Allow inbound file and printer sharing exception, Windows Firewall: Allow inbound remote administration exception, and Windows Firewall: Define inbound port exceptions.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile\GloballyOpenPorts:Enabled
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Standard Profile\Windows Firewall: Define inbound port exceptions
```

#### References

1. CCE-17589-3

<a id="rec-1-2-1-1-1-1-3"></a>

### 1.2.1.1.1.1.3 Configure 'Windows Firewall: Prohibit unicast response to multicast or broadcast requests' (Manual)

*PDF pages 313-313*

> **Derived for automation** (not CIS text): Windows Firewall: Prohibit unicast response to multicast or broadcast requests =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile:DisableUnicastResponsesToMulticastBroadcast

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting helps prevent a computer from receiving unicast responses to its outgoing multicast or broadcast messages.

#### Rationale

Typically, you would not want to receive unicast responses to multicast or broadcast messages. Such responses can indicate a denial of service (DoS) attack or an attempt to probe a known computer.

#### Impact

Note This policy setting has no effect if the unicast message is a response to a DHCP broadcast message that is sent by the computer. Windows Firewall always permits those DHCP responses. However, this policy setting can interfere with the NetBIOS messages that detect name conflicts.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile:DisableUnicastResponsesToMulticastBroadcast
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Standard Profile\Windows Firewall: Prohibit unicast response to multicast or broadcast requests
```

#### References

1. CCE-17364-1

<a id="rec-1-2-1-1-1-1-4"></a>

### 1.2.1.1.1.1.4 Configure 'Windows Firewall: Allow local program exceptions' (Manual)

*PDF pages 314-315*

> **Derived for automation** (not CIS text): Windows Firewall: Allow local program exceptions =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile\AuthorizedApplications:AllowUserPrefMerge

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Microsoft recommends that you avoid the use of this setting, unless required by your environment and your organization's business requirements. This policy setting controls whether administrators can use the Windows Firewall component in Control Panel to define a local program exceptions list.

#### Rationale

Granting program exeptions could expose the computer to network-based attacks, however not allowing any exceptions is likely to break some applications such as computer management tools

#### Impact

If you disable this policy setting, administrators will not be able to define a local program exceptions list; also, this configuration ensures that program exceptions only come from Group Policy. If this policy setting is enabled, local administrators are allowed to use Control Panel to define program exceptions locally. For enterprise client computers, there may be conditions that justify local program exceptions. These conditions may include applications that were not analyzed when the organization's firewall policy was created or new applications that require nonstandard port configuration. If you choose to enable the Windows Firewall: Allow local program exceptions setting for such situations, remember that the attack surface of the affected computers is increased.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile\AuthorizedApplications:AllowUserPrefMerge
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Standard Profile\Windows Firewall: Allow local program exceptions
```

#### References

1. CCE-16712-2

<a id="rec-1-2-1-1-1-1-5"></a>

### 1.2.1.1.1.1.5 Configure 'Windows Firewall: Allow inbound remote administration exception' (Manual)

*PDF pages 316-317*

> **Derived for automation** (not CIS text): Windows Firewall: Allow inbound remote administration exception =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile\RemoteAdminSettings:Enabled

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Many organizations take advantage of remote computer administration in their daily operations. To provide flexibility for remote administration, the Windows Firewall: Allow inbound remote administration exception setting is available. If you enable this setting, computers in your environment should accept remote administration requests from as few computers as possible. To maximize the protection provided by Windows Firewall, make sure to specify only the necessary IP addresses and subnets of computers that are used for remote administration.

#### Rationale

Some attacks have exploited the ports that are typically used by remote administration programs; Windows Firewall can help block these ports.

#### Impact

If this policy setting is enabled, the computer can receive the unsolicited incoming messages that are associated with remote administration on TCP ports 135 and 445. This policy setting also allows Svchost.exe and Lsass.exe to receive unsolicited incoming messages and allows hosted services to open additional dynamically-assigned ports, typically in the range of 1024 to 1034 but potentially anywhere from 1024 to 65535. If you enable this policy setting, you need to specify the IP addresses or subnets from which these incoming messages are allowed. If you configure the Windows Firewall: Allow inbound remote administration exception setting to Disabled, Windows Firewall makes none of the described exceptions. The impact of configuring this policy setting to Disabled may be unacceptable to many organizations because many remote administration tools and tools that scan for vulnerabilities will fail.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile\RemoteAdminSettings:Enabled
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Standard Profile\Windows Firewall: Allow inbound remote administration exception
```

#### References

1. CCE-16739-5

<a id="rec-1-2-1-1-1-1-6"></a>

### 1.2.1.1.1.1.6 Configure 'Windows Firewall: Allow inbound Remote Desktop exceptions' (Manual)

*PDF pages 318-319*

> **Derived for automation** (not CIS text): Windows Firewall: Allow inbound Remote Desktop exceptions =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile\Services\RemoteDesktop:Enabled

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Many organizations use Remote Desktop connections in their normal troubleshooting procedures or operations. To provide flexibility for remote administration, the Windows Firewall: Allow inbound Remote Desktop exceptions setting is available.

#### Rationale

Some attacks have exploited the ports that are typically used by Remote Desktop.

#### Impact

If you enable this policy setting, Windows Firewall opens TCP port 3389 for inbound connections. You must also specify the IP addresses or subnets from which these inbound messages are allowed. If you disable this policy setting, Windows Firewall blocks this port and prevents the computer from receiving Remote Desktop requests. If an administrator adds this port to a local port exceptions list in an attempt to open it, Windows Firewall does not open the port. Computers in your environment should accept Remote Desktop requests from as few computers as possible.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile\Services\RemoteDesktop:Enabled
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Standard Profile\Windows Firewall: Allow inbound Remote Desktop exceptions
```

#### References

1. CCE-17228-8

<a id="rec-1-2-1-1-1-1-7"></a>

### 1.2.1.1.1.1.7 Configure 'Windows Firewall: Allow inbound UPnP framework exceptions' (Manual)

*PDF pages 320-320*

> **Derived for automation** (not CIS text): Windows Firewall: Allow inbound UPnP framework exceptions =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile\Services\UPnPFramework:Enabled

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows a computer to receive unsolicited Plug and Play messages that are sent by network devices, such as routers with built-in firewalls. To receive these messages, Windows Firewall opens TCP port 2869 and UDP port 1900.

#### Rationale

Blocking UPnP network traffic effectively reduces the attack surface of computers in your environment.

#### Impact

If you enable the Windows Firewall: Allow inbound UPnP framework exceptions setting, Windows Firewall opens these ports so that the computer can receive Plug and Play messages. You must specify the IP addresses or subnets from which these inbound messages are allowed. If you disable this policy setting, Windows Firewall blocks these ports and prevents the computer from receiving Plug and Play messages.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile\Services\UPnPFramework:Enabled
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Standard Profile\Windows Firewall: Allow inbound UPnP framework exceptions
```

#### References

1. CCE-17360-9

<a id="rec-1-2-1-1-1-1-8"></a>

### 1.2.1.1.1.1.8 Configure 'Windows Firewall: Allow inbound file and printer sharing exception' (Manual)

*PDF pages 321-322*

> **Derived for automation** (not CIS text): Windows Firewall: Allow inbound file and printer sharing exception =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile\Services\FileAndPrint:Enabled

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting creates an exception that allows file and printer sharing. It configures Windows Firewall to open UDP ports 137 and 138 and TCP ports 139 and 445.

#### Rationale

Enabling access to file and printer sharing could cause a user to unknowingly expose sensitive data. Additionally, there have been vulnerabilities in the resource sharing features that have been remotely exploitable.

#### Impact

If you enable this policy setting, Windows Firewall opens these ports so that the computer can receive print jobs and requests for access to shared files. You must specify the IP addresses or subnets from which such messages are allowed. If you disable the Windows Firewall: Allow inbound file and printer sharing exception setting, Windows Firewall blocks these ports and prevents the computer from sharing files and printers. Note If any policy setting opens TCP port 445, Windows Firewall allows inbound ICMP echo request messages (such as those sent by the Ping utility), even if the Windows Firewall: Allow ICMP exceptions policy setting would block them. Policy settings that can open TCP port 445 include Windows Firewall: Allow inbound file and printer sharing exception, Windows Firewall: Allow inbound remote administration exception, and Windows Firewall: Define inbound port exceptions.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile\Services\FileAndPrint:Enabled
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Standard Profile\Windows Firewall: Allow inbound file and printer sharing exception
```

#### References

1. CCE-16584-5

<a id="rec-1-2-1-1-1-1-9"></a>

### 1.2.1.1.1.1.9 Configure 'Windows Firewall: Define inbound program exceptions' (Manual)

*PDF pages 323-324*

> **Derived for automation** (not CIS text): Windows Firewall: Define inbound program exceptions =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile\AuthorizedApplications:Enabled

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Microsoft recommends that you use this setting, if appropriate to your environment and your organization's business requirements, to help protect end user computers. Some applications may need to open and use network ports that are not typically allowed by Windows Firewall. The Windows Firewall: Define inbound program exceptions setting allows you to view and change the program exceptions list that is defined by Group Policy.

#### Rationale

There is risk that inbound exceptions will be made to programs that have software vulnerabilities, however, if exceptions are not allowed then management programs and other useful applications will fail.

#### Impact

If this policy setting is Enabled you can view and change the program exceptions list. If you add a program to this list and set its status to Enabled, that program can receive unsolicited incoming messages on any port that it requests Windows Firewall to open, even if that port is blocked by another setting. If you configure this policy setting to Disabled, the program exceptions list that is defined by Group Policy is deleted. Note If you type an invalid definition string, Windows Firewall adds it to the list without checking for errors. Because the entry is not checked, you can add programs that you have not installed yet. You can also accidentally create multiple exceptions for the same program with Scope or Status values that conflict.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile\AuthorizedApplications:Enabled
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Standard Profile\Windows Firewall: Define inbound program exceptions
```

#### References

1. CCE-16591-0

<a id="rec-1-2-1-1-1-1-10"></a>

### 1.2.1.1.1.1.10 Configure 'Windows Firewall: Allow local port exceptions' (Manual)

*PDF pages 325-326*

> **Derived for automation** (not CIS text): Windows Firewall: Allow local port exceptions =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile\GloballyOpenPorts:AllowUserPrefMerge

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

The Windows Firewall port exceptions list should be defined by Group Policy, which allows you to centrally manage and deploy your port exceptions and ensure that local administrators do not create less secure settings.

#### Rationale

Granting port exeptions could expose the computer to network-based attacks, however not allowing any exceptions is likely to break some applications such as computer management tools

#### Impact

If you enable the Windows Firewall: Define inbound port exceptions setting, you can view and change the port exceptions list that is defined by Group Policy. To view and modify the port exceptions list, configure the setting to Enabled and then click the Show button. Note that if you type an invalid definition string, Windows Firewall adds it to the list without checking for errors, which means that you can accidentally create multiple entries for the same port with Scope or Status values that conflict. If you disable the Windows Firewall: Define inbound port exceptions setting, the port exceptions list that is defined by Group Policy is deleted but other settings can continue to open or block ports. Also, if a local port exceptions list exists, it is ignored unless you enable the Windows Firewall: Allow local port exceptions setting. Note If any policy setting opens TCP port 445, Windows Firewall allows inbound ICMP echo request messages (such as those sent by the Ping utility), even if the Windows Firewall: Allow ICMP exceptions policy setting would block them. Policy settings that can open TCP port 445 include Windows Firewall: Allow inbound file and printer sharing exception, Windows Firewall: Allow inbound remote administration exception, and Windows Firewall: Define inbound port exceptions.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile\GloballyOpenPorts:AllowUserPrefMerge
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Standard Profile\Windows Firewall: Allow local port exceptions
```

#### References

1. CCE-16589-4

<a id="rec-1-2-1-1-1-1-11"></a>

### 1.2.1.1.1.1.11 Configure 'Windows Firewall: Prohibit notifications' (Manual)

*PDF pages 327-328*

> **Derived for automation** (not CIS text): Windows Firewall: Prohibit notifications =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile:DisableNotifications

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Windows Firewall can display notifications to users when a program requests that Windows Firewall add the program to the program exceptions list. This situation occurs when programs attempt to open a port and are not allowed to do so because of current Windows Firewall rules. The Windows Firewall: Prohibit notifications setting determines whether these settings are shown to the users. If you configure this policy setting to Enabled, Windows Firewall prevents the display of these notifications. If you configure it to Disabled, Windows Firewall allows the display of these notifications.

#### Rationale

Some organizations may prefer to avoid alarming users when firewall rules block certain types of network activity.

#### Impact

If you configure this policy setting to Enabled, Windows Firewall prevents the display of these notifications. If you configure it to Disabled, Windows Firewall allows the display of these notifications.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile:DisableNotifications
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Standard Profile\Windows Firewall: Prohibit notifications
```

#### References

1. CCE-17483-9

<a id="rec-1-2-1-1-1-1-12"></a>

### 1.2.1.1.1.1.12 Configure 'Windows Firewall: Do not allow exceptions' (Manual)

*PDF pages 329-330*

> **Derived for automation** (not CIS text): Windows Firewall: Do not allow exceptions =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile:DoNotAllowExceptions

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting caused Windows Firewall to block all unsolicited incoming messages. It overrides all other Windows Firewall settings that allow such messages. If you enable this policy setting in the Windows Firewall item in Control Panel, the Don't allow exceptions check box is selected and administrators cannot clear it.

#### Rationale

This policy setting provides a strong defense against external attackers and should be set to Enabled in situations in which you require complete protection from external attacks, such as the outbreak of a new network worm. If you set this policy setting to Disabled, Windows Firewall will be able to apply other policy settings that allow unsolicited incoming messages.

#### Impact

Many environments contain applications and services that must be allowed to receive inbound unsolicited communications as part of their normal operation. Such environments may need to configure the Windows Firewall: Do not allow exceptions setting to Disabled to allow those applications and services to run properly. However, before you configure this policy setting, you should test the environment to determine exactly what communications need to be allowed.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile:DoNotAllowExceptions
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Standard Profile\Windows Firewall: Do not allow exceptions
```

#### References

1. CCE-16593-6

<a id="rec-1-2-1-1-1-1-13"></a>

### 1.2.1.1.1.1.13 Configure 'Windows Firewall: Protect all network connections' (Manual)

*PDF pages 331-331*

> **Derived for automation** (not CIS text): Windows Firewall: Protect all network connections =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile:EnableFirewall

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting enables Windows Firewall, which replaces Internet Connection Firewall on all computers that run Windows Vista.

#### Rationale

If Windows Firewall: Protect all network connections is configured to Disabled, Windows Firewall is turned off and all other settings for Windows Firewall are ignored. This exposes the computer to potential network-based attacks.

#### Impact

None, this is the default configuration. If you enable this policy setting, Windows Firewall runs and ignores the setting for Computer Configuration\Administrative Templates\Network\Network Connections \Prohibit use of Internet Connection Firewall on your DNS domain network.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\StandardProfile:EnableFirewall
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Standard Profile\Windows Firewall: Protect all network connections
```

#### References

1. CCE-16760-1

## 1.2.1.1.1.2 Domain Profile

<a id="rec-1-2-1-1-1-2-1"></a>

### 1.2.1.1.1.2.1 Configure 'Windows Firewall: Allow inbound UPnP framework exceptions' (Manual)

*PDF pages 333-334*

> **Derived for automation** (not CIS text): Windows Firewall: Allow inbound UPnP framework exceptions =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\Services\UPnPFramework:Enabled

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Microsoft recommends that you avoid the use of this setting, unless required by your environment and your organization's business requirements. This policy setting allows a computer to receive unsolicited Plug and Play messages that are sent by network devices, such as routers with built-in firewalls. To receive these messages, Windows Firewall opens TCP port 2869 and UDP port 1900.

#### Rationale

Blocking UPnP network traffic effectively reduces the attack surface of computers in your environment.

#### Impact

If you enable the Windows Firewall: Allow inbound UPnP framework exceptions setting, Windows Firewall opens these ports so that the computer can receive Plug and Play messages. You must specify the IP addresses or subnets from which these inbound messages are allowed. If you disable this policy setting, Windows Firewall blocks these ports and prevents the computer from receiving Plug and Play messages.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\Services\UPnPFramework:Enabled
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Domain Profile\Windows Firewall: Allow inbound UPnP framework exceptions
```

#### References

1. CCE-16829-4

<a id="rec-1-2-1-1-1-2-2"></a>

### 1.2.1.1.1.2.2 Configure 'Windows Firewall: Do not allow exceptions' (Manual)

*PDF pages 335-336*

> **Derived for automation** (not CIS text): Windows Firewall: Do not allow exceptions =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile:DoNotAllowExceptions

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Microsoft recommends that you avoid the use of this setting, unless required by your environment and your organization's business requirements. This policy setting caused Windows Firewall to block all unsolicited incoming messages. It overrides all other Windows Firewall settings that allow such messages. If you enable this policy setting in the Windows Firewall item in Control Panel, the Don't allow exceptions check box is selected and administrators cannot clear it.

#### Rationale

This policy setting provides a strong defense against external attackers and should be set to Enabled in situations in which you require complete protection from external attacks, such as the outbreak of a new network worm. If you set this policy setting to Disabled, Windows Firewall will be able to apply other policy settings that allow unsolicited incoming messages.

#### Impact

Many environments contain applications and services that must be allowed to receive inbound unsolicited communications as part of their normal operation. Such environments may need to configure the Windows Firewall: Do not allow exceptions setting to Disabled to allow those applications and services to run properly. However, before you configure this policy setting, you should test the environment to determine exactly what communications need to be allowed.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile:DoNotAllowExceptions
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Domain Profile\Windows Firewall: Do not allow exceptions
```

#### References

1. CCE-17582-8

<a id="rec-1-2-1-1-1-2-3"></a>

### 1.2.1.1.1.2.3 Configure 'Windows Firewall: Allow local program exceptions' (Manual)

*PDF pages 337-338*

> **Derived for automation** (not CIS text): Windows Firewall: Allow local program exceptions =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\AuthorizedApplications:AllowUserPrefMerge

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting controls whether administrators can use the Windows Firewall component in Control Panel to define a local program exceptions list.

#### Rationale

Granting program exeptions could expose the computer to network-based attacks, however not allowing any exceptions is likely to break some applications such as computer management tools

#### Impact

If you disable this policy setting, administrators will not be able to define a local program exceptions list; also, this configuration ensures that program exceptions only come from Group Policy. If this policy setting is enabled, local administrators are allowed to use Control Panel to define program exceptions locally. For enterprise client computers, there may be conditions that justify local program exceptions. These conditions may include applications that were not analyzed when the organization's firewall policy was created or new applications that require nonstandard port configuration. If you choose to enable the Windows Firewall: Allow local program exceptions setting for such situations, remember that the attack surface of the affected computers is increased.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\AuthorizedApplications:AllowUserPrefMerge
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Domain Profile\Windows Firewall: Allow local program exceptions
```

#### References

1. CCE-17446-6

<a id="rec-1-2-1-1-1-2-4"></a>

### 1.2.1.1.1.2.4 Configure 'Windows Firewall: Allow local port exceptions' (Manual)

*PDF pages 339-340*

> **Derived for automation** (not CIS text): Windows Firewall: Allow local port exceptions =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\GloballyOpenPorts:AllowUserPrefMerge

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

The Windows Firewall port exceptions list should be defined by Group Policy, which allows you to centrally manage and deploy your port exceptions and ensure that local administrators do not create less secure settings.

#### Rationale

Granting port exeptions could expose the computer to network-based attacks, however not allowing any exceptions is likely to break some applications such as computer management tools

#### Impact

If you enable the Windows Firewall: Define inbound port exceptions setting, you can view and change the port exceptions list that is defined by Group Policy. To view and modify the port exceptions list, configure the setting to Enabled and then click the Show button. Note that if you type an invalid definition string, Windows Firewall adds it to the list without checking for errors, which means that you can accidentally create multiple entries for the same port with Scope or Status values that conflict. If you disable the Windows Firewall: Define inbound port exceptions setting, the port exceptions list that is defined by Group Policy is deleted but other settings can continue to open or block ports. Also, if a local port exceptions list exists, it is ignored unless you enable the Windows Firewall: Allow local port exceptions setting. Note If any policy setting opens TCP port 445, Windows Firewall allows inbound ICMP echo request messages (such as those sent by the Ping utility), even if the Windows Firewall: Allow ICMP exceptions policy setting would block them. Policy settings that can open TCP port 445 include Windows Firewall: Allow inbound file and printer sharing exception, Windows Firewall: Allow inbound remote administration exception, and Windows Firewall: Define inbound port exceptions.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\GloballyOpenPorts:AllowUserPrefMerge
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Domain Profile\Windows Firewall: Allow local port exceptions
```

#### References

1. CCE-17067-0

<a id="rec-1-2-1-1-1-2-5"></a>

### 1.2.1.1.1.2.5 Configure 'Windows Firewall: Allow inbound remote administration exception' (Manual)

*PDF pages 341-342*

> **Derived for automation** (not CIS text): Windows Firewall: Allow inbound remote administration exception =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\RemoteAdminSettings:Enabled

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Many organizations take advantage of remote computer administration in their daily operations. To provide flexibility for remote administration, the Windows Firewall: Allow inbound remote administration exception setting is available. If you enable this setting, computers in your environment should accept remote administration requests from as few computers as possible. To maximize the protection provided by Windows Firewall, make sure to specify only the necessary IP addresses and subnets of computers that are used for remote administration.

#### Rationale

Some attacks have exploited the ports that are typically used by remote administration programs; Windows Firewall can help block these ports.

#### Impact

If this policy setting is enabled, the computer can receive the unsolicited incoming messages that are associated with remote administration on TCP ports 135 and 445. This policy setting also allows Svchost.exe and Lsass.exe to receive unsolicited incoming messages and allows hosted services to open additional dynamically-assigned ports, typically in the range of 1024 to 1034 but potentially anywhere from 1024 to 65535. If you enable this policy setting, you need to specify the IP addresses or subnets from which these incoming messages are allowed. If you configure the Windows Firewall: Allow inbound remote administration exception setting to Disabled, Windows Firewall makes none of the described exceptions. The impact of configuring this policy setting to Disabled may be unacceptable to many organizations because many remote administration tools and tools that scan for vulnerabilities will fail.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\RemoteAdminSettings:Enabled
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Domain Profile\Windows Firewall: Allow inbound remote administration exception
```

#### References

1. CCE-17574-5

<a id="rec-1-2-1-1-1-2-6"></a>

### 1.2.1.1.1.2.6 Configure 'Windows Firewall: Allow inbound file and printer sharing exception' (Manual)

*PDF pages 343-344*

> **Derived for automation** (not CIS text): Windows Firewall: Allow inbound file and printer sharing exception =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\Services\FileAndPrint:Enabled

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting creates an exception that allows file and printer sharing. It configures Windows Firewall to open UDP ports 137 and 138 and TCP ports 139 and 445.

#### Rationale

Enabling access to file and printer sharing could cause a user to unknowingly expose sensitive data. Additionally, there have been vulnerabilities in the resource sharing features that have been remotely exploitable.

#### Impact

If you enable this policy setting, Windows Firewall opens these ports so that the computer can receive print jobs and requests for access to shared files. You must specify the IP addresses or subnets from which such messages are allowed. If you disable the Windows Firewall: Allow inbound file and printer sharing exception setting, Windows Firewall blocks these ports and prevents the computer from sharing files and printers. Note If any policy setting opens TCP port 445, Windows Firewall allows inbound ICMP echo request messages (such as those sent by the Ping utility), even if the Windows Firewall: Allow ICMP exceptions policy setting would block them. Policy settings that can open TCP port 445 include Windows Firewall: Allow inbound file and printer sharing exception, Windows Firewall: Allow inbound remote administration exception, and Windows Firewall: Define inbound port exceptions.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\Services\FileAndPrint:Enabled
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Domain Profile\Windows Firewall: Allow inbound file and printer sharing exception
```

#### References

1. CCE-16675-1

<a id="rec-1-2-1-1-1-2-7"></a>

### 1.2.1.1.1.2.7 Configure 'Windows Firewall: Allow ICMP exceptions' (Manual)

*PDF pages 345-346*

> **Derived for automation** (not CIS text): Windows Firewall: Allow ICMP exceptions =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\IcmpSettings:AllowInboundRouterRequest

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting defines the set of Internet Control Message Protocol (ICMP) message types that Windows Firewall allows. Utilities can use ICMP messages to determine the status of other computers. For example, Ping uses the echo request message. If you configure the Windows Firewall: Allow ICMP exceptions setting to Enabled, you must specify which ICMP message types Windows Firewall allows the computer to send or receive. When you configure this policy setting to Disabled, Windows Firewall blocks all unsolicited inbound ICMP message types and the listed outbound ICMP message types. As a result, utilities that rely on ICMP may fail. Many attacker tools take advantage of computers that accept ICMP message types and use these messages to mount a variety of attacks. However, some applications require some ICMP messages in order to function properly. Also, ICMP messages are used to estimate network performance when Group Policy is downloaded and processed; if ICMP messages are blocked, Group Policy may not be applied to affected systems. For that reason, it is recommended that you configure the Windows Firewall: Allow ICMP exceptions setting to Disabled whenever possible. If your environment requires some ICMP messages to get through Windows Firewall, configure this policy setting with the appropriate message types. Whenever the computer is on an untrusted network, the Windows Firewall: Allow ICMP exceptions setting should be configured to Disabled. Note If any policy setting opens TCP port 445, Windows Firewall allows inbound ICMP echo request messages (such as those sent by the Ping utility), even if the Windows Firewall: Allow ICMP exceptions policy setting would block them. Policy settings that can open TCP port 445 include Windows Firewall: Allow inbound file and printer sharing exception, Windows Firewall: Allow inbound remote administration exception, and Windows Firewall: Define inbound port exceptions.

#### Rationale

Many attacker tools take advantage of computers that accept ICMP message types and use these messages to mount a variety of attacks.

#### Impact

If you configure the Windows Firewall: Allow ICMP exceptions setting to Enabled, you must specify which ICMP message types Windows Firewall allows the computer to send or receive. When you configure this policy setting to Disabled, Windows Firewall blocks all unsolicited inbound ICMP message types and the listed outbound ICMP message types. As a result, utilities that rely on ICMP may fail. Some applications require some ICMP messages in order to function properly. Also, ICMP messages are used to estimate network performance when Group Policy is downloaded and processed; if ICMP messages are blocked, Group Policy may not be applied to affected systems. Note If any policy setting opens TCP port 445, Windows Firewall allows inbound ICMP echo request messages (such as those sent by the Ping utility), even if the Windows Firewall: Allow ICMP exceptions policy setting would block them. Policy settings that can open TCP port 445 include Windows Firewall: Allow inbound file and printer sharing exception, Windows Firewall: Allow inbound remote administration exception, and Windows Firewall: Define inbound port exceptions.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\IcmpSettings:AllowInboundRouterRequest
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Domain Profile\Windows Firewall: Allow ICMP exceptions
```

#### References

1. CCE-16671-0

<a id="rec-1-2-1-1-1-2-8"></a>

### 1.2.1.1.1.2.8 Configure 'Windows Firewall: Prohibit notifications' (Manual)

*PDF pages 347-348*

> **Derived for automation** (not CIS text): Windows Firewall: Prohibit notifications =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile:DisableNotifications

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Unless required by your environment and your organization's business requirements you may wish to avoid using this setting because the notifications can help users to understand why certain applications aren't working as expected. Windows Firewall can display notifications to users when a program requests that Windows Firewall add the program to the program exceptions list. This situation occurs when programs attempt to open a port and are not allowed to do so because of current Windows Firewall rules. The Windows Firewall: Prohibit notifications setting determines whether these settings are shown to the users.

#### Rationale

Some organizations may prefer to avoid alarming users when firewall rules block certain types of network activity.

#### Impact

If you configure this policy setting to Enabled, Windows Firewall prevents the display of these notifications. If you configure it to Disabled, Windows Firewall allows the display of these notifications.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile:DisableNotifications
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Domain Profile\Windows Firewall: Prohibit notifications
```

#### References

1. CCE-16710-6

<a id="rec-1-2-1-1-1-2-9"></a>

### 1.2.1.1.1.2.9 Configure 'Windows Firewall: Define inbound port exceptions' (Manual)

*PDF pages 349-350*

> **Derived for automation** (not CIS text): Windows Firewall: Define inbound port exceptions =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\GloballyOpenPorts:Enabled

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Microsoft recommends that you avoid the use of this setting, unless required by your environment and your organization's business requirements; specifying allowed applications using the Define inbound program exceptions is usually a more secure approach. The Windows Firewall port exceptions list should be defined by Group Policy, which allows you to centrally manage and deploy your port exceptions and ensure that local administrators do not create less secure settings.

#### Rationale

Granting port exeptions could expose the computer to network-based attacks, however not allowing any exceptions is likely to break some applications such as computer management tools

#### Impact

If you enable the Windows Firewall: Define inbound port exceptions setting, you can view and change the port exceptions list that is defined by Group Policy. To view and modify the port exceptions list, configure the setting to Enabled and then click the Show button. Note that if you type an invalid definition string, Windows Firewall adds it to the list without checking for errors, which means that you can accidentally create multiple entries for the same port with Scope or Status values that conflict. If you disable the Windows Firewall: Define inbound port exceptions setting, the port exceptions list that is defined by Group Policy is deleted but other settings can continue to open or block ports. Also, if a local port exceptions list exists, it is ignored unless you enable the Windows Firewall: Allow local port exceptions setting. Note If any policy setting opens TCP port 445, Windows Firewall allows inbound ICMP echo request messages (such as those sent by the Ping utility), even if the Windows Firewall: Allow ICMP exceptions policy setting would block them. Policy settings that can open TCP port 445 include Windows Firewall: Allow inbound file and printer sharing exception, Windows Firewall: Allow inbound remote administration exception, and Windows Firewall: Define inbound port exceptions.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\GloballyOpenPorts:Enabled
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Domain Profile\Windows Firewall: Define inbound port exceptions
```

#### References

1. CCE-16715-5

<a id="rec-1-2-1-1-1-2-10"></a>

### 1.2.1.1.1.2.10 Configure 'Windows Firewall: Protect all network connections' (Manual)

*PDF pages 351-351*

> **Derived for automation** (not CIS text): Windows Firewall: Protect all network connections =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile:EnableFirewall

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting enables Windows Firewall, which replaces Internet Connection Firewall on all computers that run Windows Vista.

#### Rationale

If Windows Firewall: Protect all network connections is configured to Disabled, Windows Firewall is turned off and all other settings for Windows Firewall are ignored. This exposes the computer to potential network-based attacks.

#### Impact

None, this is the default configuration. If you enable this policy setting, Windows Firewall runs and ignores the setting for Computer Configuration\Administrative Templates\Network\Network Connections \Prohibit use of Internet Connection Firewall on your DNS domain network.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile:EnableFirewall
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Domain Profile\Windows Firewall: Protect all network connections
```

#### References

1. CCE-17362-5

<a id="rec-1-2-1-1-1-2-11"></a>

### 1.2.1.1.1.2.11 Configure 'Windows Firewall: Prohibit unicast response to multicast or broadcast requests' (Manual)

*PDF pages 352-352*

> **Derived for automation** (not CIS text): Windows Firewall: Prohibit unicast response to multicast or broadcast requests =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile:DisableUnicastResponsesToMulticastBroadcast

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting helps prevent a computer from receiving unicast responses to its outgoing multicast or broadcast messages.

#### Rationale

Typically, you would not want to receive unicast responses to multicast or broadcast messages. Such responses can indicate a denial of service (DoS) attack or an attempt to probe a known computer.

#### Impact

Note This policy setting has no effect if the unicast message is a response to a DHCP broadcast message that is sent by the computer. Windows Firewall always permits those DHCP responses. However, this policy setting can interfere with the NetBIOS messages that detect name conflicts.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile:DisableUnicastResponsesToMulticastBroadcast
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Domain Profile\Windows Firewall: Prohibit unicast response to multicast or broadcast requests
```

#### References

1. CCE-16609-0

<a id="rec-1-2-1-1-1-2-12"></a>

### 1.2.1.1.1.2.12 Configure 'Windows Firewall: Define inbound program exceptions' (Manual)

*PDF pages 353-354*

> **Derived for automation** (not CIS text): Windows Firewall: Define inbound program exceptions =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\AuthorizedApplications:Enabled

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Some applications may need to open and use network ports that are not typically allowed by Windows Firewall. The Windows Firewall: Define inbound program exceptions setting allows you to view and change the program exceptions list that is defined by Group Policy.

#### Rationale

There is risk that inbound exceptions will be made to programs that have software vulnerabilities, however, if exceptions are not allowed then management programs and other useful applications will fail.

#### Impact

If this policy setting is Enabled you can view and change the program exceptions list. If you add a program to this list and set its status to Enabled, that program can receive unsolicited incoming messages on any port that it requests Windows Firewall to open, even if that port is blocked by another setting. If you configure this policy setting to Disabled, the program exceptions list that is defined by Group Policy is deleted. Note If you type an invalid definition string, Windows Firewall adds it to the list without checking for errors. Because the entry is not checked, you can add programs that you have not installed yet. You can also accidentally create multiple exceptions for the same program with Scope or Status values that conflict.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\AuthorizedApplications:Enabled
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Domain Profile\Windows Firewall: Define inbound program exceptions
```

#### Default Value

Disabled

#### References

1. CCE-16596-9

<a id="rec-1-2-1-1-1-2-13"></a>

### 1.2.1.1.1.2.13 Configure 'Windows Firewall: Allow inbound Remote Desktop exceptions' (Manual)

*PDF pages 355-356*

> **Derived for automation** (not CIS text): Windows Firewall: Allow inbound Remote Desktop exceptions =; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\Services\RemoteDesktop:Enabled

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Many organizations use Remote Desktop connections in their normal troubleshooting procedures or operations. To provide flexibility for remote administration, the Windows Firewall: Allow inbound Remote Desktop exceptions setting is available.

#### Rationale

Some attacks have exploited the ports that are typically used by Remote Desktop.

#### Impact

If you enable this policy setting, Windows Firewall opens TCP port 3389 for inbound connections. You must also specify the IP addresses or subnets from which these inbound messages are allowed. If you disable this policy setting, Windows Firewall blocks this port and prevents the computer from receiving Remote Desktop requests. If an administrator adds this port to a local port exceptions list in an attempt to open it, Windows Firewall does not open the port. Computers in your environment should accept Remote Desktop requests from as few computers as possible.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\Services\RemoteDesktop:Enabled
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Windows Firewall\Domain Profile\Windows Firewall: Allow inbound Remote Desktop exceptions
```

#### References

1. CCE-16825-2

## 1.2.2 System

## 1.2.2.1 Remote Assistance

<a id="rec-1-2-2-1-1"></a>

### 1.2.2.1.1 Configure 'Offer Remote Assistance' (Manual)

*PDF pages 358-359*

> **Derived for automation** (not CIS text): Offer Remote Assistance =; HKLM\Software\policies\Microsoft\Windows NT\Terminal Services:fAllowUnsolicited

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether a support person or an IT expert administrator can offer remote assistance to computers in your environment if a user does not explicitly request assistance first through a channel, such as e-mail, or Instant Messenger. Note The expert cannot connect to the computer unannounced or control it without permission from the user. When the expert tries to connect, the user can still choose to deny the connection or give the expert view-only privileges. The user must explicitly click the Yes button to allow the expert to remotely control the workstation after the Offer Remote Assistance setting is configured to Enabled. If this policy setting is enabled the following options are available: . Allow helpers to only view the computer . Allow helpers to remotely control the computer When you configure this policy setting, you can also specify a list of users or user groups known as helpers who may offer remote assistance. To configure the list of helpers 1. In the Offer Remote Assistance setting configuration window, click Show. A new window will open in which you can enter helper names. 2. Add each user or group to the Helper list in one of the following formats: . <Domain Name>\<User Name> . <Domain Name>\<Group Name> If this policy setting is disabled or not configured, users and or groups will not be able to offer unsolicited remote assistance to computer users in your environment.

#### Rationale

A user might be tricked and accept an unsolicited Remote Assistance offer from a malicious user.

#### Impact

Help desk and support personnel will not be able to proactively offer assistance, although they can still respond to user assistance requests.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\policies\Microsoft\Windows NT\Terminal Services:fAllowUnsolicited
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\System\Remote Assistance\Offer Remote Assistance
```

#### References

1. CCE-3617-8

<a id="rec-1-2-2-1-2"></a>

### 1.2.2.1.2 Configure 'Solicited Remote Assistance' (Manual)

*PDF pages 360-361*

> **Derived for automation** (not CIS text): Solicited Remote Assistance =; HKLM\Software\policies\Microsoft\Windows NT\Terminal Services:fAllowToGetHelp

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether remote assistance may be solicited from computers running Windows operating systems in your environment. You can enable this policy setting to allow users to solicit remote assistance from IT expert administrators. If the Solicited Remote Assistance setting is enabled, the following options are available: . Allow helpers to remotely control the computer . Allow helpers to only view the computer Also, the following options are available to configure the amount of time that a user help request remains valid: . Maximum ticket time (value): . Maximum ticket time (units): hours, minutes or days When a ticket (help request) expires, the user must send another request before an expert can connect to the computer. If you disable the Solicited Remote Assistance setting, users cannot send help requests and the expert cannot connect to their computers. If the Solicited Remote Assistance setting is not configured, users can configure solicited remote assistance through the Control Panel. The following settings are enabled by default in the Control Panel: Solicited Remote Assistance, Buddy support, and Remote control. The value for the Maximum ticket time is set to 30 days. If this policy setting is disabled, no one will be able to access Windows Vista client computers across the network.

#### Rationale

There is slight risk that a rogue administrator will gain access to another user's desktop session, however, they cannot connect to a user's computer unannounced or control it without permission from the user. When an expert tries to connect, the user can still choose to deny the connection or give the expert view-only privileges. The user must explicitly click the Yes button to allow the expert to remotely control the workstation.

#### Impact

If you enable this policy, users on this computer can use e-mail or file transfer to ask someone for help. Also, users can use instant messaging programs to allow connections to this computer, and you can configure additional Remote Assistance settings. If you disable this policy, users on this computer cannot use e-mail or file transfer to ask someone for help. Also, users cannot use instant messaging programs to allow connections to this computer. If you don't configure this policy, users can enable or disable Solicited (Ask for) Remote Assistance themselves in System Properties in Control Panel. Users can also configure Remote Assistance settings. If you enable this policy setting, you have two ways to allow helpers to provide Remote Assistance: "Allow helpers to only view the computer" or "Allow helpers to remotely control the computer." The "Maximum ticket time" setting sets a limit on the amount of time that a Remote Assistance invitation created by using e-mail or file transfer can remain open. The "Select the method for sending e-mail invitations" setting specifies which e-mail standard to use to send Remote Assistance invitations. Depending on your e-mail program, you can use either the Mailto standard (the invitation recipient connects through an Internet link) or the SMAPI (Simple MAPI) standard (the invitation is attached to your e-mail message). This setting is not available in Windows Vista since SMAPI is the only method supported. If you enable this policy you should also enable appropriate firewall exceptions to allow Remote Assistance communications.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\policies\Microsoft\Windows NT\Terminal Services:fAllowToGetHelp
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\System\Remote Assistance\Solicited Remote Assistance
```

#### References

1. CCE-3599-8

## 1.2.2.2 Internet Communication Management

## 1.2.2.2.1 Internet Communication settings

<a id="rec-1-2-2-2-1-1"></a>

### 1.2.2.2.1.1 Configure 'Turn off Windows Update device driver searching' (Manual)

*PDF pages 363-364*

> **Derived for automation** (not CIS text): Turn off Windows Update device driver searching =; HKLM\Software\Policies\Microsoft\Windows\DriverSearching:DontSearchWindowsUpdate

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting specifies whether Windows will search Windows Update for device drivers when no local drivers for a device are present. Note See also Turn off Windows Update device driver search prompt in Administrative Templates/System, which governs whether an administrator is prompted before Windows Update is searched for device drivers if a driver is not found locally.

#### Rationale

If users are able to download and install device drivers there is a small chance that they will install a driver that reduces system stability. There is an even smaller possibility that they will install a driver that includes malicious code. These risks are very low because Microsoft requires vendors to test drivers extensively before they can be published on Windows Update.

#### Impact

Users will not be able to download new or updated device drivers from Windows Update.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\DriverSearching:DontSearchWindowsUpdate
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off Windows Update device driver searching
```

#### Default Value

Disabled

#### References

1. CCE-17157-9

<a id="rec-1-2-2-2-1-2"></a>

### 1.2.2.2.1.2 Configure 'Turn off Search Companion content file updates' (Manual)

*PDF pages 365-365*

> **Derived for automation** (not CIS text): Turn off Search Companion content file updates =; HKLM\Software\Policies\Microsoft\SearchCompanion:DisableContentFileUpdates

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting specifies whether Search Companion should automatically download content updates during local and Internet searches.

#### Rationale

There is a small risk that users will unknowingly reveal sensitive information because of the topics they are searching for. This risk is very low because even if this setting is enabled users still must submit search queries to the desired search engine in order to perform searches.

#### Impact

Internet searches will still send the search text and information about the search to Microsoft and the chosen search provider. If you select Classic Search, the Search Companion feature will be unavailable. You can select Classic Search by clicking Start, Search, Change Preferences, and then Change Internet Search Behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\SearchCompanion:DisableContentFileUpdates
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off Search Companion content file updates
```

#### References

1. CCE-17531-5

<a id="rec-1-2-2-2-1-3"></a>

### 1.2.2.2.1.3 Configure 'Turn off Internet download for Web publishing and online ordering wizards' (Manual)

*PDF pages 366-366*

> **Derived for automation** (not CIS text): Turn off Internet download for Web publishing and online ordering wizards =; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer:NoWebServices

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting controls whether Windows will download a list of providers for the Web publishing and online ordering wizards.

#### Rationale

Although the risk is minimal, enabling this setting will reduce the possibility of a user unknowingly downloading malicious content through this feature.

#### Impact

If this policy setting is enabled, Windows is prevented from downloading providers; only the service providers cached in the local registry will display.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer:NoWebServices
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off Internet download for Web publishing and online ordering wizards
```

#### References

1. CCE-17382-3

<a id="rec-1-2-2-2-1-4"></a>

### 1.2.2.2.1.4 Configure 'Turn off the Windows Messenger Customer Experience Improvement Program' (Manual)

*PDF pages 367-367*

> **Derived for automation** (not CIS text): Turn off the Windows Messenger Customer Experience Improvement Program =; HKLM\Software\Policies\Microsoft\Messenger\Client:CEIP

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting specifies whether Windows Messenger can collect anonymous information about how the Windows Messenger software and service is used.

#### Rationale

Large enterprise environments may not want to have information collected from managed client computers.

#### Impact

Microsoft uses information collected through the Customer Experience Improvement Program to detect software flaws so that they can be corrected more quickly, enabling this setting will reduce the amount of data Microsoft is able to gather for this purpose.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Messenger\Client:CEIP
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off the Windows Messenger Customer Experience Improvement Program
```

#### References

1. CCE-17523-2

<a id="rec-1-2-2-2-1-5"></a>

### 1.2.2.2.1.5 Configure 'Turn off printing over HTTP' (Manual)

*PDF pages 368-368*

> **Derived for automation** (not CIS text): Turn off printing over HTTP =; HKLM\Software\Policies\Microsoft\Windows NT\Printers:DisableHTTPPrinting

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows you to disable the client computer's ability to print over HTTP, which allows the computer to print to printers on the intranet as well as the Internet.

#### Rationale

Information that is transmitted over HTTP through this capability is not protected and can be intercepted by malicious users. For this reason, it is not often used in enterprise environments.

#### Impact

If you enable this policy setting, the client computer will not be able to print to Internet printers over HTTP. This policy setting affects the client side of Internet printing only. Regardless of how it is configured, a computer could act as an Internet Printing server and make its shared printers available through HTTP.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows NT\Printers:DisableHTTPPrinting
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off printing over HTTP
```

#### References

1. CCE-17527-3

<a id="rec-1-2-2-2-1-6"></a>

### 1.2.2.2.1.6 Configure 'Turn off the "Publish to Web" task for files and folders' (Manual)

*PDF pages 369-369*

> **Derived for automation** (not CIS text): Turn off the "Publish to Web" task for files and folders =; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer:NoPublishingWizard

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting specifies whether the tasks Publish this file to the Web, Publish this folder to the Web, and Publish the selected items to the Web are available from File and Folder Tasks in Windows folders.

#### Rationale

Users may publish confidential or sensitive information to a public service outside of the control of the organization.

#### Impact

The Web Publishing wizard is used to download a list of providers and allow users to publish content to the Web.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer:NoPublishingWizard
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off the "Publish to Web" task for files and folders
```

#### References

1. CCE-17518-2

<a id="rec-1-2-2-2-1-7"></a>

### 1.2.2.2.1.7 Configure 'Turn off downloading of print drivers over HTTP' (Manual)

*PDF pages 370-370*

> **Derived for automation** (not CIS text): Turn off downloading of print drivers over HTTP =; HKLM\Software\Policies\Microsoft\Windows NT\Printers:DisableWebPnPDownload

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting controls whether the computer can download print driver packages over HTTP. To set up HTTP printing, printer drivers that are not available in the standard operating system installation might need to be downloaded over HTTP.

#### Rationale

Users might download drivers that include malicious code.

#### Impact

This policy setting does not prevent the client computer from printing to printers on the intranet or the Internet over HTTP. It only prohibits drivers that are not already installed locally from downloading.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows NT\Printers:DisableWebPnPDownload
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off downloading of print drivers over HTTP
```

#### References

1. CCE-17377-3

## 1.2.2.3 Group Policy

<a id="rec-1-2-2-3-1"></a>

### 1.2.2.3.1 Configure 'Registry policy processing' (Manual)

*PDF pages 372-373*

> **Derived for automation** (not CIS text): Registry policy processing =; HKLM\Software\Policies\Microsoft\Windows\Group Policy\{35378EAC-683F-11D2-A89A-00C04FBBCFA2}:NoBackgroundPolicy

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines when registry policies are updated. It affects all policies in the Administrative Templates folder, and any other policies that store values in the registry. If this policy setting is enabled, the following options are available: . Do not apply during periodic background processing. . Process even if the Group Policy objects have not changed. Some settings that are configured through the Administrative Templates are made in areas of the registry that are accessible to users. User changes to these settings will be overwritten if this policy setting is enabled.

#### Rationale

You can enable this setting and then select the Process even if the Group Policy objects have not changed option to ensure that the policies will be reprocessed even if none have been changed. This way, any unauthorized changes that might have been configured locally are forced to match the domainbased Group Policy settings again.

#### Impact

Group Policies will be reapplied every time they are refreshed, which could have a slight impact on performance.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Group Policy\{35378EAC-683F-11D2-A89A-00C04FBBCFA2}:NoBackgroundPolicy
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\System\Group Policy\Registry policy processing
```

#### References

1. CCE-8043-2

<a id="rec-1-2-2-3-2"></a>

### 1.2.2.3.2 Configure 'Do not apply during periodic background processing' (Manual)

*PDF pages 374-374*

> **Derived for automation** (not CIS text): Do not apply during periodic background processing =; HKLM\Software\Policies\Microsoft\Windows\Group Policy\{35378EAC-683F-11D2-A89A-00C04FBBCFA2}:NoBackgroundPolicy

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

If this policy setting is enabled, the following options are available: . Do not apply during periodic background processing. . Process even if the Group Policy objects have not changed.

#### Rationale

You can enable this setting and then select the Process even if the Group Policy objects have not changed option to ensure that the policies will be reprocessed even if none have been changed. This way, any unauthorized changes that might have been configured locally are forced to match the domainbased Group Policy settings again.

#### Impact

Group Policies will be reapplied every time they are refreshed, which could have a slight impact on performance.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Group Policy\{35378EAC-683F-11D2-A89A-00C04FBBCFA2}:NoBackgroundPolicy
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\System\Group Policy:Do not apply during periodic background processing
```

#### References

1. CCE-8043-2

<a id="rec-1-2-2-3-3"></a>

### 1.2.2.3.3 Configure 'Process even if the Group Policy objects have not changed' (Manual)

*PDF pages 375-375*

> **Derived for automation** (not CIS text): Process even if the Group Policy objects have not changed =; HKLM\Software\Policies\Microsoft\Windows\Group Policy\{35378EAC-683F-11D2-A89A-00C04FBBCFA2}:NoBackgroundPolicy

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

If this policy setting is enabled, the following options are available: . Do not apply during periodic background processing. . Process even if the Group Policy objects have not changed.

#### Rationale

You can enable this setting and then select the Process even if the Group Policy objects have not changed option to ensure that the policies will be reprocessed even if none have been changed. This way, any unauthorized changes that might have been configured locally are forced to match the domainbased Group Policy settings again.

#### Impact

Group Policies will be reapplied every time they are refreshed, which could have a slight impact on performance.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Group Policy\{35378EAC-683F-11D2-A89A-00C04FBBCFA2}:NoBackgroundPolicy
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\System\Group Policy:Process even if the Group Policy objects have not changed
```

#### References

1. CCE-8043-2

## 1.2.2.4 Remote Procedure Call

<a id="rec-1-2-2-4-1"></a>

### 1.2.2.4.1 Set 'RPC Endpoint Mapper Client Authentication' to 'Enabled' (Manual)

*PDF pages 377-377*

> **Derived for automation** (not CIS text): RPC Endpoint Mapper Client Authentication = Enabled; HKLM\Software\Policies\Microsoft\Windows NT\Rpc:EnableAuthEpResolution

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

If you enable this policy setting, client computers that communicate with this computer are forced to provide authentication before RPC communication can be established. By default, RPC clients do not use authentication to communicate with the RPC Server Endpoint Mapper Service when they request the endpoint of a server.

#### Rationale

Anonymous access to RPC services could result in accidental disclosure of information to unauthenticated users.

#### Impact

RPC clients will be forced to authenticate before they can begin communicating with the desired RPC service, this means that anonymous access will not be available and RPC clients that do not support authentication will fail.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows NT\Rpc:EnableAuthEpResolution
```

#### Remediation

Configure the following Group Policy setting to `Enabled`:

```
Computer Configuration\Administrative Templates\System\Remote Procedure Call\RPC Endpoint Mapper Client Authentication
```

#### Default Value

Disabled

#### References

1. CCE-8151-3

<a id="rec-1-2-2-4-2"></a>

### 1.2.2.4.2 Set 'Restrictions for Unauthenticated RPC clients' to 'Enabled:Authenticated' (Automated)

*PDF pages 378-379*

> **Derived for automation** (not CIS text): Restrictions for Unauthenticated RPC clients = Enabled:Authenticated; HKLM\Software\Policies\Microsoft\Windows NT\Rpc:RestrictRemoteClients

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting configures the RPC Runtime on an RPC server to restrict unauthenticated RPC clients from connecting to the RPC server. A client will be considered an authenticated client if it uses a named pipe to communicate with the server or if it uses RPC Security. RPC interfaces that have specifically asked to be accessible by unauthenticated clients may be exempt from this restriction, depending on the selected value for this policy.

#### Rationale

Unauthenticated RPC communication can create a security vulnerability.

#### Impact

RPC applications that do not authenticate unsolicited inbound connection requests may not work properly when this configuration is applied. Ensure you test applications before you deploy this policy setting throughout your environment. Although the Authenticated value for this policy setting is not completely secure, it can be useful for providing application compatibility in your environment.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows NT\Rpc:RestrictRemoteClients
```

#### Remediation

Configure the following Group Policy setting to `Enabled:Authenticated`:

```
Computer Configuration\Administrative Templates\System\Remote Procedure Call\Restrictions for Unauthenticated RPC clients
```

#### Default Value

Disabled

#### References

1. CCE-8527-4

## 1.2.2.5 Logon

<a id="rec-1-2-2-5-1"></a>

### 1.2.2.5.1 Configure 'Do not process the legacy run list' (Manual)

*PDF pages 381-382*

> **Derived for automation** (not CIS text): Do not process the legacy run list =; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\Explorer:DisableLocalMachineRun; HKLM\Software\Microsoft\Windows\CurrentVersion\Run . HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run You can enable the Do not process the legacy run list setting to help prevent a malicious user from running a program each time Windows Vista starts, which could compromise data on the computer or cause other harm. When this policy setting is enabled, certain system programs are prevented from running, such as antivirus software, and software distribution and monitoring software. It is recommended to evaluate the threat level to your environment before you determine whether to use this policy setting for your organization

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting causes the run list, which is a list of programs that Windows runs automatically when it starts, to be ignored. The customized run lists for Windows Vista are stored in the registry at the following locations: . HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Run . HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run You can enable the Do not process the legacy run list setting to help prevent a malicious user from running a program each time Windows Vista starts, which could compromise data on the computer or cause other harm. When this policy setting is enabled, certain system programs are prevented from running, such as antivirus software, and software distribution and monitoring software. It is recommended to evaluate the threat level to your environment before you determine whether to use this policy setting for your organization.

#### Rationale

A malicious user could configure a program to be run each time Windows starts that could compromise data on the computer or cause other harm.

#### Impact

If you enable this setting, certain computer programs such as antivirus software and software distribution and monitoring software are also prevented from execution. You should evaluate the threat level to your environment that this setting is designed to safeguard against before you decide on a strategy to use this setting for your organization.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\Explorer:DisableLocalMachineRun
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\System\Logon\Do not process the legacy run list
```

#### Default Value

Disabled

#### References

1. CCE-17034-0

<a id="rec-1-2-2-5-2"></a>

### 1.2.2.5.2 Configure 'Do not process the run once list' (Manual)

*PDF pages 383-384*

> **Derived for automation** (not CIS text): Do not process the run once list =; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\Explorer:DisableLocalMachineRunOnce

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting causes the run once list, which is the list of programs that Windows Vista runs automatically when it starts, to be ignored. This policy setting differs from the Do not process the legacy run list setting in that programs on this list will run once the next time the client computer restarts and an administrator logs on. Setup and installation programs are sometimes added to this list to complete installations after a client computer restarts. If you enable this policy setting, attackers generally cannot use the run once list to launch rogue applications, which was a common method of attack in the past. A malicious user can exploit the run once list to install a program that may compromise the security of Windows Vistabased client computers, however since editing this list requires administrator privileges the importance of configuring this setting is not high.

#### Rationale

A malicious user can exploit the run once list to install a program that may compromise the security of Windows clients.

#### Impact

If you enable the Do not process the run once list setting you should experience minimal functionality loss for users in your environment, especially if the clients have been configured with all of your organization's standard software before you apply this setting through Group Policy. However, this configuration may prevent some setup and installation programs, such as Internet Explorer, from working properly.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\Explorer:DisableLocalMachineRunOnce
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\System\Logon\Do not process the run once list
```

#### Default Value

Disabled

#### References

1. CCE-17148-8

## 1.2.3 Windows Components

## 1.2.3.1 AutoPlay Policies

<a id="rec-1-2-3-1-1"></a>

### 1.2.3.1.1 Set 'Turn off Autoplay' to 'Enabled:All drives' (Automated)

*PDF pages 386-387*

> **Derived for automation** (not CIS text): Turn off Autoplay = Enabled:All drives; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer:NoDriveTypeAutoRun

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Autoplay starts to read from a drive as soon as you insert media in the drive, which causes the setup file for programs or audio media to start immediately. An attacker could use this feature to launch a program to damage the computer or data on the computer. You can enable the Turn off Autoplay setting to disable the Autoplay feature. Autoplay is disabled by default on some removable drive types, such as floppy disk and network drives, but not on CD-ROM drives. Note You cannot use this policy setting to enable Autoplay on computer drives in which it is disabled by default, such as floppy disk and network drives.

#### Rationale

An attacker could use this feature to launch a program to damage a client computer or data on the computer.

#### Impact

Users will have to manually launch setup or installation programs that are provided on removable media.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer:NoDriveTypeAutoRun
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`. Then set the available option to `All drives`.

```
Computer Configuration\Administrative Templates\Windows Components\AutoPlay Policies\Turn off Autoplay
```

#### Default Value

Not Configured

#### References

1. CCE-3597-2

## 1.2.3.2 Windows Update

<a id="rec-1-2-3-2-1"></a>

### 1.2.3.2.1 Configure 'Configure Automatic Updates' (Manual)

*PDF pages 389-390*

> **Derived for automation** (not CIS text): Configure Automatic Updates =; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU:NoAutoUpdate

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting specifies whether computers in your environment will receive security updates from Windows Update or WSUS. If you configure this policy setting to Enabled, the operating system will recognize when a network connection is available and then use the network connection to search Windows Update or your designated intranet site for updates that apply to them. After you configure this policy setting to Enabled, select one of the following three options in the Configure Automatic Updates Properties dialog box to specify how the service will work: . Notify before downloading any updates and notify again before installing them. . Download the updates automatically and notify when they are ready to be installed. (Default setting) . Automatically download updates and install them on the schedule specified below. If you disable this policy setting, you will need to download and manually install any available updates from Windows Update.

#### Rationale

Although each version of Windows is thoroughly tested before release, it is possible that problems will be discovered after the products are shipped. The Configure Automatic Updates setting can help you ensure that the computers in your environment will always have the most recent critical operating system updates and service packs installed.

#### Impact

Critical operating system updates and service packs will automatically download and install at 3:00 A.M. daily.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WindowsUpdate\AU:NoAutoUpdate
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Windows Components\Windows Update\Configure Automatic Updates
```

#### Default Value

Download the updates automatically and notify when they are ready to be installed

#### References

1. CCE-3740-8

<a id="rec-1-2-3-2-2"></a>

### 1.2.3.2.2 Configure 'Specify intranet Microsoft update service location' (Manual)

*PDF pages 391-392*

> **Derived for automation** (not CIS text): Specify intranet Microsoft update service location =; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate:WUServer

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows you to specify an intranet server to host updates from the Microsoft Update Web site. You can then use this update service location to automatically update computers on your network. The Automatic Updates client will search this service for updates that apply to the computers on your network. To use the Specify intranet Microsoft update service location setting, you must set two server name values: the server from which the Automatic Updates client detects and downloads updates, and the server to which updated workstations upload statistics. You can set both values to be the same server. If you enable the Specify intranet Microsoft update service location setting, the Automatic Updates client will connect to the specified intranet Microsoft update service server (instead of Windows Update) to search for and download updates. This configuration allows end users in your organization to avoid firewall issues, and provides you with an opportunity to test updates before you deploy them. If you disable or do not configure this policy setting, the Automatic Updates client will connect directly to the Windows Update site on the Internet (if Automatic Updates is not disabled by Group Policy or user preference).

#### Rationale

By default, Automatic Updates will attempt to download updates from the Microsoft Windows Update Web site. Some organizations want to verify that all new updates are compatible with their particular environment before they are deployed. Also, if you configure an internal Software Update Services (SUS) server you will help reduce the load on perimeter firewalls, routers, and proxy servers, as well as the load on external network links.

#### Impact

Critical updates and service packs will have to be proactively managed by the organization's IT staff.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WindowsUpdate:WUServer
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Windows Components\Windows Update\Specify intranet Microsoft update service location
```

#### Default Value

Disabled

#### References

1. CCE-17311-2

<a id="rec-1-2-3-2-3"></a>

### 1.2.3.2.3 Configure 'Set the intranet statistics server' (Manual)

*PDF pages 393-393*

> **Derived for automation** (not CIS text): Set the intranet statistics server =; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate:WUServer

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows you to specify an intranet server to host updates from the Microsoft Update Web site.

#### Rationale

By default, Automatic Updates will attempt to download updates from the Microsoft Windows Update Web site. Some organizations want to verify that all new updates are compatible with their particular environment before they are deployed. Also, if you configure an internal Software Update Services (SUS) server you will help reduce the load on perimeter firewalls, routers, and proxy servers, as well as the load on external network links.

#### Impact

Critical updates and service packs will have to be proactively managed by the organization's IT staff.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WindowsUpdate:WUServer
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Windows Components\Windows Update:Set the intranet statistics server
```

#### Default Value

Disabled

#### References

1. CCE-17311-2

<a id="rec-1-2-3-2-4"></a>

### 1.2.3.2.4 Configure 'Set the intranet update service for detecting updates' (Manual)

*PDF pages 394-394*

> **Derived for automation** (not CIS text): Set the intranet update service for detecting updates =; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate:WUServer

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows you to specify an intranet server to host updates from the Microsoft Update Web site.

#### Rationale

By default, Automatic Updates will attempt to download updates from the Microsoft Windows Update Web site. Some organizations want to verify that all new updates are compatible with their particular environment before they are deployed. Also, if you configure an internal Software Update Services (SUS) server you will help reduce the load on perimeter firewalls, routers, and proxy servers, as well as the load on external network links.

#### Impact

Critical updates and service packs will have to be proactively managed by the organization's IT staff.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WindowsUpdate:WUServer
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Windows Components\Windows Update:Set the intranet update service for detecting updates
```

#### Default Value

Disabled

#### References

1. CCE-17311-2

<a id="rec-1-2-3-2-5"></a>

### 1.2.3.2.5 Configure 'No auto-restart with logged on users for scheduled automatic updates installations' (Manual)

*PDF pages 395-396*

> **Derived for automation** (not CIS text): No auto-restart with logged on users for scheduled automatic updates installations =; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU:NoAutoRebootWithLoggedOnUsers

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting specifies that Automatic Updates will wait for computers to be restarted by the users who are logged on to them to complete a scheduled installation. If you enable the No auto-restart for scheduled Automatic Updates installations setting, Automatic Updates does not restart computers automatically during scheduled installations. Instead, Automatic Updates notifies users to restart their computers to complete the installations. You should note that Automatic Updates will not be able to detect future updates until restarts occur on the affected computers. If you disable or do not configure this setting, Automatic Updates will notify users that their computers will automatically restart in 5 minutes to complete the installations. The possible values for the No auto-restart for scheduled Automatic Updates installations setting are: . Enabled . Disabled . Not Configured Note: This setting applies only when you configure Automatic Updates to perform scheduled update installations. If you configure the Configure Automatic Updates setting to Disabled, this setting has no effect.

#### Rationale

Sometimes updates require updated computers to be restarted to complete an installation. If the computer cannot restart automatically, then the most recent update will not completely install and no new updates will download to the computer until it is restarted.

#### Impact

If you enable this policy setting, the operating systems on the servers in your environment will restart themselves automatically. For critical servers this could lead to temporary but unexpected, DoS conditions.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WindowsUpdate\AU:NoAutoRebootWithLoggedOnUsers
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Windows Components\Windows Update\No auto-restart with logged on users for scheduled automatic updates installations
```

#### Default Value

Enabled

#### References

1. CCE-3277-1

<a id="rec-1-2-3-2-6"></a>

### 1.2.3.2.6 Configure 'Do not display 'Install Updates and Shut Down' option in Shut Down Windows dialog box' (Manual)

*PDF pages 397-398*

> **Derived for automation** (not CIS text): Do not display 'Install Updates and Shut Down' option in Shut Down Windows dialog box =; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU:NoAUShutdownOption

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows you to manage whether the Install Updates and Shut Down option is displayed in the Shut Down Windows dialog box. This policy setting works in conjunction with the following Do not adjust default option to ‘Install Updates and Shut Down' in Shut Down Windows Dialog box setting.

#### Rationale

Updates are important for maintaining the ongoing security of a computer, therefore this setting should not be enabled.

#### Impact

If you disable this policy setting, the Install Updates and Shut Down option will display in the Shut Down Windows dialog box if updates are available when the user selects the Shut Down option in the Start menu.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WindowsUpdate\AU:NoAUShutdownOption
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Windows Components\Windows Update\Do not display 'Install Updates and Shut Down' option in Shut Down Windows dialog box
```

#### Default Value

Disabled

#### References

1. CCE-17307-0

<a id="rec-1-2-3-2-7"></a>

### 1.2.3.2.7 Configure 'Do not adjust default option to 'Install Updates and Shut Down' in Shut Down Windows dialog box' (Manual)

*PDF pages 399-400*

> **Derived for automation** (not CIS text): Do not adjust default option to 'Install Updates and Shut Down' in Shut Down Windows dialog box =; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU:NoAUAsDefaultShutdownOption

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows you to manage whether the 'Install Updates and Shut Down' option is allowed to be the default choice in the Shut Down Windows dialog. Note that this policy setting has no impact if the Computer Configuration\Administrative Templates\Windows Components\Windows Update\Do not display 'Install Updates and Shut Down' option in Shut Down Windows dialog box policy setting is enabled.

#### Rationale

Updates are important for maintaining the ongoing security of a computer, therefore this setting should not be enabled.

#### Impact

If you enable this policy setting, the user's last shut down choice (Hibernate, Restart, etc.) is the default option in the Shut Down Windows dialog box, regardless of whether the 'Install Updates and Shut Down' option is available in the 'What do you want the computer to do?' list. If you disable or do not configure this policy setting, the 'Install Updates and Shut Down' option will be the default option in the Shut Down Windows dialog box if updates are available for installation at the time the user selects the Shut Down option in the Start menu.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WindowsUpdate\AU:NoAUAsDefaultShutdownOption
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Windows Components\Windows Update\Do not adjust default option to 'Install Updates and Shut Down' in Shut Down Windows dialog box
```

#### Default Value

Disabled

#### References

1. CCE-17320-3

<a id="rec-1-2-3-2-8"></a>

### 1.2.3.2.8 Configure 'Reschedule Automatic Updates scheduled installations' (Manual)

*PDF pages 401-402*

> **Derived for automation** (not CIS text): Reschedule Automatic Updates scheduled installations =; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU:RescheduleWaitTimeEnabled

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines the amount of time before previously scheduled Automatic Update installations will proceed after system startup. If you configure this policy setting to Enabled, a previously scheduled installation will begin after a specified number of minutes when you next start the computer. If you configure this policy setting to Disabled or Not configured, previously scheduled installations will occur during the next regularly scheduled installation time. Note: This policy setting only works when Automatic Updates is configured to perform scheduled update installations. If the Configure Automatic Updates setting is Disabled, the Reschedule Automatic Updates scheduled installations setting has no effect. You can enable the latter two settings to ensure that previously missed installations will be scheduled to install each time the computer restarts.

#### Rationale

If Automatic Updates is not forced to wait a few minutes after a restart, computers in your environment might not have enough time to completely start all of their applications and services. If you specify enough time after a restart, new update installations should not conflict with the computer's startup procedures.

#### Impact

Automatic Updates will not start until 10 minutes after the computer restarts.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WindowsUpdate\AU:RescheduleWaitTimeEnabled
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Windows Components\Windows Update\Reschedule Automatic Updates scheduled installations
```

#### Default Value

Disabled

#### References

1. CCE-3661-6

## 1.2.3.3 Windows Messenger

<a id="rec-1-2-3-3-1"></a>

### 1.2.3.3.1 Configure 'Do not allow Windows Messenger to be run' (Manual)

*PDF pages 404-404*

> **Derived for automation** (not CIS text): Do not allow Windows Messenger to be run =; HKLM\Software\Policies\Microsoft\Messenger\Client:PreventRun

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

You can enable the setting for Do not allow Windows Messenger to be run to disable Windows Messenger and prevent the program from running. Note: This setting only affects Windows Messenger software included in Windows XP. This setting will not prevent users from running MSN Messenger or Windows Live Messenger.

#### Rationale

Because this application has been used for malicious purposes such as spam, the distribution of malicious software, and disclosure of sensitive data, Microsoft recommends to enable this setting.

#### Impact

Users will be unable to use Windows Messenger.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Messenger\Client:PreventRun
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Windows Components\Windows Messenger\Do not allow Windows Messenger to be run
```

#### References

1. CCE-3658-2

## 1.2.3.4 Remote Desktop Services

## 1.2.3.4.1 Remote Desktop Connection Client

<a id="rec-1-2-3-4-1-1"></a>

### 1.2.3.4.1.1 Configure 'Do not allow passwords to be saved' (Manual)

*PDF pages 406-406*

> **Derived for automation** (not CIS text): Do not allow passwords to be saved =; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:DisablePasswordSaving

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting helps prevent Terminal Services clients from saving passwords on a computer. Note If this policy setting was previously configured as Disabled or Not configured, any previously saved passwords will be deleted the first time a Terminal Services client disconnects from any server.

#### Rationale

An attacker with physical access to the computer may be able to break the protection guarding saved passwords. An attacker who compromises a user's account and connects to their computer could use saved passwords to gain access to additional hosts.

#### Impact

If you enable this policy setting, the password saving checkbox is disabled for Terminal Services clients and users will not be able to save passwords.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:DisablePasswordSaving
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Connection Client\Do not allow passwords to be saved
```

#### References

1. CCE-17047-2

## 1.2.3.4.2 Remote Desktop Session Host

## 1.2.3.4.2.1 Device and Resource Redirection

<a id="rec-1-2-3-4-2-1-1"></a>

### 1.2.3.4.2.1.1 Configure 'Do not allow drive redirection' (Manual)

*PDF pages 408-408*

> **Derived for automation** (not CIS text): Do not allow drive redirection =; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:fDisableCdm

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting prevents users from sharing the local drives on their client computers to Terminal Servers that they access. Mapped drives appear in the session folder tree in Windows Explorer in the following format: \\TSClient\$ If local drives are shared they are left vulnerable to intruders who want to exploit the data that is stored on them.

#### Rationale

Data could be forwarded from the user's Terminal Server session to the user's local computer without any direct user interaction.

#### Impact

Drive redirection will not be possible.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:fDisableCdm
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Device and Resource Redirection\Do not allow drive redirection
```

#### Default Value

Disabled

#### References

1. CCE-17051-4

## 1.2.3.4.2.2 Connections

<a id="rec-1-2-3-4-2-2-1"></a>

### 1.2.3.4.2.2.1 Configure 'Allow users to connect remotely using Remote Desktop Services' (Manual)

*PDF pages 410-411*

> **Derived for automation** (not CIS text): Allow users to connect remotely using Remote Desktop Services =; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:Not Configured

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows you to control if users can connect to a computer using Terminal Services or Remote Desktop.

#### Rationale

Any account with the Allow log on through Terminal Services user right can log on to the remote console of the computer. If you do not restrict access to legitimate users who need to log on to the console of the computer, unauthorized users could download and execute malicious code to elevate their privileges.

#### Impact

If this setting is enabled legitimate users will be unable to use Terminal Services or Remote Desktop, this could make it more difficult for help desk technicians to troubleshoot and resove problems remotely. It would also make it impossible to use Terminal Services for hosting shared applications.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:Not Configured
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Connections\Allow users to connect remotely using Remote Desktop Services
```

#### Default Value

Disabled

#### References

1. CCE-3790-3

## 1.2.3.4.2.3 Security

<a id="rec-1-2-3-4-2-3-1"></a>

### 1.2.3.4.2.3.1 Configure 'Set client connection encryption level' (Manual)

*PDF pages 413-413*

> **Derived for automation** (not CIS text): Set client connection encryption level =; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:MinEncryptionLevel

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting specifies whether the computer that is about to host the remote connection will enforce an encryption level for all data sent between it and the client computer for the remote session.

#### Rationale

If Terminal Server client connections are allowed that use low level encryption, it is more likely that an attacker will be able to decrypt any captured Terminal Services network traffic.

#### Impact

Clients that do not support 128-bit encryption will be unable to establish Terminal Server sessions.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:MinEncryptionLevel
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Security\Set client connection encryption level
```

#### References

1. CCE-3812-5

<a id="rec-1-2-3-4-2-3-2"></a>

### 1.2.3.4.2.3.2 Configure 'Always prompt for password upon connection' (Manual)

*PDF pages 414-415*

> **Derived for automation** (not CIS text): Always prompt for password upon connection =; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:fPromptForPassword

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting specifies whether Terminal Services always prompts the client computer for a password upon connection. You can use this policy setting to enforce a password prompt for users who log on to Terminal Services, even if they already provided the password in the Remote Desktop Connection client. By default, Terminal Services allows users to automatically log on if they enter a password in the Remote Desktop Connection client. The Always prompt client for password upon connection setting is configured to Enabled for both of the environments that are discussed in this guide. Note If you do not configure this policy setting, the local computer administrator can use the Terminal Services Configuration tool to either allow or prevent passwords from being automatically sent.

#### Rationale

Users have the option to store both their username and password when they create a new Remote Desktop connection shortcut. If the server that runs Terminal Services allows users who have used this feature to log on to the server but not enter their password, then it is possible that an attacker who has gained physical access to the user's computer could connect to a Terminal Server through the Remote Desktop connection shortcut, even though they may not know the user's password.

#### Impact

Users will always have to enter their password when they establish new Terminal Server sessions.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:fPromptForPassword
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Security\Always prompt for password upon connection
```

#### References

1. CCE-3666-5

## 1.2.3.5 Windows Error Reporting

## 1.2.3.5.1 Advanced Error Reporting Settings

<a id="rec-1-2-3-5-1-1"></a>

### 1.2.3.5.1.1 Configure 'Report operating system errors' (Manual)

*PDF pages 417-418*

> **Derived for automation** (not CIS text): Report operating system errors =; HKLM\Software\Policies\Microsoft\PCHealth\ErrorReporting:IncludeKernelFaults

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting controls whether errors are reported. If you configure the Report Errors setting to Enabled, users have the ability to report errors when they occur. Errors can be reported to Microsoft through the Internet or to local file shares in the users' organizations. The possible values for the Report Errors setting are: . Enabled with options for: . Do not display links to any Microsoft provided more information Web sites. If you select this option, no links are displayed for Microsoft Web sites that may have more information about the error message. . Do not collect additional files. If you select this option, no additional files are collected to include in error reports. . Do not collect additional machine data. If you select this option, no additional information about the computer on which the error occurred is included in error reports. . Force queue mode for application errors. If you select this option, users do not have an option to send an error report. Instead, the error is placed in a queue directory, and the next administrator who logs on to the computer decides whether to report the error. . Corporate upload file path. You can select this option to specify a Universal Naming Convention (UNC) path to a file share where error reports are uploaded. This option also enables the Corporate Error Reporting tool. . Replace instances of the word Microsoft. If you select this option, you can customize the error reporting dialog boxes with your organization's name. . Disabled . Not Configured If you do not configure this policy setting, users cannot adjust the setting in the Control Panel. The default configuration is Enabled in Windows XP Professional and Disabled in Windows Server 2003. If the Report Errors setting is enabled, it will override any settings that are made through the Control Panel for error reporting. This configuration will also enforce the default values for any error reporting policies that are not configured.

#### Rationale

In its default configuration, the Windows Corporate Error Reporting features of Windows XP and Office will send data to Microsoft that some organizations may prefer to keep confidential. The Microsoft privacy statement for Windows Corporate Error Reporting ensures that Microsoft will not misuse data that is collected through Windows Corporate Error Reporting. However, some organizations may want to configure this feature so that no information is transmitted outside of the organization without first being reviewed by a trusted member of the IT team. Conversely, if error reporting is disabled completely, it is more difficult for Microsoft to identify and diagnose new bugs. Organizations that develop their own internal business applications can also take advantage of Windows Corporate Error Reporting to track down problems within their code. A reasonable configuration that ensures privacy and uses Windows Corporate Error Reporting effectively is to set up your own internal Corporate Error Reporting (CER) servers. Configure your client computers to point to these servers when they have error reports to submit. An administrator can then review the reports on the CER server and generate an aggregate report for Microsoft that contains no confidential information.

#### Impact

Error reporting will be enabled, and new error reports will be sent to the CER server.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\PCHealth\ErrorReporting:IncludeKernelFaults
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Windows Components\Windows Error Reporting\Advanced Error Reporting Settings\Report operating system errors
```

#### Default Value

Enabled

#### References

1. CCE-17294-0

<a id="rec-1-2-3-5-2"></a>

### 1.2.3.5.2 Configure 'Display Error Notification' (Manual)

*PDF pages 419-420*

> **Derived for automation** (not CIS text): Display Error Notification =; HKLM\Software\Policies\Microsoft\PCHealth\ErrorReporting:ShowUI

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

You can use this policy setting to control whether or not a user may report an error. When this policy setting is enabled, the user will be notified that an error has occurred and provided with access to details about the error. If the Report Errors setting is also enabled, the user will also be provided with a choice of whether to report the error. If you do not enable the Display Error Notification setting, the user is not provided with a choice of whether to report errors. If you enable the Report Errors setting errors will be automatically reported, but the user will not be notified when they occur. It is useful to disable this setting for server computers that do not have interactive users. If you do not configure this setting, users can adjust it through the Control Panel, which is set to Enable notification by default in Windows XP and Disable notification in Windows Server 2003.

#### Rationale

If they are provided with the choice of whether or not to report errors, users may not comply with your organization's guidelines on error reporting. If you configure this policy setting to Disabled, users will not see error report messages.

#### Impact

Users will not see error report messages when they are generated.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\PCHealth\ErrorReporting:ShowUI
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Windows Components\Windows Error Reporting\Display Error Notification
```

#### Default Value

Disabled

#### References

1. CCE-17289-0

## 1.2.3.6 NetMeeting

<a id="rec-1-2-3-6-1"></a>

### 1.2.3.6.1 Configure 'Disable remote Desktop Sharing' (Manual)

*PDF pages 422-422*

> **Derived for automation** (not CIS text): Disable remote Desktop Sharing =; HKLM\:Not Configured

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting disables the remote desktop sharing feature of NetMeeting. If you enable this policy setting, users will not be able to configure NetMeeting to allow remote control of the local desktop.

#### Rationale

When this policy setting is enabled, users will not be able to use the remote desktop sharing feature of NetMeeting.

#### Impact

Users will be unable to configure remote desktop sharing through NetMeeting, although they may still be able to use the Windows Remote Assistance and Remote Desktop features if you have left them enabled.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\:Not Configured
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Windows Components\NetMeeting\Disable remote Desktop Sharing
```

#### Default Value

Disabled

#### References

1. CCE-2909-0

## 1.2.3.7 Windows Installer

<a id="rec-1-2-3-7-1"></a>

### 1.2.3.7.1 Set 'Always install with elevated privileges' to 'Disabled' (Automated)

*PDF pages 424-425*

> **Derived for automation** (not CIS text): Always install with elevated privileges = Disabled; HKLM\Software\Policies\Microsoft\Windows\Installer:AlwaysInstallElevated

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Directs Windows Installer to use system permissions when it installs any program on the system. This setting extends elevated privileges to all programs. These privileges are usually reserved for programs that have been assigned to the user (offered on the desktop), assigned to the computer (installed automatically), or made available in Add or Remove Programs in Control Panel. This setting lets users install programs that require access to directories that the user might not have permission to view or change, including directories on highly restricted computers. If you disable this setting or do not configure it, the system applies the current user's permissions when it installs programs that a system administrator does not distribute or offer. Note: This setting appears both in the Computer Configuration and User Configuration folders. To make this setting effective, you must enable the setting in both folders. Caution: Skilled users can take advantage of the permissions this setting grants to change their privileges and gain permanent access to restricted files and folders. Note that the User Configuration version of this setting is not guaranteed to be secure.

#### Rationale

Users with limited privileges can exploit this feature by creating a Windows Installer installation package that creates a new local account that belongs to the local built-in Administrators group, adds their current account to the local built-in Administrators group, installs malicious software, or performs other unauthorized activities.

#### Impact

Windows Installer will apply the current user's permissions when it installs programs, this will prevent standard users from installing applications that affect system-wide configuration items.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Installer:AlwaysInstallElevated
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Windows Installer\Always install with elevated privileges
```

#### Default Value

Not Configured

#### References

1. CCE-17439-1

## 1.2.3.8 Credential User Interface

<a id="rec-1-2-3-8-1"></a>

### 1.2.3.8.1 Configure 'Require trusted path for credential entry.' (Manual)

*PDF pages 427-427*

> **Derived for automation** (not CIS text): Require trusted path for credential entry. =; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\CredUI:EnableSecureCredentialPrompting

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

If you enable this policy setting, users are required to enter Windows credentials on the Secure Desktop by means of the trusted path mechanism. This means that before entering account and password information to authorize an elevation request, a user first need to press CTRL+ALT+DEL.

#### Rationale

Requiring the use of a trusted path helps prevent a Trojan horse or other types of malicious code from stealing the user's Windows credentials.

#### Impact

If you disable or do not configure this policy setting, users can enter Windows credentials within the user's desktop session, potentially allowing malicious code access to the user's Windows credentials.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\CredUI:EnableSecureCredentialPrompting
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Windows Components\Credential User Interface\Require trusted path for credential entry.
```

#### References

1. CCE-17399-7
