# Bottlerocket

Bottlerocket has no shell, no package manager and a read-only root, so the Ansible roles do not run on it. Its CIS benchmark (28 recommendations) is met through settings plus the built-in report:

- Most Level 1 items are already the Bottlerocket default (SELinux enforcing, dm-verity root, no SSH server in the host OS).
- Level 2 sysctls and the kernel lockdown are set in user data (TOML), e.g.:

```toml
[settings.kernel]
lockdown = "integrity"

[settings.kernel.sysctl]
"net.ipv4.conf.all.send_redirects" = "0"
"net.ipv4.conf.default.send_redirects" = "0"
"net.ipv4.conf.all.accept_redirects" = "0"
"net.ipv4.conf.default.accept_redirects" = "0"
"net.ipv4.conf.all.secure_redirects" = "0"
"net.ipv4.conf.default.secure_redirects" = "0"
"net.ipv4.conf.all.log_martians" = "1"
"net.ipv4.conf.default.log_martians" = "1"
"net.ipv4.tcp_syncookies" = "1"
```

- Check compliance from the admin container (or SSM):

```bash
apiclient report cis -l 2
```

The full list of the 28 recommendations is in `extracted/Bottlerocket/` and `docs/coverage/bottlerocket_v1.0.0_pdf.md`.
