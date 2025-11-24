# 🚀 HƯỚNG DẪN CHẠY GITHUB CRAWLER

## ✅ ĐÃ CÀI ĐẶT XONG!

Môi trường ảo Python đã được tạo và tất cả thư viện đã được cài đặt thành công!

---

## 📋 CÁCH CHẠY

### Bước 1: Kích hoạt môi trường ảo (mỗi lần mở terminal mới)

```powershell
.\.venv\Scripts\Activate.ps1
```

Bạn sẽ thấy `(.venv)` xuất hiện ở đầu dòng lệnh.

### Bước 2: Kiểm tra setup (đã chạy và OK ✅)

```powershell
python test_setup.py
```

### Bước 3: Chạy crawler

**Chạy đầy đủ (crawl 1500 repos, mất 2-3 giờ):**
```powershell
python main.py
```

**Hoặc dùng menu tương tác (dễ nhất):**
```powershell
.\run.bat
```

**Hoặc test nhanh (chỉ 50 repos, 10 phút):**
```powershell
python quick_test.py
```

---

## 🎯 CÁC LỆNH HỮU ÍCH

### Phân tích 1 repo cụ thể
```powershell
python analyze_repo.py pallets/flask
```

### Xem kết quả dataset
```powershell
# Xem entry đầu tiên
Get-Content dataset\*.jsonl | Select -First 1 | ConvertFrom-Json | ConvertTo-Json -Depth 10

# Đếm số lượng repos
(Get-Content dataset\*.jsonl).Count
```

### Xem thống kê crawl
```powershell
Get-Content logs\*.json | ConvertFrom-Json | ConvertTo-Json -Depth 10
```

---

## 📁 KẾT QUẢ ĐẦU RA

Sau khi chạy xong, bạn sẽ có:

- **`dataset/dataset_YYYYMMDD_HHMMSS.jsonl`** - Dataset chính (1000-1500 repos)
- **`logs/crawl_stats_YYYYMMDD_HHMMSS.json`** - Thống kê chi tiết

---

## ⚙️ TÙY CHỈNH

### Thay đổi query tìm kiếm
Sửa file `main.py`, dòng 15-27:

```python
queries = [
    "stars:10..1000 language:Python size:<10000",
    "stars:50..500 language:TypeScript topic:web",
    # Thêm query của bạn...
]
```

### Thay đổi số lượng repos
Sửa file `main.py`, dòng 30:

```python
crawler.run_full_pipeline(queries, target_size=500)  # Thay vì 1500
```

### Điều chỉnh bộ lọc
Sửa file `utils.py`, hàm `validate_structure()`:

```python
def validate_structure(stats):
    return (
        3 <= stats['root_folders_count'] <= 8 and      # Thay đổi ở đây
        5 <= stats['all_folders_count'] <= 15 and      # Và đây
        10 <= stats['source_files_count'] <= 30 and    # Và đây
        500 <= stats['loc'] <= 10000                    # Và đây
    )
```

---

## 🔍 HIỂU QUÁ TRÌNH CRAWL

```
[1/5] TÌM KIẾM repositories trên GitHub
      ↓ ~5000-10000 repos tìm thấy

[2/5] LỌC theo tiêu chí enterprise
      ✅ License hợp lệ (MIT, Apache, BSD)
      ✅ README đủ dài (≥500 ký tự)
      ✅ Có CI/CD config
      ✅ Có folder test
      ✅ Kích thước 100KB - 10MB
      ✅ Cập nhật trong 2 năm qua
      ✅ Tối thiểu 10 stars
      ↓ ~2000 repos đạt

[3/5] KIỂM TRA cấu trúc
      ✅ Folders gốc: 3-8
      ✅ Tổng folders: 5-15
      ✅ Files code: 10-30
      ✅ Dòng code: 500-10,000
      ↓ ~1200 repos đạt

[4/5] XÓA TRÙNG LẶP (MinHash)
      ↓ ~1000 repos unique

[5/5] TẠO DATASET
      ✅ Xuất ra file JSONL
```

---

## 💡 MẸO

1. **Chạy test nhanh trước**: `python quick_test.py` (50 repos, 10 phút)
2. **Theo dõi progress**: Crawler sẽ hiển thị thanh tiến trình
3. **Kiểm tra rate limit**: `python test_setup.py`
4. **Chạy ban đêm**: Cho crawl đầy đủ (2-3 giờ)
5. **Backup token**: Lưu token GitHub của bạn ở nơi an toàn

---

## ⚠️ LƯU Ý

### Rate Limit
- **Core API**: 5,000 requests/giờ ✅
- **Search API**: 30 requests/phút ✅
- Crawler tự động xử lý, bạn không cần lo

### Thời gian
- **Test nhanh**: ~10 phút (50 repos)
- **Full crawl**: ~2-3 giờ (1500 repos)

### Chi phí
- **GitHub API**: MIỄN PHÍ ✅
- **Lưu trữ**: ~50-100MB cho 1500 repos
- **Tổng**: $0

---

## 🐛 XỬ LÝ LỖI

### Lỗi: "Module not found"
```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Lỗi: "Token invalid"
- Kiểm tra file `.env`
- Lấy token mới: https://github.com/settings/tokens
- Cần scopes: `public_repo`, `read:org`

### Lỗi: "Rate limit exceeded"
- Đợi hoặc kiểm tra: `python test_setup.py`
- Crawler tự động đợi khi cần

---

## 🎓 CÁC FILE QUAN TRỌNG

| File | Mục đích |
|------|----------|
| `main.py` | Điểm bắt đầu - chạy file này |
| `github_crawler.py` | Logic crawler chính |
| `utils.py` | Các hàm lọc và kiểm tra |
| `test_setup.py` | Kiểm tra setup |
| `analyze_repo.py` | Phân tích 1 repo |
| `.env` | Token GitHub (đã config) |

---

## 📚 TÀI LIỆU KHÁC

- **INDEX.md** - Chỉ dẫn điều hướng
- **QUICKSTART.md** - Hướng dẫn nhanh (tiếng Anh)
- **PROJECT_SUMMARY.md** - Tổng quan dự án
- **VISUAL_GUIDE.md** - Sơ đồ quy trình
- **README.md** - Tài liệu đầy đủ

---

## ✅ CHECKLIST TRƯỚC KHI CHẠY

- [x] Môi trường ảo đã tạo
- [x] Thư viện đã cài đặt
- [x] GitHub token đã config
- [x] Test setup thành công ✅
- [ ] Đã review search queries (tùy chọn)
- [ ] Sẵn sàng đợi 2-3 giờ

---

## 🚀 BẮT ĐẦU NGAY

```powershell
# 1. Kích hoạt môi trường (nếu chưa)
.\.venv\Scripts\Activate.ps1

# 2. Chạy crawler
python main.py

# Hoặc dùng menu
.\run.bat
```

**Chúc bạn crawl thành công! 🎉**

---

*Cập nhật: 24/11/2025*
*GitHub Crawler v1.0 - Tiếng Việt*
