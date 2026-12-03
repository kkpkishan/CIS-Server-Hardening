#!/usr/bin/env bash
# Local smoke test of the cis_linux role in systemd containers (Docker).
# Not a replacement for a real VM: kernel modules, GRUB, partitions and
# auditd behave differently in containers. Usage:
#   tests/run-container-test.sh ubuntu2404 [audit|apply] [extra ansible args]
set -euo pipefail
cd "$(dirname "$0")/.."
os=${1:-ubuntu2404}; mode=${2:-audit}; shift $(( $# > 1 ? 2 : $# )) || true
work=${CIS_TEST_DIR:-$(mktemp -d)}
key=$work/id_ed25519
[ -f "$key" ] || ssh-keygen -q -t ed25519 -N '' -f "$key"
img=cis-test-$os
if [ -z "${CIS_TEST_REUSE:-}" ] || ! docker inspect "$img" >/dev/null 2>&1; then
  docker build -q -t "$img" -f tests/docker/Dockerfile.$os tests/docker >/dev/null
  docker rm -f "$img" >/dev/null 2>&1 || true
  docker run -d --name "$img" --privileged --cgroupns=host -v /sys/fs/cgroup:/sys/fs/cgroup:rw \
    --tmpfs /run --tmpfs /run/lock -p 127.0.0.1::22 "$img" >/dev/null
  docker cp "$key.pub" "$img:/home/tester/.ssh/authorized_keys"
  docker exec "$img" sh -c 'chown tester:tester /home/tester/.ssh/authorized_keys && chmod 600 /home/tester/.ssh/authorized_keys'
fi
port=$(docker port "$img" 22/tcp | head -1 | sed 's/.*://')
# containers do not always finish "boot": pam_nologin would refuse non-root logins
sleep 3; docker exec "$img" sh -c 'rm -f /run/nologin /var/run/nologin' || true
for i in $(seq 1 30); do ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -i "$key" -p "$port" tester@127.0.0.1 true 2>/dev/null && break; sleep 1; done
cat > "$work/inv.yml" <<INV
all:
  children:
    linux:
      hosts:
        $img:
          ansible_host: 127.0.0.1
          ansible_port: $port
          ansible_user: tester
          ansible_ssh_private_key_file: $key
          ansible_ssh_common_args: -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null
          cis_platform: onprem
          cis_interactive: false
INV
pb=playbooks/scan.yml; [ "$mode" = apply ] && pb=playbooks/harden.yml
ANSIBLE_CONFIG=ansible.cfg ansible-playbook -i "$work/inv.yml" "$pb" -l "$img" -e cis_report_dir="$work/reports" "$@"
echo "reports: $work/reports"
