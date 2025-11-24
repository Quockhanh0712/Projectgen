"""
Script to analyze a single repository manually.

Usage:
    python analyze_repo.py owner/repo-name
    
Example:
    python analyze_repo.py pallets/flask
"""
import sys
import os
from dotenv import load_dotenv
from github import Github
from utils import (
    validate_enterprise_criteria,
    analyze_repo_structure,
    validate_structure,
    get_repo_structure,
    infer_project_type
)


def analyze_single_repo(repo_name):
    """Analyze a single GitHub repository."""
    # Load token
    load_dotenv()
    token = os.getenv('GITHUB_TOKEN')
    
    if not token:
        print("Error: GITHUB_TOKEN not found in .env file")
        return
    
    # Connect to GitHub
    g = Github(token)
    
    try:
        print(f"\n{'='*80}")
        print(f"Analyzing: {repo_name}")
        print(f"{'='*80}")
        
        # Get repository
        repo = g.get_repo(repo_name)
        
        # Basic info
        print(f"\n📦 Basic Information:")
        print(f"   Name: {repo.full_name}")
        print(f"   Description: {repo.description}")
        print(f"   Language: {repo.language}")
        print(f"   Stars: ⭐ {repo.stargazers_count}")
        print(f"   Forks: 🍴 {repo.forks_count}")
        print(f"   Size: {repo.size} KB")
        print(f"   License: {repo.license.name if repo.license else 'None'}")
        print(f"   Created: {repo.created_at}")
        print(f"   Updated: {repo.updated_at}")
        
        # Enterprise validation
        print(f"\n✅ Enterprise Criteria:")
        valid, reason = validate_enterprise_criteria(repo)
        if valid:
            print(f"   ✅ PASS - {reason}")
        else:
            print(f"   ❌ FAIL - {reason}")
        
        # Structure analysis
        print(f"\n📊 Structure Analysis:")
        stats = analyze_repo_structure(repo)
        print(f"   Root folders: {stats['root_folders_count']}")
        print(f"   Total folders: {stats['all_folders_count']}")
        print(f"   Source files: {stats['source_files_count']}")
        print(f"   Total files: {stats['total_files']}")
        print(f"   Lines of code: {stats['loc']}")
        
        structure_valid = validate_structure(stats)
        if structure_valid:
            print(f"   ✅ Structure VALID")
        else:
            print(f"   ❌ Structure INVALID")
            print(f"      Required: 3-8 root folders, 5-15 total folders,")
            print(f"                10-30 source files, 500-10000 LOC")
        
        # Project type
        print(f"\n🏷️  Project Type:")
        try:
            readme = repo.get_readme().decoded_content.decode('utf-8', errors='ignore')
            project_type = infer_project_type(repo, readme)
            print(f"   {project_type}")
        except:
            print(f"   Unknown (no README)")
        
        # Tree structure
        print(f"\n🌲 Directory Tree:")
        tree = get_repo_structure(repo, max_depth=2)
        print(tree)
        
        # Final verdict
        print(f"\n{'='*80}")
        if valid and structure_valid:
            print(f"✅ ACCEPTED - Repository meets all criteria")
        else:
            print(f"❌ REJECTED - Repository does not meet criteria")
        print(f"{'='*80}\n")
        
    except Exception as e:
        print(f"\n❌ Error analyzing repository: {e}")
        print(f"Make sure the repository exists and is public.\n")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python analyze_repo.py owner/repo-name")
        print("Example: python analyze_repo.py pallets/flask")
        sys.exit(1)
    
    repo_name = sys.argv[1]
    analyze_single_repo(repo_name)
