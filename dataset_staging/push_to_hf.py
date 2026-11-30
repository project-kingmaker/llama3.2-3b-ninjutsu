#!/usr/bin/env python3
"""
Upload the curated files (README.md, metadata.jsonl, cleaned captions)
to Hugging Face Hub: itslenoid/comic-illustration-dataset.
Supports either huggingface_hub Python library or git workflow.
"""

import os
import sys
import argparse

REPO_ID = "itslenoid/comic-illustration-dataset"

def upload_via_hf_hub(repo_id: str, staging_dir: str):
    try:
        from huggingface_hub import HfApi
    except ImportError:
        print("[!] huggingface_hub is not installed in the current Python environment.")
        print("    Install it via: pip install huggingface_hub")
        return False
        
    api = HfApi()
    
    print(f"[*] Uploading curated artifacts from {staging_dir} to {repo_id}...")
    
    # 1. Upload README.md
    readme_path = os.path.join(staging_dir, "README.md")
    if os.path.exists(readme_path):
        print(" -> Uploading README.md (Dataset Card)...")
        api.upload_file(
            path_or_fileobj=readme_path,
            path_in_repo="README.md",
            repo_id=repo_id,
            repo_type="dataset",
            commit_message="docs: add comprehensive Hugging Face Dataset Card"
        )
        
    # 2. Upload metadata.jsonl
    metadata_path = os.path.join(staging_dir, "metadata.jsonl")
    if os.path.exists(metadata_path):
        print(" -> Uploading metadata.jsonl (ImageFolder manifest)...")
        api.upload_file(
            path_or_fileobj=metadata_path,
            path_in_repo="metadata.jsonl",
            repo_id=repo_id,
            repo_type="dataset",
            commit_message="feat: add metadata.jsonl for HF Dataset Viewer & loaders"
        )
        
    # 3. Upload sanitized captions folder
    captions_dir = os.path.join(staging_dir, "captions")
    if os.path.exists(captions_dir):
        print(" -> Uploading sanitized captions/ folder...")
        api.upload_folder(
            folder_path=captions_dir,
            path_in_repo="captions",
            repo_id=repo_id,
            repo_type="dataset",
            commit_message="refactor: sanitize captions, strip boilerplate, repair truncations"
        )
        
    print("[✓] Successfully synced curated dataset to Hugging Face Hub!")
    print(f"    View online at: https://huggingface.co/datasets/{repo_id}")
    return True

def print_git_instructions(repo_id: str, staging_dir: str):
    print("\n" + "=" * 65)
    print("Alternative Git Synchronization Workflow:")
    print("=" * 65)
    print(f"""
# 1. Clone your Hugging Face dataset repository
git clone https://huggingface.co/datasets/{repo_id} hf_dataset_repo
cd hf_dataset_repo

# 2. Copy the newly generated staging files
cp {os.path.join(staging_dir, 'README.md')} ./README.md
cp {os.path.join(staging_dir, 'metadata.jsonl')} ./metadata.jsonl
cp -r {os.path.join(staging_dir, 'captions')}/* ./captions/

# 3. Commit and push to Hugging Face
git add README.md metadata.jsonl captions/
git commit -m "docs & data: add dataset card, metadata.jsonl, and sanitized LoRA prompts"
git push
""")

def main():
    parser = argparse.ArgumentParser(description="Push curated comic illustration dataset to Hugging Face")
    parser.add_argument("--repo-id", default=REPO_ID, help="Target Hugging Face Dataset repository ID")
    parser.add_argument("--git", action="store_true", help="Print Git instructions instead of using huggingface_hub")
    args = parser.parse_args()
    
    staging_dir = os.path.dirname(os.path.abspath(__file__))
    
    if args.git:
        print_git_instructions(args.repo_id, staging_dir)
        return
        
    success = upload_via_hf_hub(args.repo_id, staging_dir)
    if not success:
        print_git_instructions(args.repo_id, staging_dir)

if __name__ == '__main__':
    main()
