# CIS Bottlerocket Benchmark v1.0.0

[Back to index](../README.md)

## 2 Services

Bottlerocket system images are customized for specific combinations of execution platforms and container orchestrator agents. Only services required for normal system operation are included and enabled. The actions in this section of the document provide guidance for secure configuration of these services.

## 2.1 Special Purpose Services

This section describes services that are installed on systems that specifically need to run these services.

## 2.1.1 Time Synchronization

It is recommended that physical systems and virtual guests lacking direct access to the physical host's clock be configured to synchronize their time using a service such as NTP or chrony.

<a id="rec-2-1-1-1"></a>

### 2.1.1.1 Ensure chrony is configured (Automated)

*PDF pages 36-37*

> **Derived for automation** (not CIS text): systemctl is-active: chronyd

#### Profile Applicability

- Level 1 - Server

#### Description

`chrony` is a daemon which implements the Network Time Protocol (NTP). It is designed to synchronize system clocks across a variety of systems and use a source that is highly accurate.

#### Rationale

Proper configuration of `chrony` is vital to ensuring time synchronization is working properly.

#### Audit

Run the following command and verify that time servers are configured:

```
# apiclient get settings.ntp.time-servers
{
  "settings": {
    "ntp": {
      "time-servers": [
        "..."
      ]
    }
  }
}
```

Run the following command and verify that `chrony` is active:

```
# systemctl is-active chronyd
active
```

#### Remediation

Configure additional time servers as needed. The following command would add "2.pool.ntp.org" to the list of time servers.

```
# apiclient apply <<EOF
[settings.ntp]
time-servers = [ "2.pool.ntp.org" ]
EOF
```

If `chrony` is not running, update to a version of the OS with the correct service configuration.

#### References

1. chrony: http://chrony.tuxfamily.org

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.4 Standardize Time Synchronization<br>Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported. |  | ● | ● |
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |
