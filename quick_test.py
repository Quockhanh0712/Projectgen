"""
Quick test script - Chạy nhanh với 50 repos (10 phút)
"""
import os
from dotenv import load_dotenv
from github_crawler import GitHubDatasetCrawler


def main():
    """Chạy test nhanh với 50 repositories."""
    print("="*80)
    print("🚀 QUICK TEST - Crawl nhanh 50 repos (~10 phút)")
    print("="*80)
    
    # Load token
    load_dotenv()
    token = os.getenv('GITHUB_TOKEN')
    
    if not token:
        print("❌ Lỗi: Không tìm thấy GITHUB_TOKEN trong file .env")
        return
    
    # Initialize crawler với output folder riêng
    crawler = GitHubDatasetCrawler(token, output_dir="dataset_test")
    
    # Query đơn giản cho test nhanh
    queries = [
        "stars:100..500 language:Python size:<5000",
    ]
    
    print("\n⚡ Chế độ test nhanh:")
    print("   - Query: stars:100..500, Python, size<5MB")
    print("   - Target: 50 repositories")
    print("   - Thời gian: ~10 phút")
    print("   - Output: dataset_test/")
    print("\n")
    
    # Chạy với target size nhỏ
    crawler.run_full_pipeline(queries, target_size=50)
    
    print("\n" + "="*80)
    print("✅ Test hoàn thành!")
    print("="*80)
    print("Kiểm tra kết quả:")
    print("   - Dataset: dataset_test/dataset_*.jsonl")
    print("   - Logs: logs/crawl_stats_*.json")
    print("\nĐể chạy full crawler (1500 repos):")
    print("   python main.py")
    print("="*80)


if __name__ == "__main__":
    main()
