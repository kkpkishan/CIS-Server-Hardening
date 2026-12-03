# Separate partitions (CIS 1.1.2.x)

CIS wants these paths on their own filesystems, with mount options:

| Path | Options | Without a disk |
|---|---|---|
| /tmp | nodev, nosuid, noexec | mounted as **tmpfs** (RAM, `cis_tmp_size`, default 2G) |
| /dev/shm | nodev, nosuid, noexec | always a tmpfs; only the options are set |
| /home | nodev, nosuid | reported (FAIL) until you give a disk |
| /var | nodev, nosuid | reported |
| /var/tmp | nodev, nosuid, noexec | reported |
| /var/log | nodev, nosuid, noexec | reported |
| /var/log/audit | nodev, nosuid, noexec | reported |

The role never shrinks or repartitions the root disk. A missing partition is created **only on a disk you give it**.

## Give a disk

On a cloud server, attach a new volume first:

- AWS: an EBS volume
- Azure: a Managed Disk (never the temporary resource disk `/dev/sdb1` / `/mnt`)
- GCP: a Persistent Disk

You can give one disk per path, or one disk split with LVM for every missing path. Both go in `host_vars/<host>.yml`.

One disk per path:

```yaml
cis_partition_devices:
  /var/log: /dev/disk/by-id/nvme-Amazon_Elastic_Block_Store_vol0123456789abcdef0
  /var/log/audit: /dev/disk/by-id/nvme-Amazon_Elastic_Block_Store_vol0fedcba9876543210
```

One disk split with LVM (sizes are percentages of the disk; change them with `cis_partition_lvm_sizes`):

```yaml
cis_partition_lvm_disk: /dev/nvme1n1
```

Or answer the question during the run:

- `web1:/var/log=/dev/nvme1n1,/home=/dev/nvme2n1`, or
- `web1:lvm=/dev/nvme1n1`.

On AWS Nitro instances use the `/dev/disk/by-id/...` path: `nvme1n1` and `nvme2n1` can swap between boots. On GCP use `/dev/disk/by-id/google-<disk-name>`.

## What the role does with the disk

1. **Checks.** The disk must be a block device, not mounted, and not the root disk. It must have no partitions and no filesystem (`cis_partition_force: true` overrides the last check). It must be big enough for the data (used size × 1.25 + 100 MB).
2. **Formats it.** It creates xfs on the RHEL family and ext4 elsewhere, labelled `cis_<path>`.
3. **Copies the data** with `rsync -aAXH`, keeping owners, ACLs, SELinux labels and hard links.
4. **Switches the path to the new disk.**
   - **/home, /var/tmp, /var/log, /var/log/audit** switch now:
     - the services writing there are stopped (`auditd` for /var/log/audit; `rsyslog` for /var/log, with the journal moved to /run meanwhile)
     - a final copy is made
     - the new filesystem is mounted over the path
     - the services start again
   - **/var** has too many open files to switch live. The copy is staged. The switch needs `cis_reboot: true` in a maintenance window: stop your applications first (or list them in `cis_partition_stop_services`), then the role does a final copy, adds fstab and reboots.
5. **Writes `/etc/fstab`** with the UUID and the CIS options, plus `nofail,x-systemd.device-timeout=30s`. If the disk is ever missing, the server still boots, using the old data on the root disk instead of dropping into emergency mode (which on cloud means no access).

If any step fails before the switch, nothing is switched: the staging mount is removed and the control reports ERROR.

## /tmp as tmpfs

When /tmp is not a separate mount, the role:

1. creates a tmpfs
2. copies the current /tmp into it
3. mounts it over /tmp
4. adds it to fstab

It does this immediately, not "at the next boot": an fstab line alone would be mounted by the first service with `PrivateTmp` that starts after a `daemon-reload`, and that would hide the files in /tmp in the middle of the run.

If a running program has a socket in /tmp, nothing is changed and the control says which program. Use `cis_tmp_mode: skip` to keep /tmp on the root disk.

`noexec` on /tmp breaks installers that run files from /tmp (the AWS CLI v2 installer, some agents). Point them at another `TMPDIR`.

## Free the space of the old data

The old files stay on the root disk, hidden under the new mount point. When you are sure the new disk is good:

```bash
mount --bind / /mnt && du -sh /mnt/var/log && rm -rf /mnt/var/log/* && umount /mnt
```

Replace `/var/log` with the path you moved. Check twice: this deletes the old copy.
