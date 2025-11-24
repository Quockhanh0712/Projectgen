"""
Utility functions for GitHub repository validation and analysis.
"""
import os
from datetime import datetime, timedelta
from collections import defaultdict


def validate_enterprise_criteria(repo):
    """
    Filter repositories based on enterprise criteria.
    
    Args:
        repo: PyGithub Repository object
    
    Returns:
        tuple: (bool, str) - (is_valid, reason)
    """
    try:
        # 1. Check license
        if not repo.license or repo.license.key not in ['mit', 'apache-2.0', 'bsd-3-clause', 'bsd-2-clause', 'isc']:
            return False, "Invalid license"
        
        # 2. Check README existence and length
        try:
            readme = repo.get_readme()
            if len(readme.decoded_content) < 500:
                return False, "README too short"
        except:
            return False, "No README"
        
        # 3. Check for CI/CD config
        has_ci = False
        try:
            contents = repo.get_contents("")
            for item in contents:
                if item.name in ['.github', '.gitlab-ci.yml', 'Jenkinsfile', '.travis.yml', '.circleci']:
                    has_ci = True
                    break
        except:
            pass
        
        if not has_ci:
            return False, "No CI/CD config"
        
        # 4. Check for tests
        has_tests = False
        try:
            contents = repo.get_contents("")
            for item in contents:
                if item.type == "dir" and item.name in ['tests', 'test', '__tests__', 'spec', 'testing']:
                    has_tests = True
                    break
        except:
            pass
        
        if not has_tests:
            return False, "No tests folder"
        
        # 5. Check organization (not personal) - relaxed to allow high-quality personal repos
        # if repo.owner.type != "Organization":
        #     return False, "Personal repo"
        
        # 6. Size constraints (100KB - 10MB)
        if not (100 <= repo.size <= 10000):
            return False, f"Size out of range: {repo.size}KB"
        
        # 7. Activity check (updated in last 2 years)
        if repo.updated_at < datetime.now() - timedelta(days=730):
            return False, "Inactive repo"
        
        # 8. Minimum stars (quality indicator)
        if repo.stargazers_count < 10:
            return False, "Not enough stars"
        
        return True, "Pass"
    
    except Exception as e:
        return False, f"Error: {str(e)}"


def analyze_repo_structure(repo):
    """
    Analyze repository structure: count folders, files, and LOC.
    
    Args:
        repo: PyGithub Repository object
    
    Returns:
        dict: Statistics about the repository structure
    """
    stats = {
        'root_folders': set(),
        'all_folders': set(),
        'source_files': [],
        'total_files': 0,
        'loc': 0
    }
    
    EXCLUDED_EXTS = {'.pyc', '.jpg', '.png', '.gif', '.mp4', '.zip', '.log', 
                     '.pdf', '.exe', '.dll', '.so', '.o', '.a', '.svg', '.ico',
                     '.woff', '.woff2', '.ttf', '.eot'}
    EXCLUDED_FOLDERS = {'node_modules', '__pycache__', 'venv', 'env', '.git', 
                        'build', 'dist', '.next', '.nuxt', 'vendor', 'target',
                        '.gradle', '.idea', '.vscode', 'coverage', '.pytest_cache'}
    
    SOURCE_EXTS = {'.py', '.js', '.ts', '.tsx', '.jsx', '.java', '.cpp', '.c', 
                   '.h', '.hpp', '.go', '.rs', '.rb', '.php', '.cs', '.swift',
                   '.kt', '.scala', '.R', '.m', '.mm'}
    
    def traverse(path="", depth=0):
        # Prevent infinite recursion
        if depth > 5:
            return
        
        try:
            contents = repo.get_contents(path)
            
            for item in contents:
                # Skip excluded folders
                if any(excluded in item.path for excluded in EXCLUDED_FOLDERS):
                    continue
                
                if item.type == "dir":
                    # Count folder depth
                    folder_depth = item.path.count('/')
                    if folder_depth == 0:
                        stats['root_folders'].add(item.name)
                    if folder_depth <= 2:
                        stats['all_folders'].add(item.path)
                    
                    # Recurse
                    traverse(item.path, depth + 1)
                    
                elif item.type == "file":
                    # Skip excluded extensions
                    ext = os.path.splitext(item.name)[1].lower()
                    if ext in EXCLUDED_EXTS:
                        continue
                    
                    stats['total_files'] += 1
                    
                    # Count source files (code files)
                    if ext in SOURCE_EXTS:
                        stats['source_files'].append(item.path)
                        try:
                            # Only count LOC for reasonably sized files
                            if item.size < 500000:  # 500KB limit
                                content = item.decoded_content.decode('utf-8', errors='ignore')
                                stats['loc'] += content.count('\n')
                        except:
                            pass
        
        except Exception as e:
            # Silent fail for large or problematic folders
            pass
    
    traverse()
    
    return {
        'root_folders_count': len(stats['root_folders']),
        'all_folders_count': len(stats['all_folders']),
        'source_files_count': len(stats['source_files']),
        'source_files': stats['source_files'],
        'total_files': stats['total_files'],
        'loc': stats['loc']
    }


