# Windows Server

## Connection (WinRM over HTTPS)

On the server, as Administrator, enable WinRM over HTTPS. The ansible.windows collection documents a setup script. In short:

```powershell
winrm quickconfig -transport:https
New-NetFirewallRule -DisplayName "WinRM HTTPS" -Direction Inbound -Protocol TCP -LocalPort 5986 -Action Allow
```

Then, in the inventory:

```yaml
ansible_connection: winrm
ansible_winrm_transport: ntlm        # kerberos for domain accounts
ansible_winrm_scheme: https
ansible_port: 5986
ansible_user: Administrator
ansible_password: "{{ vault_windows_admin_password }}"
```

On AWS, get the initial Administrator password with the key pair:

```bash
aws ec2 get-password-data --instance-id i-... --priv-launch-key key.pem
```

Store it in the vault. Allow TCP 5986 in the security group, the NSG or the VPC firewall, only from your Ansible host.

## Which benchmark is used

| Server | Benchmark |
|---|---|
| Workgroup (stand-alone: most cloud VMs) | the **Stand-alone** benchmark of that Windows version (2019, 2022, 2025); otherwise the Member Server profile of the main benchmark |
| Domain member | main benchmark, Member Server (MS) profile |
| Domain controller | main benchmark, Domain Controller (DC) profile |
| `cis_use_stig_benchmark: true` | the CIS STIG benchmark of that version |

The version comes from the OS build number, so the server's display name doesn't matter. Override with `cis_benchmark=<slug>`.

## How settings are applied

| Kind | Tool | Notes |
|---|---|---|
| registry | `cis_win_registry` (role module) | one call for all values; existing stricter values kept ("15 or more" etc.) |
| secpol | `cis_win_secpol` (secedit) | password/lockout policy, guest/admin status; one export and one import |
| user_right | `ansible.windows.win_user_right` | well-known SIDs, so it works on any language |
| auditpol | `cis_win_auditpol` | by subcategory GUID; language independent |
| banner | registry `LegalNoticeCaption/Text` | `cis_banner_title`, `cis_banner_text` |
| audit_only | registry read | current value shown next to the CIS text |

Local policy set this way is overridden by domain Group Policy on domain members. For domain servers apply the CIS settings with a GPO, and use `scan.yml` to verify.

Changes to user rights, UAC and some security options take effect at the next logon or reboot. Reboot after the first hardening run.

## Access guards

See [SAFETY.md](SAFETY.md#windows). Controls that would cut WinRM or RDP are reported as ADJUSTED with the reason.
