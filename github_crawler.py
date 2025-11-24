"""
GitHub Dataset Crawler for Project Structure Generation.

This crawler implements a complete pipeline to:
1. Search GitHub repositories
2. Filter based on enterprise criteria
3. Analyze repository structure
4. Deduplicate using MinHash
5. Generate JSONL dataset
"""
import json
import os
import time
from datetime import datetime
from github import Github, GithubException
from tqdm import tqdm
from datasketch import MinHash, MinHashLSH

from utils import (
    validate_enterprise_criteria,
    analyze_repo_structure,
    validate_structure,
    get_repo_structure,
    infer_project_type
)


class GitHubDatasetCrawler:
    """Main crawler class for building GitHub dataset."""
    
    def __init__(self, token, output_dir="dataset"):
        """
        Initialize the crawler.
        
        Args:
            token: GitHub personal access token
            output_dir: Directory to save output files
        """
        self.g = Github(token, per_page=100)
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        
        # Create logs directory
        self.logs_dir = "logs"
        os.makedirs(self.logs_dir, exist_ok=True)
        
        # Track API usage
        self.api_calls = 0
        self.start_time = time.time()
        
        # Track filtering stats
        self.stats = {
            'total_searched': 0,
            'filtered_out': {},
            'duplicates_removed': 0,
            'final_count': 0
        }
    
    def check_rate_limit(self):
        """Monitor rate limit and sleep if necessary."""
        try:
            rate_limit = self.g.get_rate_limit()
            remaining = rate_limit.core.remaining
            reset_time = rate_limit.core.reset
            
            print(f"  API Calls: {self.api_calls} | Remaining: {remaining}/{rate_limit.core.limit}")
            
            if remaining < 100:
                sleep_time = (reset_time - datetime.now()).total_seconds() + 10
                print(f"  ⚠️  Rate limit low. Sleeping for {sleep_time/60:.1f} minutes...")
                time.sleep(sleep_time)
        except Exception as e:
            print(f"  Warning: Could not check rate limit: {e}")
    
    def api_call_with_retry(self, func, max_retries=3):
        """
        Execute API call with exponential backoff retry.
        
        Args:
            func: Function to execute
            max_retries: Maximum number of retries
        
        Returns:
            Result of func() if successful
        """
        for i in range(max_retries):
            try:
                result = func()
                self.api_calls += 1
                return result
            except GithubException as e:
                if e.status == 403:  # Rate limit
                    wait_time = (2 ** i) * 60  # 1min, 2min, 4min
                    print(f"  ⚠️  Rate limited. Waiting {wait_time/60:.1f} minutes...")
                    time.sleep(wait_time)
                    self.check_rate_limit()
                elif e.status == 404:
                    return None
                else:
                    print(f"  Error: {e}")
                    return None
            except Exception as e:
                print(f"  Unexpected error: {e}")
                return None
        
        print(f"  Max retries exceeded")
        return None
    
    def search_repositories(self, queries, max_per_query=500):
        """
        Search GitHub repositories based on queries.
        
        Args:
            queries: List of search query strings
            max_per_query: Maximum repositories per query
        
        Returns:
            List of Repository objects
        """
        all_repos = []
        seen_repos = set()
        
        for query in queries:
            print(f"\n  Searching: {query}")
            
            try:
                repos = self.g.search_repositories(query=query, sort='updated', order='desc')
                self.api_calls += 1
                
                count = 0
                for repo in repos:
                    if count >= max_per_query:
                        break
                    
                    # Avoid duplicates
                    if repo.full_name in seen_repos:
                        continue
                    
                    seen_repos.add(repo.full_name)
                    all_repos.append(repo)
                    count += 1
                    
                    if self.api_calls % 100 == 0:
                        self.check_rate_limit()
                
                print(f"    Found: {count} repos")
                self.stats['total_searched'] += count
                
            except GithubException as e:
                print(f"    Error searching: {e}")
                continue
        
        print(f"\n  Total unique repos found: {len(all_repos)}")
        return all_repos
    
    def filter_repos(self, repos):
        """
        Filter repositories based on enterprise criteria and structure.
        
        Args:
            repos: List of Repository objects
        
        Returns:
            List of dicts with 'repo' and 'stats' keys
        """
        valid_repos = []
        
        print(f"\n  Filtering {len(repos)} repositories...")
        
        for repo in tqdm(repos, desc="  Filtering"):
            # Enterprise criteria
            valid, reason = validate_enterprise_criteria(repo)
            if not valid:
                self.stats['filtered_out'][reason] = self.stats['filtered_out'].get(reason, 0) + 1
                continue
            
            # Structure analysis
            stats = analyze_repo_structure(repo)
            
            if not validate_structure(stats):
                reason = f"Structure invalid (folders: {stats['root_folders_count']}, files: {stats['source_files_count']}, loc: {stats['loc']})"
                self.stats['filtered_out'][reason] = self.stats['filtered_out'].get(reason, 0) + 1
                continue
            
            valid_repos.append({
                'repo': repo,
                'stats': stats
            })
            
            self.api_calls += 1
            if self.api_calls % 50 == 0:
                self.check_rate_limit()
        
        print(f"\n  ✓ Filtered: {len(valid_repos)}/{len(repos)} repos passed")
        return valid_repos
    
    def deduplicate(self, repo_data_list):
        """
        Remove duplicate repositories using MinHash LSH.
        
        Args:
            repo_data_list: List of dicts with 'repo' and 'stats'
        
        Returns:
            List of unique repository data
        """
        print(f"\n  Deduplicating {len(repo_data_list)} repositories...")
        
        lsh = MinHashLSH(threshold=0.8, num_perm=128)
        unique_repos = []
        
        for item in tqdm(repo_data_list, desc="  Deduplicating"):
            repo = item['repo']
            
            # Get sample source code
            all_code = []
            try:
                source_files = item['stats'].get('source_files', [])[:20]  # Limit to first 20 files
                
                for file_path in source_files:
                    try:
                        content_obj = repo.get_contents(file_path)
                        content = content_obj.decoded_content.decode('utf-8', errors='ignore')
                        all_code.append(content)
                        self.api_calls += 1
                    except:
                        pass
                    
                    if self.api_calls % 50 == 0:
                        self.check_rate_limit()
            except:
                continue
            
            if not all_code:
                continue
            
            full_text = "\n".join(all_code)
            
            # Compute MinHash
            minhash = MinHash(num_perm=128)
            # Use 5-grams for shingling
            for i in range(len(full_text) - 4):
                minhash.update(full_text[i:i+5].encode('utf8', errors='ignore'))
            
            # Check if duplicate
            result = lsh.query(minhash)
            if not result:
                lsh.insert(repo.full_name, minhash)
                unique_repos.append(item)
            else:
                self.stats['duplicates_removed'] += 1
        
        print(f"\n  ✓ Unique: {len(unique_repos)}/{len(repo_data_list)} repos (removed {self.stats['duplicates_removed']} duplicates)")
        return unique_repos
    
    def generate_dataset(self, repo_data_list):
        """
        Generate final dataset in JSONL format.
        
        Args:
            repo_data_list: List of dicts with 'repo' and 'stats'
        
        Returns:
            List of dataset entries
        """
        print(f"\n  Generating dataset for {len(repo_data_list)} repositories...")
        
        dataset = []
        
        for item in tqdm(repo_data_list, desc="  Generating"):
            repo = item['repo']
            stats = item['stats']
            
            try:
                # Get README
                readme = ""
                try:
                    readme_obj = repo.get_readme()
                    readme = readme_obj.decoded_content.decode('utf-8', errors='ignore')
                    self.api_calls += 1
                except:
                    pass
                
                # Get tree structure
                tree = get_repo_structure(repo, max_depth=3)
                self.api_calls += 1
                
                # Get topics
                topics = list(repo.get_topics()) if hasattr(repo, 'get_topics') else []
                
                # Generate dataset entry
                entry = {
                    'id': repo.full_name.replace('/', '_'),
                    'source': 'github_crawl',
                    'split': 'train',
                    'language': repo.language,
                    'project_type': infer_project_type(repo, readme),
                    'metadata': {
                        'repo_url': repo.html_url,
                        'repo_name': repo.full_name,
                        'stars': repo.stargazers_count,
                        'forks': repo.forks_count,
                        'watchers': repo.watchers_count,
                        'open_issues': repo.open_issues_count,
                        'loc': stats['loc'],
                        'num_files': stats['source_files_count'],
                        'num_folders': stats['root_folders_count'],
                        'total_files': stats['total_files'],
                        'license': repo.license.name if repo.license else None,
                        'topics': topics,
                        'created_at': repo.created_at.isoformat(),
                        'updated_at': repo.updated_at.isoformat(),
                        'default_branch': repo.default_branch
                    },
                    'readme': readme,
                    'tree_structure': tree,
                    # These will be generated by LLM later
                    'proposal': None,
                    'user_prompt': None
                }
                
                dataset.append(entry)
                
                if self.api_calls % 50 == 0:
                    self.check_rate_limit()
                    
            except Exception as e:
                print(f"  Error processing {repo.full_name}: {e}")
                continue
        
        self.stats['final_count'] = len(dataset)
        print(f"\n  ✓ Generated {len(dataset)} dataset entries")
        return dataset
    
    def save_dataset(self, dataset, filename='dataset.jsonl'):
        """
        Save dataset to JSONL file.
        
        Args:
            dataset: List of dataset entries
            filename: Output filename
        """
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            for entry in dataset:
                f.write(json.dumps(entry, ensure_ascii=False) + '\n')
        
        print(f"\n  ✓ Saved {len(dataset)} entries to {filepath}")
    
    def save_stats(self, filename='crawl_stats.json'):
        """Save crawling statistics."""
        filepath = os.path.join(self.logs_dir, filename)
        
        stats_output = {
            'timestamp': datetime.now().isoformat(),
            'total_api_calls': self.api_calls,
            'elapsed_time_minutes': (time.time() - self.start_time) / 60,
            'statistics': self.stats
        }
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(stats_output, f, indent=2, ensure_ascii=False)
        
        print(f"  ✓ Saved statistics to {filepath}")
    
    def run_full_pipeline(self, queries, target_size=1000):
        """
        Run the complete crawling pipeline.
        
        Args:
            queries: List of search query strings
            target_size: Target number of repositories in final dataset
        """
        print("=" * 80)
        print("GITHUB DATASET CRAWLER - FULL PIPELINE")
        print("=" * 80)
        print(f"Target size: {target_size} repositories")
        print(f"Output directory: {self.output_dir}")
        print("=" * 80)
        
        # Step 1: Search repositories
        print("\n[1/5] Searching repositories...")
        repos = self.search_repositories(queries, max_per_query=2000)
        
        if not repos:
            print("  ✗ No repositories found. Exiting.")
            return
        
        # Step 2: Filter repositories
        print("\n[2/5] Filtering repositories...")
        filtered = self.filter_repos(repos)
        
        if not filtered:
            print("  ✗ No repositories passed filters. Exiting.")
            return
        
        # Step 3: Deduplicate
        print("\n[3/5] Deduplicating repositories...")
        unique = self.deduplicate(filtered)
        
        if not unique:
            print("  ✗ No unique repositories found. Exiting.")
            return
        
        # Limit to target size
        if len(unique) > target_size:
            print(f"\n  Limiting to {target_size} repositories...")
            unique = unique[:target_size]
        
        # Step 4: Generate dataset
        print("\n[4/5] Generating dataset...")
        dataset = self.generate_dataset(unique)
        
        if not dataset:
            print("  ✗ Failed to generate dataset. Exiting.")
            return
        
        # Step 5: Save outputs
        print("\n[5/5] Saving outputs...")
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.save_dataset(dataset, f'dataset_{timestamp}.jsonl')
        self.save_stats(f'crawl_stats_{timestamp}.json')
        
        # Print summary
        elapsed = time.time() - self.start_time
        print("\n" + "=" * 80)
        print("PIPELINE COMPLETED!")
        print("=" * 80)
        print(f"Total API calls: {self.api_calls}")
        print(f"Time elapsed: {elapsed/60:.1f} minutes")
        print(f"Final dataset size: {len(dataset)}")
        print(f"\nFiltering breakdown:")
        for reason, count in sorted(self.stats['filtered_out'].items(), key=lambda x: x[1], reverse=True)[:10]:
            print(f"  - {reason}: {count}")
        print("=" * 80)
