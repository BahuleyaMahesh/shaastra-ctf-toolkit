# Challenge Status and Evidence Notes

This file separates observed work from assumptions.

| Challenge | Established in the session | Limitation |
|---|---|---|
| Live TCP service | Python socket connection approach | Some service connections were refused |
| Partial retail receipt | Retail slogan clue identified | Exact mall location not verified |
| `err` binary | Local input layout discussed: 76-byte offset and little-endian integer value | Remote service refused the connection |
| Maze | DFS exploration; session recorded 14 visited cells, 13 connections and 9 walls | Session terminated on a dangerous route; no complete route verified |
| Legacy Vault | MD5 and SQL injection identified as investigation areas | No successful bypass established in the recorded session |
| Disk image | EXT4, image metadata and Base64 recovery workflow discussed | Preserve original evidence and case notes |
| Git history | All-branch history and historical file inspection approach | Verify repository state before claiming a recovery |
| License validation | Adjacent-character modular relation and XOR validation discussed | Preserve original binary and reproducible test |
| Modified AES | GF(2) linear-system approach discussed | Include solver and independent validation for reproducibility |
| Shamir vault | Threshold reconstruction and coefficient/randomness analysis discussed | Include field parameters and test data for a full reproduction |

## SQL injection note
The recorded session established that the web page advertised MD5 and presented an administrator password form. It did not establish a working SQL injection payload or successful authentication bypass. `scripts/sqli_lab.py` therefore contains generic candidate probes for an authorized lab, not payloads proven against the Shaastra endpoint.
