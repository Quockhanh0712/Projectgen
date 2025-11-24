@echo off
REM GitHub Dataset Crawler - Windows Batch Script
REM This script helps run the crawler easily on Windows

echo ========================================
echo GitHub Dataset Crawler
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

echo Python found: 
python --version
echo.

REM Check if dependencies are installed
echo Checking dependencies...
python -c "import github" >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo Dependencies not installed. Installing now...
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo.
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
    echo.
    echo Dependencies installed successfully!
    echo.
)

REM Check if .env file exists
if not exist .env (
    echo.
    echo ERROR: .env file not found
    echo Please create .env file with your GitHub token:
    echo GITHUB_TOKEN=your_token_here
    echo.
    pause
    exit /b 1
)

REM Main menu
:menu
echo.
echo ========================================
echo What would you like to do?
echo ========================================
echo 1. Test setup and GitHub connection
echo 2. Analyze a single repository
echo 3. Run full crawler (1500 repos, ~2-3 hours)
echo 4. Run quick test (50 repos, ~10 minutes)
echo 5. Exit
echo.
set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" goto test
if "%choice%"=="2" goto analyze
if "%choice%"=="3" goto full
if "%choice%"=="4" goto quick
if "%choice%"=="5" goto end

echo Invalid choice. Please try again.
goto menu

:test
echo.
echo Running setup test...
python test_setup.py
pause
goto menu

:analyze
echo.
set /p repo="Enter repository name (e.g., pallets/flask): "
python analyze_repo.py %repo%
pause
goto menu

:full
echo.
echo ========================================
echo FULL CRAWLER
echo ========================================
echo This will:
echo - Search ~5000-10000 repositories
echo - Filter and deduplicate
echo - Generate dataset with ~1500 repos
echo - Take approximately 2-3 hours
echo.
set /p confirm="Continue? (y/n): "
if /i "%confirm%" neq "y" goto menu

echo.
echo Starting crawler...
python main.py
echo.
echo ========================================
echo Crawler completed!
echo ========================================
echo Check the dataset/ folder for output files
echo Check the logs/ folder for statistics
pause
goto menu

:quick
echo.
echo ========================================
echo QUICK TEST CRAWLER
echo ========================================
echo This will run a quick test with 50 repos
echo Expected time: ~10 minutes
echo.

REM Create temporary main script for quick test
echo import os > temp_quick_run.py
echo from dotenv import load_dotenv >> temp_quick_run.py
echo from github_crawler import GitHubDatasetCrawler >> temp_quick_run.py
echo. >> temp_quick_run.py
echo load_dotenv() >> temp_quick_run.py
echo token = os.getenv('GITHUB_TOKEN') >> temp_quick_run.py
echo crawler = GitHubDatasetCrawler(token, output_dir="dataset_test") >> temp_quick_run.py
echo queries = ["stars:100..500 language:Python size:^<5000"] >> temp_quick_run.py
echo crawler.run_full_pipeline(queries, target_size=50) >> temp_quick_run.py

python temp_quick_run.py
del temp_quick_run.py

echo.
echo ========================================
echo Quick test completed!
echo ========================================
echo Check the dataset_test/ folder for output
pause
goto menu

:end
echo.
echo Goodbye!
exit /b 0
