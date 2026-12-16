# Subdomain & Live Host Enumerator

A lightweight Python reconnaissance script for bug bounty hunting and web penetration testing to resolve common subdomains and check basic HTTP/HTTPS reachability.

## Features
- Resolves common subdomain prefixes against a target domain using DNS lookups (`socket`)
- Checks HTTP/HTTPS reachability and status codes for resolved hosts
- Uses Python standard library modules only (`socket`, `urllib`, `ssl`)
- Clear console output for quick attack surface triage

## Requirements
- Python 3.x

## Usage
1. Clone the repository:
   ```bash
   git clone [https://github.com/refat-sec/subdomain-enum.git](https://github.com/refat-sec/subdomain-enum.git)
   cd subdomain-enum

1. Run the script:
   python3 sub_enum.py

2. Enter a target domain when prompted:
   Enter target domain (e.g., example.com): example.com

## Disclaimer
Use this tool strictly for authorized security testing, bug bounty programs within scope, and educational practice.
