# Shaastra CTF Toolkit

Reusable notes and starter scripts for the Shaastra CTF exercises discussed on 18 December 2026.

## Contents
- `scripts/tcp_probe.py`: TCP banner/connectivity probe.
- `scripts/buffer_payload.py`: generates the locally observed 76-byte padding + little-endian 32-bit value payload for the supplied local challenge binary.
- `scripts/http_inspect.py`: inspect HTTP status, headers and a short page preview.
- `scripts/sqli_lab.py`: generic candidate SQL injection test strings for an intentionally vulnerable local/authorized CTF form; not claimed to work against the Shaastra service.
- `scripts/maze_dfs_template.py`: protocol-independent DFS core requiring a challenge-specific adapter.
- `scripts/git_triage.sh`: inspect branches, commits, deleted paths and historical versions.
- `scripts/forensics_triage.sh`: common disk-image triage commands.
- `scripts/elf_triage.sh`: inspect ELF binaries using standard Linux utilities.
- `notes/cryptography.md`: GF(2), modified AES and Shamir Secret Sharing notes.
- `notes/challenge-status.md`: observed findings and limitations.

## Requirements
Python 3.10+ is recommended. Most Python scripts use only the standard library. Shell scripts expect common Linux utilities.

## Examples
```bash
python scripts/tcp_probe.py 34.100.195.217 8084
python scripts/http_inspect.py http://34.100.195.217:8084
python scripts/buffer_payload.py --offset 76 --value 1337 --output payload.bin
bash scripts/git_triage.sh /path/to/repository
bash scripts/forensics_triage.sh /path/to/disk.img
bash scripts/elf_triage.sh /path/to/err
```

## Safety and accuracy
Use these scripts only against CTF challenge infrastructure or systems for which you have explicit authorization. SQL injection strings are generic candidate probes for a deliberately vulnerable lab; no payload is represented as having succeeded against the live service. The buffer payload is specific to the supplied local challenge binary.

The DFS file contains traversal logic only. A real maze service needs an adapter that parses the server's exact responses and distinguishes successful, blocked, fatal and goal states. The session did not establish a verified end-to-end live solver, so this repository does not pretend otherwise.

Do not publish challenge flags, credentials, private keys or recovered personal data.
