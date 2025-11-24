# GitHub Dataset Crawler

A comprehensive crawler for building high-quality datasets from GitHub repositories for Project Structure Generation tasks.

## Features

- 🔍 **Advanced Search**: Multi-query search with configurable filters
- ✅ **Enterprise Criteria**: Validates repositories based on:
  - License (MIT, Apache 2.0, BSD)
  - README quality (minimum length)
  - CI/CD configuration
  - Test suite presence
  - Repository activity
  - Size constraints
- 📊 **Structure Analysis**: Counts folders, files, and lines of code
- 🔄 **Deduplication**: MinHash LSH for removing similar repositories
- 📦 **JSONL Output**: Clean dataset format for ML training
- ⚡ **Rate Limit Handling**: Automatic backoff and retry

## Installation

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd crawl_code
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up GitHub token

Create a `.env` file with your GitHub Personal Access Token:

```bash
GITHUB_TOKEN=ghp_your_token_here
```

**To create a GitHub token:**
1. Go to GitHub Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Click "Generate new token"
3. Select scopes: `public_repo`, `read:org`
4. Copy the token and add it to `.env`

## Usage

### Basic Usage

Run the crawler with default settings:

```bash
python main.py
```

This will:
- Search ~5000-10000 repositories across multiple languages
- Apply enterprise filters
- Remove duplicates
- Generate a JSONL dataset in `dataset/` folder
- Save statistics to `logs/` folder

### Custom Configuration

Edit `main.py` to customize:

```python
# Modify search queries
queries = [
    "stars:10..1000 language:Python size:<10000",
    "stars:50..500 language:TypeScript topic:web",
    # Add more queries...
]

# Change target size
crawler.run_full_pipeline(queries, target_size=2000)

# Change output directory
crawler = GitHubDatasetCrawler(token, output_dir="my_dataset")
```

## Search Query Syntax

GitHub search query examples:

```bash
# By stars and language
"stars:10..1000 language:Python"

# By size (in KB)
"size:<10000"

# By topic
"topic:web topic:api"

# By organization
"org:microsoft"

# By push date
"pushed:>2023-01-01"

# Combine multiple criteria
"stars:50..500 language:TypeScript topic:web size:<10000"
```

## Output Format

The crawler generates a JSONL file where each line is a JSON object:

```json
{
  "id": "owner_repo-name",
  "source": "github_crawl",
  "split": "train",
  "language": "Python",
  "project_type": "web_api",
  "metadata": {
    "repo_url": "https://github.com/owner/repo",
    "repo_name": "owner/repo",
    "stars": 150,
    "forks": 25,
    "loc": 2500,
    "num_files": 15,
    "num_folders": 5,
    "license": "MIT License",
    "topics": ["web", "api", "python"],
    "created_at": "2023-01-15T10:30:00Z",
    "updated_at": "2024-11-20T15:45:00Z"
  },
  "readme": "# Project Name\n\nDescription...",
  "tree_structure": "repo/\n├── src/\n│   ├── main.py\n...",
  "proposal": null,
  "user_prompt": null
}
```

## Filtering Criteria

### Enterprise Criteria
- ✅ Valid license (MIT, Apache 2.0, BSD)
- ✅ README ≥ 500 characters
- ✅ CI/CD configuration present
- ✅ Test folder exists
- ✅ Size: 100KB - 10MB
- ✅ Updated within last 2 years
- ✅ Minimum 10 stars

### Structure Criteria
- 📁 Root folders: 3-8
- 📁 Total folders (depth ≤ 2): 5-15
- 📄 Source code files: 10-30
- 📝 Lines of code: 500-10,000

## Rate Limits

- **Unauthenticated**: 60 requests/hour ❌
- **Authenticated**: 5,000 requests/hour ✅
- **Search API**: 30 requests/minute

**Estimated time** for 1500 repos: 2-3 hours with authenticated token

## Project Structure

```
crawl_code/
├── main.py              # Main execution script
├── github_crawler.py    # Core crawler class
├── utils.py             # Validation and analysis utilities
├── requirements.txt     # Python dependencies
├── .env                 # GitHub token (create this)
├── .env.example         # Example environment file
├── .gitignore          # Git ignore rules
├── dataset/            # Output JSONL files (created automatically)
└── logs/               # Crawling statistics (created automatically)
```

