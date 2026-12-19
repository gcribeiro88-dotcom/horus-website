#!/usr/bin/env python3
"""
Horus Project Synchronizer
Automatically fetches and reads the entire horus-website repo from GitHub
and keeps the Hermes context updated.
"""

import os
import sys
import json
import urllib.request

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
REPO_OWNER = "gcribeiro88-dotcom"
REPO_NAME = "horus-website"
BASE_URL = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}"

def fetch(url):
    headers = {
        "Accept": "application/vnd.github.v3+json",
        "Authorization": f"token {GITHUB_TOKEN}"
    }
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read().decode("utf-8"))
    except Exception as e:
        print(f"[API] {url} -> {e}", file=sys.stderr)
        return None

def print_status(msg):
    print(f"[{msg}]")

def sync_tree():
    """Fetch entire tree and update local cache."""
    print_status("Fetching tree...")
    tree = fetch(f"{BASE_URL}/git/trees/main?recursive=1")
    if not tree or "tree" not in tree:
        print_status("Tree fetch failed.")
        return False
    
    items = tree["tree"]
    print_status(f"Found {len(items)} items.")
    return items

def read_file(path):
    """Read a file from Hermes' scratch/cache."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        print(f"[!] Read error {path}: {e}", file=sys.stderr)
        return None

def main():
    if not GITHUB_TOKEN:
        print("[!] GITHUB_TOKEN not set. Use: export GITHUB_TOKEN=...", file=sys.stderr)
        sys.exit(1)

    # Paths
    scratch = os.getenv("TMPDIR", "/tmp")
    cache_dir = os.path.join(scratch, "hermes-horus-cache")
    os.makedirs(cache_dir, exist_ok=True)

    # 1. Fetch tree
    items = sync_tree()
    if not items:
        sys.exit(1)

    # 2. Save all files locally in cache
    print_status("Caching files...")
    for item in items:
        path = item["path"]
        sha = item["sha"]
        typ = "dir" if item["mode"] == "040000" else "file"
        
        if typ == "file":
            blob_url = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/git/blobs/{sha}"
            data = fetch(blob_url)
            if data and "content" in data:
                content = data["content"]
                if isinstance(content, bytes):
                    content = content.decode("utf-8")
                
                # Write to cache
                file_path = os.path.join(cache_dir, path)
                os.makedirs(os.path.dirname(file_path), exist_ok=True)
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(content)

    # 3. Print summary for Hermes context
    print("\n=== HORUS PROJECT CONTEXT SUMMARY ===")
    print(f"Repo: {REPO_OWNER}/{REPO_NAME}")
    print(f"Cache dir: {cache_dir}")
    print(f"Files cached: {sum(1 for i in items if i['mode'] != '040000')}")
    
    # 4. Ready for Hermes to read
    print("\n[+] Hermes can now read all files from:")
    print(f"    {cache_dir}")
    print("    Use: find /tmp/hermes-horus-cache -type f | xargs read_file")

if __name__ == "__main__":
    main()
