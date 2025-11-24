"""
Main script to run the GitHub dataset crawler.

Usage:
    python main.py
"""
import os
from dotenv import load_dotenv
from github_crawler import GitHubDatasetCrawler


def main():
    """Main execution function."""
    # Load environment variables
    load_dotenv()
    token = os.getenv('GITHUB_TOKEN')
    
    if not token:
        print("Error: GITHUB_TOKEN not found in .env file")
        print("Please create a .env file with your GitHub token:")
        print("GITHUB_TOKEN=your_token_here")
        return
    
    # Initialize crawler
    crawler = GitHubDatasetCrawler(token, output_dir="dataset")
    
    # Define search queries
    # These queries target repositories with:
    # - 10-1000 stars (quality indicator)
    # - Various programming languages
    # - Size < 10MB (to avoid huge repos)
    queries = [
        # Python projects
        "stars:10..1000 language:Python size:<10000",
        "stars:50..500 language:Python topic:web",
        "stars:50..500 language:Python topic:api",
        "stars:30..300 language:Python topic:cli",
        "stars:50..500 language:Python topic:automation",
        
        # JavaScript/TypeScript projects
        "stars:10..1000 language:JavaScript size:<10000",
        "stars:10..1000 language:TypeScript size:<10000",
        "stars:50..500 language:TypeScript topic:web",
        "stars:50..500 language:JavaScript topic:api",
        
        # Other languages
        "stars:50..500 language:Go size:<10000",
        "stars:50..500 language:Rust size:<10000",
        "stars:50..500 language:Java size:<10000",
    ]
    
    # Run the full pipeline
    # Target: 1500 repositories (will be filtered down)
    crawler.run_full_pipeline(queries, target_size=1500)


if __name__ == "__main__":
    main()
