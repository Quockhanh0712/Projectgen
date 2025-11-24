# 🎯 VISUAL WORKFLOW GUIDE

## 📋 File Overview

```
┌─────────────────────────────────────────────────────────────┐
│  CORE FILES                                                 │
├─────────────────────────────────────────────────────────────┤
│  main.py                 → Start here! Main entry point     │
│  github_crawler.py       → The brain - full pipeline        │
│  utils.py                → Helper functions & validators    │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│  TOOLS & UTILITIES                                          │
├─────────────────────────────────────────────────────────────┤
│  test_setup.py           → Test your setup                  │
│  analyze_repo.py         → Analyze single repos             │
│  run.bat                 → Windows launcher (easiest!)      │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│  CONFIGURATION                                              │
├─────────────────────────────────────────────────────────────┤
│  .env                    → Your GitHub token (configured!)  │
│  requirements.txt        → Python packages needed           │
│  .gitignore             → What NOT to commit                │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│  DOCUMENTATION                                              │
├─────────────────────────────────────────────────────────────┤
│  PROJECT_SUMMARY.md      → Complete overview (READ THIS!)   │
│  QUICKSTART.md           → 5-minute quick start             │
│  README.md               → Full documentation               │
└─────────────────────────────────────────────────────────────┘
```

## 🚦 Recommended Path: First Time Users

```
START
  │
  ├─► 1. Read PROJECT_SUMMARY.md
  │       └─► Understand what the system does
  │
  ├─► 2. Run: python test_setup.py
  │       └─► Verify everything is working
  │
  ├─► 3. Run: python analyze_repo.py pallets/flask
  │       └─► See how repo analysis works
  │
  ├─► 4. Edit main.py (optional)
  │       └─► Customize queries or target_size
  │
  └─► 5. Run: python main.py (or run.bat)
          └─► START CRAWLING!
                │
                ├─► Wait 2-3 hours...
                │
                └─► Check dataset/ and logs/ folders
                        │
                        └─► SUCCESS! 🎉
```

## 📊 The Pipeline (Visual)

```
╔════════════════════════════════════════════════════════════╗
║  STEP 1: SEARCH GITHUB                                     ║
╠════════════════════════════════════════════════════════════╣
║  Input:  Search queries                                    ║
║  Query:  "stars:10..1000 language:Python"                  ║
║  Output: ~5,000-10,000 repositories                        ║
╚════════════════════════════════════════════════════════════╝
                        │
                        ▼
╔════════════════════════════════════════════════════════════╗
║  STEP 2: FILTER - ENTERPRISE CRITERIA                      ║
╠════════════════════════════════════════════════════════════╣
║  ✓ Valid license (MIT/Apache/BSD)                          ║
║  ✓ README exists (≥500 chars)                              ║
║  ✓ CI/CD config present                                    ║
║  ✓ Test folder exists                                      ║
║  ✓ Size: 100KB - 10MB                                      ║
║  ✓ Updated in last 2 years                                 ║
║  ✓ Minimum 10 stars                                        ║
╠════════════════════════════════════════════════════════════╣
║  Output: ~2,000 repositories (40% pass)                    ║
╚════════════════════════════════════════════════════════════╝
                        │
                        ▼
╔════════════════════════════════════════════════════════════╗
║  STEP 3: ANALYZE STRUCTURE                                 ║
╠════════════════════════════════════════════════════════════╣
║  Count folders, files, LOC                                 ║
║  ✓ Root folders: 3-8                                       ║
║  ✓ Total folders: 5-15                                     ║
║  ✓ Source files: 10-30                                     ║
║  ✓ Lines of code: 500-10,000                               ║
╠════════════════════════════════════════════════════════════╣
║  Output: ~1,200 repositories (60% pass)                    ║
╚════════════════════════════════════════════════════════════╝
                        │
                        ▼
╔════════════════════════════════════════════════════════════╗
║  STEP 4: DEDUPLICATE (MinHash LSH)                         ║
╠════════════════════════════════════════════════════════════╣
║  Compare code similarity                                   ║
║  Remove forks and clones                                   ║
║  Threshold: 80% similarity                                 ║
╠════════════════════════════════════════════════════════════╣
║  Output: ~1,000 unique repositories (83% unique)           ║
╚════════════════════════════════════════════════════════════╝
                        │
                        ▼
╔════════════════════════════════════════════════════════════╗
║  STEP 5: GENERATE DATASET                                  ║
╠════════════════════════════════════════════════════════════╣
║  Extract:                                                  ║
║  • README content                                          ║
║  • Directory tree structure                                ║
║  • Metadata (stars, forks, LOC, etc.)                      ║
║  • Topics and language                                     ║
║                                                            ║
║  Format: JSONL (one JSON per line)                         ║
╠════════════════════════════════════════════════════════════╣
║  Output: dataset/dataset_TIMESTAMP.jsonl                   ║
║          logs/crawl_stats_TIMESTAMP.json                   ║
╚════════════════════════════════════════════════════════════╝
                        │
                        ▼
                   ✅ DONE!
```

## 🎨 Data Flow

