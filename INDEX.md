# 📚 DOCUMENTATION INDEX

Welcome! This is your complete guide to the GitHub Dataset Crawler project.

## 🚀 Quick Start (Choose Your Path)

### ⚡ Fast Track (5 minutes)
1. **Read**: [QUICKSTART.md](QUICKSTART.md)
2. **Run**: `python test_setup.py`
3. **Crawl**: `python main.py`

### 🎯 Visual Learner
1. **Read**: [VISUAL_GUIDE.md](VISUAL_GUIDE.md)
2. **Understand**: Pipeline diagrams and flow charts
3. **Run**: `run.bat` (interactive menu)

### 📖 Detailed Study
1. **Read**: [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)
2. **Review**: [README.md](README.md)
3. **Customize**: Edit `main.py` and `utils.py`

---

## 📋 File Directory

### 🎓 Documentation Files

| File | Purpose | When to Read |
|------|---------|--------------|
| **📄 INDEX.md** | This file - navigation guide | First! Start here |
| **📄 PROJECT_SUMMARY.md** | Complete overview of everything | Want full understanding |
| **📄 QUICKSTART.md** | 5-minute quick start guide | Want to start immediately |
| **📄 VISUAL_GUIDE.md** | Visual workflow diagrams | Visual learner |
| **📄 README.md** | Full technical documentation | Need detailed reference |

### 💻 Code Files

| File | Lines | Purpose | Modify? |
|------|-------|---------|---------|
| **main.py** | ~60 | Entry point, search queries | ✅ Yes - customize queries |
| **github_crawler.py** | ~350 | Core crawler pipeline | ⚠️ Advanced only |
| **utils.py** | ~250 | Validation & analysis | ✅ Yes - adjust filters |
| **test_setup.py** | ~100 | Setup verification | ❌ No |
| **analyze_repo.py** | ~100 | Single repo analyzer | ❌ No |

### ⚙️ Configuration Files

| File | Purpose | Action Required |
|------|---------|----------------|
| **.env** | GitHub token (configured) | ✅ Already set up |
| **.env.example** | Example environment file | ℹ️ Reference only |
| **requirements.txt** | Python dependencies | 📦 Run: `pip install -r requirements.txt` |
| **.gitignore** | Git ignore rules | ❌ Don't modify |

### 🪟 Windows Scripts

| File | Purpose |
|------|---------|
| **run.bat** | Interactive menu launcher |

---

## 🗺️ Navigation Map

```
START HERE
    │
    ├─── Want overview? ────────► PROJECT_SUMMARY.md
    │
    ├─── Want quick start? ─────► QUICKSTART.md
    │
    ├─── Visual learner? ───────► VISUAL_GUIDE.md
    │
    ├─── Need details? ─────────► README.md
    │
    └─── Ready to code? ────────► main.py
```

---

## 📖 Reading Order Recommendations

### 🥉 Minimum (10 minutes)
1. **INDEX.md** (this file)
2. **QUICKSTART.md**
3. Run `python test_setup.py`
4. Run `python main.py`

### 🥈 Recommended (30 minutes)
1. **INDEX.md** (this file)
2. **PROJECT_SUMMARY.md**
3. **VISUAL_GUIDE.md**
4. Run `python test_setup.py`
5. Run `python analyze_repo.py pallets/flask`
6. Review and edit `main.py`
7. Run `python main.py`

### 🥇 Complete (60 minutes)
1. **INDEX.md** (this file)
2. **PROJECT_SUMMARY.md**
3. **VISUAL_GUIDE.md**
4. **README.md**
5. **QUICKSTART.md**
6. Review all code files
7. Customize filters in `utils.py`
8. Customize queries in `main.py`
9. Run full pipeline
10. Review output and logs

---

## 🎯 By Use Case

### "I just want to crawl GitHub now!"
→ **QUICKSTART.md** → `python main.py`

### "I want to understand the system first"
→ **PROJECT_SUMMARY.md** → **VISUAL_GUIDE.md**

### "I need to customize filtering"
→ **README.md** → Edit `utils.py`

### "I want different languages/topics"
→ Edit `main.py` → Change `queries` list

### "I'm getting errors"
→ **README.md** → "Troubleshooting" section

### "I want to analyze one repo first"
→ `python analyze_repo.py owner/repo`

---

## 🔍 Find Information Fast

### Setup & Installation
- **QUICKSTART.md** → "Setup (5 minutes)"
- **README.md** → "Installation"

### Configuration
- **README.md** → "Usage" → "Custom Configuration"
- **main.py** → Lines 15-27 (queries)
- **utils.py** → Lines 15-60 (filters)

### Search Queries
- **README.md** → "Search Query Syntax"
- **PROJECT_SUMMARY.md** → "Search Query Tips"
- **main.py** → Lines 15-27

### Filtering Criteria
- **README.md** → "Filtering Criteria"
- **utils.py** → `validate_enterprise_criteria()`
- **utils.py** → `validate_structure()`

### Output Format
- **README.md** → "Output Format"
- **PROJECT_SUMMARY.md** → "Output Format"
- **github_crawler.py** → `generate_dataset()`

