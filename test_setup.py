"""
Quick test script to verify GitHub token and basic functionality.
"""
import os
from dotenv import load_dotenv
from github import Github, GithubException


def test_github_connection():
    """Test GitHub API connection and token validity."""
    print("=" * 60)
    print("GitHub Crawler - Connection Test")
    print("=" * 60)
    
    # Load token
    load_dotenv()
    token = os.getenv('GITHUB_TOKEN')
    
    if not token:
        print("❌ GITHUB_TOKEN not found in .env file")
        print("\nPlease create a .env file with:")
        print("GITHUB_TOKEN=your_token_here")
        return False
    
    print(f"✅ Token found: {token[:20]}...")
    
    try:
        # Test connection
        g = Github(token)
        
        # Get rate limit
        rate_limit = g.get_rate_limit()
        print(f"\n📊 Rate Limit Status:")
        print(f"   Core: {rate_limit.core.remaining}/{rate_limit.core.limit}")
        print(f"   Search: {rate_limit.search.remaining}/{rate_limit.search.limit}")
        print(f"   Reset at: {rate_limit.core.reset}")
        
        # Test search
        print(f"\n🔍 Testing repository search...")
        repos = g.search_repositories(query="stars:100..200 language:Python", sort='stars')
        
        count = 0
        print(f"\n📦 Sample repositories:")
        for repo in repos[:5]:
            print(f"   {repo.full_name} - ⭐ {repo.stargazers_count}")
            count += 1
        
        print(f"\n✅ Connection successful! Found {repos.totalCount} repos")
        print(f"✅ API is working correctly")
        
        return True
        
    except GithubException as e:
        print(f"\n❌ GitHub API Error: {e}")
        if e.status == 401:
            print("   Token is invalid or expired")
            print("   Get a new token from: https://github.com/settings/tokens")
        return False
    except Exception as e:
        print(f"\n❌ Unexpected Error: {e}")
        return False


def test_imports():
    """Test if all required modules can be imported."""
    print("\n" + "=" * 60)
    print("Testing module imports...")
    print("=" * 60)
    
    modules = [
        'github',
        'dotenv',
        'pandas',
        'radon',
        'datasketch',
        'tqdm',
        'requests'
    ]
    
    all_ok = True
    for module in modules:
        try:
            __import__(module)
            print(f"✅ {module}")
        except ImportError:
            print(f"❌ {module} - NOT INSTALLED")
            all_ok = False
    
    if not all_ok:
        print("\n❌ Some modules are missing. Install them with:")
        print("   pip install -r requirements.txt")
        return False
    
    print("\n✅ All modules imported successfully")
    return True


if __name__ == "__main__":
    # Test imports
    imports_ok = test_imports()
    
    if imports_ok:
        # Test GitHub connection
        connection_ok = test_github_connection()
        
        if connection_ok:
            print("\n" + "=" * 60)
            print("🎉 All tests passed! You're ready to crawl!")
            print("=" * 60)
            print("\nRun the crawler with:")
            print("   python main.py")
        else:
            print("\n" + "=" * 60)
            print("⚠️  Connection test failed. Check your token.")
            print("=" * 60)
    else:
        print("\n" + "=" * 60)
        print("⚠️  Import test failed. Install dependencies first.")
        print("=" * 60)
