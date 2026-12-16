import socket
import urllib.request
import urllib.error
import ssl

COMMON_SUBDOMAINS = [
    "www", "mail", "ftp", "admin", "api", "dev", "staging",
    "test", "portal", "vpn", "blog", "shop", "cpanel", "webmail"
]

def check_live_http(subdomain):
    ctx = ssl.create_default_context()
    for scheme in ("https://", "http://"):
        url = scheme + subdomain
        req = urllib.request.Request(url, headers={"User-Agent": "SubEnum/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=4, context=ctx) as resp:
                return f"{scheme.rstrip('://').upper()} {resp.status}"
        except urllib.error.HTTPError as e:
            return f"{scheme.rstrip('://').upper()} {e.code}"
        except Exception:
            continue
    return None

def enumerate_subdomains(domain, wordlist):
    domain = domain.strip().lower()
    print(f"\n[*] Enumerating subdomains for: {domain}\n" + "=" * 52)
    found = 0

    for sub in wordlist:
        target = f"{sub}.{domain}"
        try:
            ip = socket.gethostbyname(target)
            status = check_live_http(target)
            info = f" | {status}" if status else " | DNS only (no HTTP response)"
            print(f"[+] FOUND: {target} -> {ip}{info}")
            found += 1
        except socket.gaierror:
            pass

    print(f"\n[*] Scan complete. Total resolved subdomains: {found}")

if __name__ == "__main__":
    target_domain = input("Enter target domain (e.g., example.com): ").strip()
    if target_domain:
        enumerate_subdomains(target_domain, COMMON_SUBDOMAINS)