### Troubleshooting
- **README.md** → "Troubleshooting"
- **PROJECT_SUMMARY.md** → "Troubleshooting"
- **VISUAL_GUIDE.md** → "Common Issues & Quick Fixes"

### API & Rate Limits
- **README.md** → "Rate Limits"
- **PROJECT_SUMMARY.md** → "Rate Limits"
- `python test_setup.py`

### Examples
- **README.md** → "Advanced Usage"
- **PROJECT_SUMMARY.md** → "Usage Examples"

---

## 💡 Key Concepts Reference

### Enterprise Criteria
Files: `utils.py:validate_enterprise_criteria()`, README.md
- Valid license
- README quality
- CI/CD config
- Test presence
- Size constraints
- Activity level
- Star count

### Structure Validation
Files: `utils.py:validate_structure()`, README.md
- Root folders: 3-8
- Total folders: 5-15
- Source files: 10-30
- Lines of code: 500-10,000

### Pipeline Steps
Files: `github_crawler.py:run_full_pipeline()`, VISUAL_GUIDE.md
1. Search repositories
2. Filter (enterprise + structure)
3. Deduplicate (MinHash LSH)
4. Generate dataset
5. Save outputs

---

## 🛠️ Customization Guide

### Change Search Criteria
**File**: `main.py`
**Lines**: 15-27
**What**: Modify `queries` list

### Adjust Filters
**File**: `utils.py`
**Function**: `validate_enterprise_criteria()`
**Lines**: 15-60

### Change Structure Requirements
**File**: `utils.py`
**Function**: `validate_structure()`
**Lines**: 125-135

### Modify Output Format
**File**: `github_crawler.py`
**Function**: `generate_dataset()`
**Lines**: 250-285

### Change Target Size
**File**: `main.py`
**Line**: 30 (in function call)

---

## 📊 Statistics & Monitoring

### Before Running
```powershell
python test_setup.py
```
Shows:
- Token validity ✅
- Rate limits 📊
- Sample search results 🔍

### During Running
Watch console output:
- Step progress bars
- API call counts
- Filtering statistics
- Time estimates

### After Running
**Dataset**: `dataset/dataset_TIMESTAMP.jsonl`
- Main output
- One JSON per line
- 1000-1500 entries

**Statistics**: `logs/crawl_stats_TIMESTAMP.json`
- Total API calls
- Time elapsed
- Filtering breakdown
- Duplicates removed

---

## 🎓 Learning Resources

### Understanding the Code
1. Start with `main.py` (simple, 60 lines)
2. Read `utils.py` (helper functions)
3. Review `github_crawler.py` (main logic)

### Understanding GitHub API
- **Docs**: https://docs.github.com/en/rest
- **PyGithub**: https://pygithub.readthedocs.io/
- **Rate Limits**: See README.md

### Understanding MinHash
- **Concept**: Deduplication algorithm
- **Purpose**: Remove similar/forked repos
- **Threshold**: 80% similarity
- **File**: `github_crawler.py:deduplicate()`

---

## ✅ Verification Checklist

Before you start:
- [ ] Read at least one documentation file
- [ ] Installed Python dependencies (`pip install -r requirements.txt`)
- [ ] GitHub token configured in `.env`
- [ ] Ran `python test_setup.py` successfully
- [ ] Understand what the crawler does
- [ ] Know where output will be saved

Ready to crawl:
- [ ] Reviewed search queries in `main.py`
- [ ] Understand rate limits (5000/hour)
- [ ] Have 2-3 hours for full crawl
- [ ] Disk space available (~100MB)

After crawling:
- [ ] Check `dataset/` folder for JSONL file
- [ ] Review `logs/` for statistics
- [ ] Verify entry count (should be 1000-1500)
- [ ] Spot-check a few entries manually

---

## 🚀 Quick Commands

```powershell
# Test setup
python test_setup.py

# Analyze single repo
python analyze_repo.py pallets/flask

# Run full crawler
python main.py

# Windows launcher
run.bat

# View dataset entry (PowerShell)
Get-Content dataset\*.jsonl | Select -First 1 | ConvertFrom-Json | ConvertTo-Json -Depth 10

# Count entries
(Get-Content dataset\*.jsonl).Count
```

---

## 📞 Getting Help

### In This Project
1. **Check documentation**: Likely answered in README.md or PROJECT_SUMMARY.md
2. **Review examples**: See "Advanced Usage" sections
3. **Check code comments**: Most functions have docstrings

### External Resources
- **GitHub API**: https://docs.github.com/en/rest
- **PyGithub**: https://pygithub.readthedocs.io/
- **Rate Limits**: https://docs.github.com/en/rest/overview/resources-in-the-rest-api#rate-limiting

---

## 🎉 You're Ready!

Pick your path:
- ⚡ **Fast**: QUICKSTART.md → `python main.py`
- 🎯 **Visual**: VISUAL_GUIDE.md → `run.bat`
- 📖 **Detailed**: PROJECT_SUMMARY.md → Customize → Run

**Happy Crawling! 🚀**

---

*Last updated: 2024-11-24*
*Project: GitHub Dataset Crawler v1.0*
