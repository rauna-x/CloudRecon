# CloudRecon - Automated Infrastructure Scanner

A lightweight, high-performance Python automation script designed for network reconnaissance and asset auditing. This tool checks for exposed network ports on a given target domain or IP and generates structured JSON audit logs.

## Technical Architecture

This tool operates at the Transport Layer of the OSI Model, leveraging OS kernel-level network sockets to establish connection handshakes.

1. **Socket Initialization:** Uses `socket.AF_INET` for IPv4 routing and `socket.SOCK_STREAM` to enforce connection-oriented TCP integrity.
2. **TCP 3-Way Handshake:** Utilizing `s.connect_ex()`, the script attempts a standard connection sequence (`SYN` execution). A return code of `0` indicates a successful handshake (Port is **OPEN**), while any non-zero code indicates a closed or filtered port.
3. **Automated Logging:** The script compiles the real-time runtime results into a key-value dictionary and exports them dynamically as a structured JSON report.

## Project Structure

```text
CloudRecon/
├── scanner.py          # Core network mapping automation script
├── README.md           # Documentation and technical workflow
├── requirements.txt    # Standard library declaration notes
└── .gitignore          # File tracking exclusion rules