```
┌──────────────┐
│  GitHub API  │
└──────┬───────┘
       │
       │ Rate Limited (5000/hour)
       │
       ▼
┌──────────────────┐     ┌──────────────────┐
│ Search Queries   │────▶│  Raw Repos List  │
│ (12 queries)     │     │  (~5000 repos)   │
└──────────────────┘     └────────┬─────────┘
                                  │
                                  │
                          ┌───────▼────────┐
                          │    Filters     │
                          │  Enterprise +  │
                          │   Structure    │
                          └───────┬────────┘
                                  │
                                  │
                          ┌───────▼────────┐
                          │  Deduplicator  │
                          │   (MinHash)    │
                          └───────┬────────┘
                                  │
                                  │
              ┌───────────────────┴───────────────────┐
              │                                       │
              ▼                                       ▼
    ┌─────────────────┐                   ┌──────────────────┐
    │  dataset.jsonl  │                   │  crawl_stats.json│
    │  (1000-1500     │                   │  (statistics)    │
    │   entries)      │                   │                  │
    └─────────────────┘                   └──────────────────┘
```

## 🔧 Configuration Points

```
main.py
├─► queries = [...]          ← Modify search criteria
└─► target_size=1500         ← Change dataset size

utils.py
├─► validate_enterprise_criteria()
│   ├─► License requirements     ← Add/remove licenses
│   ├─► README min length        ← Change threshold
│   ├─► Size constraints         ← Adjust KB range
│   └─► Star requirements        ← Change minimum stars
│
└─► validate_structure()
    ├─► Root folders: 3-8        ← Adjust range
    ├─► Total folders: 5-15      ← Adjust range
    ├─► Source files: 10-30      ← Adjust range
    └─► Lines of code: 500-10000 ← Adjust range

github_crawler.py
└─► generate_dataset()
    └─► entry = {...}            ← Customize output format
```

## 🎯 Decision Tree: What Command Should I Run?

```
                    START
                      │
                      ▼
              First time using?
                ┌─────┴─────┐
               YES           NO
                │            │
                ▼            ▼
        Run test_setup.py    Want to test
                │            single repo?
                │          ┌──────┴──────┐
                │         YES            NO
                │          │              │
                │          ▼              ▼
                │   analyze_repo.py    Ready for
                │          │            full crawl?
                │          │          ┌────┴────┐
                │          │         YES        NO
                │          │          │          │
                │          │          ▼          ▼
                │          │      main.py    Customize
                │          │       OR        first?
                │          │     run.bat       │
                │          │          │        │
                │          │          │        ▼
                │          │          │    Edit main.py
                │          │          │    or utils.py
                │          │          │        │
                │          └──────────┴────────┘
                │                     │
                └─────────────────────┘
                           │
                           ▼
                      ✅ SUCCESS
```

## 📈 Expected Timeline

```
Hour 0:00  ────► Setup & Test (5 min)
               │
Hour 0:05  ────► Start Crawler
               │
               ├─► [1/5] Search    (0:10)
               │
Hour 0:15  ────┼─► [2/5] Filter    (0:30)
               │
Hour 0:45  ────┼─► [3/5] Dedupe    (0:45)
               │
Hour 1:30  ────┼─► [4/5] Generate  (0:30)
               │
Hour 2:00  ────┼─► [5/5] Save      (0:05)
               │
Hour 2:05  ────► ✅ COMPLETE
               │
               └─► Review Results
```

## 🎓 Learning Path

```
Level 1: Beginner
├─► Run test_setup.py
├─► Run analyze_repo.py
└─► Understand the output

Level 2: Intermediate
├─► Run main.py with defaults
├─► Review dataset and logs
└─► Understand filtering stats

Level 3: Advanced
├─► Customize search queries
├─► Adjust filtering criteria
└─► Modify output format

Level 4: Expert
├─► Add custom validators
├─► Integrate with LLM for proposals
└─► Build training pipeline
```

## 💡 Quick Commands Cheat Sheet

```bash
# Test everything
python test_setup.py

# Analyze single repo
python analyze_repo.py owner/repo-name

# Run full crawler
python main.py

# Windows launcher (easiest!)
run.bat

# View first dataset entry (PowerShell)
Get-Content dataset\dataset_*.jsonl | Select-Object -First 1 | ConvertFrom-Json | ConvertTo-Json -Depth 10

# Count dataset entries (PowerShell)
(Get-Content dataset\dataset_*.jsonl).Count

# View statistics (PowerShell)
Get-Content logs\crawl_stats_*.json | ConvertFrom-Json | ConvertTo-Json -Depth 10
```

## 🚨 Common Issues & Quick Fixes

```
Issue: "Module not found"
Fix:   pip install -r requirements.txt

Issue: "Token invalid"
Fix:   Check .env file, get new token from github.com/settings/tokens

Issue: "Rate limit exceeded"
Fix:   Wait or check: python test_setup.py

Issue: "No repos found"
Fix:   Test query on github.com/search first

Issue: "Too few repos in dataset"
Fix:   Relax criteria in utils.py → validate_structure()
```

---

## 🎉 You're All Set!

Everything is ready to go. Start with:

```powershell
python test_setup.py
```

Then run the full crawler:

```powershell
python main.py
```

**Happy Crawling! 🚀**
