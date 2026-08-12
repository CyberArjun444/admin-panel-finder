import requests
import sys
from urllib.parse import urljoin

# === CONFIGURATION ===
TIMEOUT = 5  # seconds

# Common admin panel paths (this is a small sample)
ADMIN_PATHS = [
    "admin",
    "administrator",
    "login",
    "wp-admin",
    "admin/login",
    "admin.php",
    "dashboard",
    "cpanel",
    "adminarea",
    "admincp",
    "adminpanel",
    "siteadmin",
    "administrator/login",
    "manage",
    "backend",
    "controlpanel",
    "sysadmin",
    "staff",
    "root",
    "webadmin",
    "secure",
    "panel",
    "auth",
    "signin",
    "logon"
]

def check_admin_path(url, path):
    """Check if a path exists and returns a status code."""
    full_url = urljoin(url, path)
    try:
        response = requests.get(full_url, timeout=TIMEOUT)
        # Consider 200 OK, 403 Forbidden, 401 Unauthorized as "found"
        if response.status_code in [200, 403, 401, 302, 301]:
            return True, response.status_code, full_url
        return False, response.status_code, full_url
    except requests.exceptions.RequestException:
        return False, None, full_url

def get_target_url():
    """Get target URL from command line or user input."""
    # Check if URL provided as command line argument
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        # Interactive input
        url = input("Enter the target URL (e.g., http://example.com): ").strip()
        if not url:
            print("❌ No URL provided. Exiting.")
            sys.exit(1)
    
    # Add http:// if no protocol specified
    if not url.startswith(('http://', 'https://')):
        url = 'http://' + url
    
    return url

def main():
    # Get URL from user or command line
    target_url = get_target_url()
    
    print("=" * 60)
    print("🔍 ADMIN PANEL FINDER - EDUCATIONAL PURPOSES ONLY")
    print("=" * 60)
    print(f"Target: {target_url}")
    print(f"Scanning {len(ADMIN_PATHS)} common paths...\n")
    
    found = []
    
    for path in ADMIN_PATHS:
        success, status, full_url = check_admin_path(target_url, path)
        if success:
            print(f"✅ FOUND: {full_url} (Status: {status})")
            found.append(full_url)
        else:
            if status:
                print(f"❌ Not found: {full_url} (Status: {status})")
            else:
                print(f"❌ Error: {full_url} (Connection failed)")
    
    print("\n" + "=" * 60)
    if found:
        print(f"✅ Found {len(found)} potential admin panels:")
        for url in found:
            print(f"   - {url}")
    else:
        print("❌ No common admin panels found.")
    print("=" * 60)
    print("\n⚠️  REMINDER: Only use this on YOUR OWN sites.")
    print("   Unauthorized scanning is ILLEGAL.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Scan interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
