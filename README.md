# Enterprise Hybrid Automation Suite (Ansible · Python · Bash)

![Ansible](https://img.shields.io/badge/Ansible-Hybrid%20Ops-EE0000?logo=ansible&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-Orchestration-4EAA25?logo=gnubash&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-green)

An enterprise automation toolkit combining **Python preflight & dynamic inventory tools**, **Bash orchestration scripts**, and **Ansible playbooks** for hybrid **Linux, Windows Server, and Network** environments.

## Components

| Path | Language | Purpose |
| :--- | :--- | :--- |
| `tools/preflight_check.py` | Python 3 | Concurrent TCP port reachability (SSH/WinRM/HTTPS) & DNS preflight checker with JSON report and unit tests. |
| `tools/inventory_builder.py` | Python 3 | Converts a sanitized CSV CMDB export into Ansible INI or JSON dynamic inventory (`--list` / `--host`). |
| `scripts/run_playbook.sh` | Bash | Safe wrapper enforcing `--check --diff` dry-run mode, timestamped logs, and exit-code reporting. |
| `scripts/vault_rotate_check.sh` | Bash | Audits repository files to ensure all Ansible Vault secrets are encrypted (`$ANSIBLE_VAULT;`). |
| `playbooks/linux_wireguard_vpn.yml` | Ansible | Automated WireGuard VPN gateway deployment with IP forwarding and UFW rules. |
| `playbooks/windows_baseline.yml` | Ansible | Windows Server baseline (WinRM HTTPS check, Windows Defender, NTP, Wazuh agent readiness). |

## Quick Start

```bash
# Run Python unit tests
python3 -m unittest discover -s tests -v

# Generate Ansible JSON dynamic inventory from sample CMDB CSV
python3 tools/inventory_builder.py --csv inventory/cmdb.example.csv --list

# Run safe dry-run preflight against local mock/inventory
python3 tools/preflight_check.py --csv inventory/cmdb.example.csv --dry-run
```

## License

[MIT](./LICENSE)