def validate_structure(stats):
    """
    Validate repository structure based on criteria:
    - 3-8 root folders
    - 5-15 total folders (depth <= 2)
    - 10-30 source code files
    - 500-10000 lines of code
    
    Args:
        stats: Statistics dict from analyze_repo_structure()
    
    Returns:
        bool: True if structure meets criteria
    """
    return (
        3 <= stats['root_folders_count'] <= 8 and
        5 <= stats['all_folders_count'] <= 15 and
        10 <= stats['source_files_count'] <= 30 and
        500 <= stats['loc'] <= 10000
    )


def get_repo_structure(repo, max_depth=3):
    """
    Extract folder tree structure of repository.
    
    Args:
        repo: PyGithub Repository object
        max_depth: Maximum depth to traverse
    
    Returns:
        str: Tree structure as string
    """
    structure = []
    
    EXCLUDED_FOLDERS = {'node_modules', '__pycache__', 'venv', 'env', '.git', 
                        'build', 'dist', '.next', '.nuxt', 'vendor', 'target'}
    
    def traverse(contents, depth=0, prefix=""):
        if depth > max_depth:
            return
        
        # Filter out excluded folders
        filtered_contents = [c for c in contents if c.name not in EXCLUDED_FOLDERS]
        
        for i, content in enumerate(filtered_contents):
            is_last = i == len(filtered_contents) - 1
            current_prefix = "└── " if is_last else "├── "
            next_prefix = "    " if is_last else "│   "
            
            if content.type == "dir":
                structure.append(f"{prefix}{current_prefix}{content.name}/")
                try:
                    # Recursively get subfolder contents
                    sub_contents = repo.get_contents(content.path)
                    traverse(sub_contents, depth + 1, prefix + next_prefix)
                except Exception:
                    # Folder too large or empty
                    pass
            else:
                # File
                structure.append(f"{prefix}{current_prefix}{content.name}")
    
    try:
        structure.append(f"{repo.name}/")
        root_contents = repo.get_contents("")
        traverse(root_contents)
    except Exception as e:
        print(f"Error getting structure for {repo.full_name}: {e}")
    
    return "\n".join(structure)


def infer_project_type(repo, readme):
    """
    Infer project type based on repository metadata and README.
    
    Args:
        repo: PyGithub Repository object
        readme: README content as string
    
    Returns:
        str: Project type
    """
    keywords = {
        'web_api': ['flask', 'django', 'fastapi', 'express', 'rest', 'api', 'backend'],
        'cli': ['command', 'cli', 'terminal', 'argparse', 'click'],
        'ml_pipeline': ['machine learning', 'pytorch', 'tensorflow', 'sklearn', 'ml', 'deep learning'],
        'data_science': ['pandas', 'numpy', 'jupyter', 'analysis', 'data science', 'visualization'],
        'web_app': ['react', 'vue', 'angular', 'nextjs', 'frontend', 'web app'],
        'microservice': ['microservice', 'docker', 'kubernetes', 'k8s', 'service mesh'],
        'library': ['library', 'package', 'sdk', 'framework'],
        'automation': ['automation', 'script', 'bot', 'workflow']
    }
    
    text = ((repo.description or "") + " " + readme).lower()
    
    # Count matches for each type
    scores = {}
    for ptype, kws in keywords.items():
        scores[ptype] = sum(1 for kw in kws if kw in text)
    
    # Return type with highest score
    if max(scores.values()) > 0:
        return max(scores, key=scores.get)
    
    return 'general'