## Advanced Usage

### Using the Crawler Programmatically

```python
from dotenv import load_dotenv
import os
from github_crawler import GitHubDatasetCrawler

# Load token
load_dotenv()
token = os.getenv('GITHUB_TOKEN')

# Initialize
crawler = GitHubDatasetCrawler(token, output_dir="my_dataset")

# Custom queries
queries = [
    "stars:100..1000 language:Python topic:machine-learning",
    "stars:50..500 language:Rust",
]

# Run with custom target
crawler.run_full_pipeline(queries, target_size=500)
```

### Analyzing Individual Repositories

```python
from github import Github
from utils import validate_enterprise_criteria, analyze_repo_structure

g = Github(token)
repo = g.get_repo("pallets/flask")

# Validate
valid, reason = validate_enterprise_criteria(repo)
print(f"Valid: {valid}, Reason: {reason}")

# Analyze structure
stats = analyze_repo_structure(repo)
print(f"Folders: {stats['root_folders_count']}")
print(f"Files: {stats['source_files_count']}")
print(f"LOC: {stats['loc']}")
```

### Custom Filtering

Modify `utils.py` to adjust filtering criteria:

```python
def validate_structure(stats):
    """Customize these thresholds"""
    return (
        2 <= stats['root_folders_count'] <= 10 and  # More flexible
        3 <= stats['all_folders_count'] <= 20 and
        5 <= stats['source_files_count'] <= 50 and
        200 <= stats['loc'] <= 15000
    )
```

## Troubleshooting

### Rate Limit Issues

If you hit rate limits frequently:

```python
# In github_crawler.py, adjust check frequency
if self.api_calls % 50 == 0:  # Check every 50 calls instead of 100
    self.check_rate_limit()
```

### Large Repository Timeouts

For repos with many files:

```python
# In utils.py, reduce max_depth
tree = get_repo_structure(repo, max_depth=2)  # Instead of 3
```

### No Repositories Found

Check your search queries:

```bash
# Test on GitHub web interface first
https://github.com/search?q=stars:10..1000+language:Python+size:<10000
```

## Statistics & Monitoring

After each run, check:

- **Dataset file**: `dataset/dataset_YYYYMMDD_HHMMSS.jsonl`
- **Statistics**: `logs/crawl_stats_YYYYMMDD_HHMMSS.json`

Statistics include:
- Total API calls
- Time elapsed
- Repositories searched/filtered/final
- Filtering breakdown by reason
- Duplicates removed

## Next Steps

After crawling:

1. **Review Dataset**: Check `dataset/*.jsonl` files
2. **Generate Proposals**: Use LLM to generate `proposal` and `user_prompt` fields
3. **Split Dataset**: Divide into train/val/test splits
4. **Fine-tune**: Use for training project structure generation models

## Best Practices

1. ✅ **Always use authenticated token** (5000 requests/hour vs 60)
2. ✅ **Monitor rate limits** - crawler does this automatically
3. ✅ **Start with small target_size** for testing (e.g., 50 repos)
4. ✅ **Diversify search queries** for better coverage
5. ✅ **Review filtering stats** to adjust criteria
6. ✅ **Run during off-peak hours** for faster completion

## Cost Estimation

- **API Cost**: $0 (GitHub API is free)
- **Time**: 2-4 hours for 1500 repos
- **LLM Cost** (for generating proposals): $100-200 (GPT-4)
- **Total**: ~$100-200 + time investment

## Contributing

To add new features:

1. **New filters**: Edit `utils.py` → `validate_enterprise_criteria()`
2. **New analyses**: Add functions to `utils.py`
3. **New output formats**: Modify `github_crawler.py` → `generate_dataset()`

## License

MIT License - Feel free to use and modify!

## Support

For issues or questions:
1. Check GitHub API documentation: https://docs.github.com/en/rest
2. Review PyGithub docs: https://pygithub.readthedocs.io/
3. Check rate limit status: `g.get_rate_limit()`

---

**Happy Crawling! 🚀**
