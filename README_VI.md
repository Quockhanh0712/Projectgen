# 🚀 GitHub Crawler - Hướng Dẫn Tiếng Việt

## ✅ ĐÃ SẴN SÀNG!

Môi trường ảo Python đã được tạo và tất cả thư viện đã cài đặt xong!

---

## 🎯 CHẠY NHANH (3 CÁCH)

### Cách 1: Menu tiếng Việt (ĐỀ XUẤT) ⭐
```powershell
.\chay.bat
```
Menu tương tác với đầy đủ chức năng bằng tiếng Việt.

### Cách 2: Dòng lệnh trực tiếp
```powershell
# Kích hoạt môi trường
.\.venv\Scripts\Activate.ps1

# Chạy crawler
python main.py
```

### Cách 3: Test nhanh (10 phút, 50 repos)
```powershell
.\.venv\Scripts\Activate.ps1
python quick_test.py
```

---

## 📋 CÁC LỆNH CƠ BẢN

```powershell
# 1. Kiểm tra setup
python test_setup.py

# 2. Phân tích 1 repo
python analyze_repo.py pallets/flask

# 3. Test nhanh (50 repos)
python quick_test.py

# 4. Full crawler (1500 repos)
python main.py
```

---

## 📊 KẾT QUẢ

Sau khi chạy xong:
- **Dataset**: `dataset/dataset_YYYYMMDD_HHMMSS.jsonl`
- **Thống kê**: `logs/crawl_stats_YYYYMMDD_HHMMSS.json`

Mỗi dòng trong file JSONL là 1 repository với:
- Metadata (stars, forks, license, ...)
- README content
- Cấu trúc thư mục
- Thông tin dự án

---

## ⚙️ TÙY CHỈNH

### Thay đổi query tìm kiếm
Sửa `main.py` dòng 15-27:
```python
queries = [
    "stars:10..1000 language:Python",
    "stars:50..500 language:TypeScript topic:web",
]
```

### Thay đổi số lượng repos
Sửa `main.py` dòng 30:
```python
crawler.run_full_pipeline(queries, target_size=500)
```

### Điều chỉnh bộ lọc
Sửa `utils.py` → hàm `validate_structure()` và `validate_enterprise_criteria()`

---

## 📚 TÀI LIỆU

- **HUONG_DAN.md** - Hướng dẫn chi tiết tiếng Việt ⭐
- **INDEX.md** - Điều hướng toàn bộ tài liệu
- **QUICKSTART.md** - Bắt đầu nhanh (English)
- **PROJECT_SUMMARY.md** - Tổng quan dự án
- **README.md** - Tài liệu đầy đủ (English)

---

## 🔍 QUY TRÌNH CRAWLER

```
BƯỚC 1: Tìm kiếm trên GitHub (~5000 repos)
   ↓
BƯỚC 2: Lọc theo tiêu chí (license, README, CI/CD, tests, ...)
   ↓
BƯỚC 3: Kiểm tra cấu trúc (folders, files, LOC)
   ↓
BƯỚC 4: Xóa trùng lặp (MinHash)
   ↓
BƯỚC 5: Tạo dataset JSONL
```

---

## ⏱️ THỜI GIAN & CHI PHÍ

| Chế độ | Số Repos | Thời gian | Chi phí |
|--------|----------|-----------|---------|
| Test nhanh | 50 | ~10 phút | $0 |
| Full crawl | 1500 | 2-3 giờ | $0 |

**Lưu ý**: GitHub API hoàn toàn MIỄN PHÍ với token!

---

## 🐛 XỬ LÝ LỖI

### "Module not found"
```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### "Token invalid"
- Kiểm tra file `.env`
- Lấy token mới: https://github.com/settings/tokens
- Cần scopes: `public_repo`, `read:org`

### "Rate limit exceeded"
- Crawler tự động xử lý
- Hoặc kiểm tra: `python test_setup.py`

---

## 💡 MẸO HAY

1. ✅ **Chạy test nhanh trước**: `python quick_test.py`
2. ✅ **Dùng menu tiếng Việt**: `.\chay.bat`
3. ✅ **Chạy ban đêm**: Cho full crawl (2-3 giờ)
4. ✅ **Kiểm tra rate limit**: `python test_setup.py`
5. ✅ **Backup token**: Lưu token GitHub

---

## 📞 HỖ TRỢ

- **Hướng dẫn chi tiết**: Xem `HUONG_DAN.md`
- **Tài liệu đầy đủ**: Xem `README.md` (English)
- **GitHub API**: https://docs.github.com/en/rest

---

## 🎉 BẮT ĐẦU NGAY!

```powershell
# Cách dễ nhất - Dùng menu tiếng Việt
.\chay.bat

# Hoặc chạy trực tiếp
.\.venv\Scripts\Activate.ps1
python main.py
```

**Chúc bạn thành công! 🚀**

---

*Cập nhật: 24/11/2025*
