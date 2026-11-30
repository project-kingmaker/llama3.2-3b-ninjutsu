#!/usr/bin/env python3
"""
migrate_flux2_repos.py

Renames the 4 comic illustration repositories on Hugging Face Hub
and uploads updated model cards (README.md) with enhanced metadata.
"""

import argparse
import sys
import os
from pathlib import Path
from huggingface_hub import HfApi
from huggingface_hub.errors import RepositoryNotFoundError

REPO_MAPPINGS = [
    {
        "old_id": "itslenoid/comic-illustration-lora",
        "new_id": "itslenoid/flux2-klein-4b-comic-lora",
        "readme": "readmes/flux2_comic/README_lora.md",
        "role": "Dynamic LoRA Adapter"
    },
    {
        "old_id": "itslenoid/comic-illustration-lora-1x",
        "new_id": "itslenoid/flux2-klein-4b-comic-fused-1x",
        "readme": "readmes/flux2_comic/README_fused_1x.md",
        "role": "Fused Model 1.0x (Baseline)"
    },
    {
        "old_id": "itslenoid/comic-illustration-lora-1.5x",
        "new_id": "itslenoid/flux2-klein-4b-comic-fused-1.5x",
        "readme": "readmes/flux2_comic/README_fused_1.5x.md",
        "role": "Fused Model 1.5x (Amplified)"
    },
    {
        "old_id": "itslenoid/comic-illustration-lora-2x",
        "new_id": "itslenoid/flux2-klein-4b-comic-fused-2x",
        "readme": "readmes/flux2_comic/README_fused_2x.md",
        "role": "Fused Model 2.0x (Maximum)"
    },
]

def main():
    parser = argparse.ArgumentParser(description="Rename HF repos and upload model cards.")
    parser.add_argument("--dry-run", action="store_true", help="Check repos and staged files without making changes.")
    parser.add_argument("--skip-rename", action="store_true", help="Skip move_repo and only upload model cards.")
    parser.add_argument("--verify", action="store_true", help="Verify that the new repos exist and are healthy.")
    args = parser.parse_args()

    api = HfApi()
    whoami = api.whoami()
    username = whoami.get("name")
    print(f"[*] Authenticated as HF user: {username}")

    base_dir = Path(__file__).resolve().parent.parent

    # Check local READMEs
    for item in REPO_MAPPINGS:
        readme_path = base_dir / item["readme"]
        if not readme_path.exists():
            print(f"[!] Error: Staged README not found: {readme_path}", file=sys.stderr)
            sys.exit(1)
        print(f"[+] Found staged model card for {item['role']}: {readme_path.name}")

    if args.dry_run:
        print("\n--- Dry Run Status ---")
        for item in REPO_MAPPINGS:
            old_exists = False
            new_exists = False
            try:
                api.model_info(item["old_id"])
                old_exists = True
            except RepositoryNotFoundError:
                pass

            try:
                api.model_info(item["new_id"])
                new_exists = True
            except RepositoryNotFoundError:
                pass

            print(f"Model: {item['role']}")
            print(f"  Old ID ({item['old_id']}): {'EXISTS' if old_exists else 'NOT FOUND'}")
            print(f"  New ID ({item['new_id']}): {'EXISTS' if new_exists else 'NOT CREATED'}")
        print("\nDry run completed successfully.")
        return

    if args.verify:
        print("\n--- Verification ---")
        all_ok = True
        for item in REPO_MAPPINGS:
            try:
                info = api.model_info(item["new_id"])
                print(f"[✓] {item['new_id']}: OK (sha: {info.sha[:7]}, tags: {len(info.tags)})")
            except Exception as e:
                print(f"[✗] {item['new_id']}: FAILED ({e})")
                all_ok = False
        if all_ok:
            print("\nAll target repositories are active and verified!")
        else:
            sys.exit(1)
        return

    # Phase 1: Rename Repos
    if not args.skip_rename:
        print("\n=== Phase 1: Moving Repositories ===")
        for item in REPO_MAPPINGS:
            old_id = item["old_id"]
            new_id = item["new_id"]
            print(f"[*] Renaming {old_id} -> {new_id}...")
            try:
                api.move_repo(from_id=old_id, to_id=new_id, repo_type="model")
                print(f"    [+] Successfully renamed to {new_id}")
            except Exception as e:
                # If already moved, check if new_id exists
                try:
                    api.model_info(new_id)
                    print(f"    [i] Target repo {new_id} already exists. Continuing.")
                except Exception:
                    print(f"    [!] Error moving repo {old_id}: {e}", file=sys.stderr)
                    sys.exit(1)

    # Phase 2: Upload READMEs
    print("\n=== Phase 2: Uploading Model Cards ===")
    for item in REPO_MAPPINGS:
        new_id = item["new_id"]
        readme_path = base_dir / item["readme"]
        print(f"[*] Uploading updated README to {new_id}...")
        commit = api.upload_file(
            path_or_fileobj=str(readme_path),
            path_in_repo="README.md",
            repo_id=new_id,
            repo_type="model",
            commit_message="docs: update model card with FLUX.2 Klein marketing, benchmarks, and quickstart"
        )
        commit_id = getattr(commit, "oid", getattr(commit, "commit_url", "OK"))
        print(f"    [+] Uploaded commit: {str(commit_id)[:7]}")

    print("\n=== Migration Completed Successfully ===")

if __name__ == "__main__":
    main()
