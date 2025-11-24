# Quick Start Guide

## Setup (5 minutes)

### 1. Install Python dependencies
```powershell
pip install -r requirements.txt
```

### 2. Verify your GitHub token
The token is already configured in `.env` file. Test it:
```powershell
python test_setup.py
```

You should see:
- ✅ All modules imported
- ✅ Token validated
- 📊 Rate limit status
- 🔍 Sample repositories

### 3. Test on a single repository (optional)
```powershell
python analyze_repo.py pallets/flask
```

This will show detailed analysis of Flask repository including:
- Enterprise criteria validation
- Structure statistics
- Directory tree
- Accept/reject decision

## Running the Crawler

### Quick Run (1500 repos, ~2-3 hours)
```powershell
python main.py
```

This will:
1. Search ~5000-10000 repositories
2. Filter based on enterprise criteria
3. Remove duplicates using MinHash
4. Generate `dataset/dataset_YYYYMMDD_HHMMSS.jsonl`
5. Save statistics to `logs/crawl_stats_YYYYMMDD_HHMMSS.json`

### Monitor Progress
The crawler prints progress for each step:
```
[1/5] Searching repositories...
  Searching: stars:10..1000 language:Python size:<10000
    Found: 1234 repos
  Total unique repos found: 5678

[2/5] Filtering repositories...
  Filtering: 100%|████████████| 5678/5678
  ✓ Filtered: 1234/5678 repos passed

[3/5] Deduplicating repositories...
  Deduplicating: 100%|████████████| 1234/1234
  ✓ Unique: 987/1234 repos (removed 247 duplicates)

[4/5] Generating dataset...
  Generating: 100%|████████████| 987/987
  ✓ Generated 987 dataset entries

[5/5] Saving outputs...
  ✓ Saved 987 entries to dataset/dataset_20241124_153045.jsonl
  ✓ Saved statistics to logs/crawl_stats_20241124_153045.json

PIPELINE COMPLETED!
```

## Customization

### Change target size
Edit `main.py`:
```python
crawler.run_full_pipeline(queries, target_size=500)  # Instead of 1500
```

### Add custom search queries
Edit `main.py`:
```python
queries = [
    "stars:100..1000 language:Python topic:machine-learning",
    "stars:50..500 language:Rust topic:cli",
    # Your custom queries...
]
```

### Adjust filtering criteria
Edit `utils.py` → `validate_structure()`:
```python
def validate_structure(stats):
    return (
        2 <= stats['root_folders_count'] <= 10 and  # More flexible
        3 <= stats['all_folders_count'] <= 20 and
        5 <= stats['source_files_count'] <= 50 and
        200 <= stats['loc'] <= 15000
    )
```

## Output Format

### Dataset file (`dataset/*.jsonl`)
Each line is a JSON object:
```json
{
  "id": "owner_repo",
  "source": "github_crawl",
  "language": "Python",
  "project_type": "web_api",
  "metadata": {
    "repo_url": "https://github.com/owner/repo",
    "stars": 150,
    "loc": 2500,
    "num_files": 15,
    ...
  },
  "readme": "...",
  "tree_structure": "...",
  "proposal": null,
  "user_prompt": null
}
```

### Statistics file (`logs/*.json`)
```json
{
  "timestamp": "2024-11-24T15:30:45",
  "total_api_calls": 8234,
  "elapsed_time_minutes": 145.5,
  "statistics": {
    "total_searched": 5678,
    "filtered_out": {
      "No CI/CD config": 1234,
      "Structure invalid": 567,
      "No tests folder": 890,
      ...
    },
    "duplicates_removed": 247,
    "final_count": 987
  }
}
```

## Troubleshooting

### "Rate limit exceeded"
- Wait for rate limit to reset (crawler does this automatically)
- Check remaining calls: `python test_setup.py`

### "No repositories found"
- Test your query on GitHub: https://github.com/search
- Make sure query syntax is correct
- Try broader criteria (more stars range, remove size limit)

### "Import errors"
```powershell
pip install -r requirements.txt
```

### "Token invalid"
- Get new token: https://github.com/settings/tokens
- Update `.env` file
- Test: `python test_setup.py`

## Next Steps

After crawling:

1. **Review dataset**: 
   ```powershell
   # View first entry
   Get-Content dataset/dataset_*.jsonl | Select-Object -First 1 | ConvertFrom-Json | ConvertTo-Json -Depth 10
   ```

2. **Generate proposals**: Use LLM (GPT-4) to populate `proposal` and `user_prompt` fields

3. **Split dataset**: Divide into train/val/test

4. **Train model**: Use for fine-tuning project structure generation

## Estimated Costs & Time

- **API Cost**: $0 (GitHub API is free)
- **Time**: 2-4 hours for 1500 repos
- **Storage**: ~50-100MB for 1500 repos
- **LLM Cost** (for proposals): $100-200

## Rate Limits

- Core API: **5,000 requests/hour** ✅
- Search API: **30 requests/minute** ✅
- Reset time: Shown in `test_setup.py`

---

**Need help?** Check `README.md` for detailed documentation!
