# Hướng dẫn cài đặt và chạy thuật toán TextRank

Dự án này là một công cụ tóm tắt văn bản tiếng Việt tự động bằng thuật toán **TextRank** (trích xuất các câu quan trọng nhất trong bài).

Dưới đây là hướng dẫn chi tiết từng bước để một người chưa biết gì cũng có thể cài đặt và chạy được chương trình.

## Bước 1: Kiểm tra và Cài đặt Python
Máy tính của bạn cần được cài đặt sẵn ngôn ngữ lập trình **Python** (phiên bản 3.8 trở lên).
1. Mở phần mềm dòng lệnh: **Command Prompt** (trên Windows) hoặc **Terminal** (trên macOS/Linux).
2. Gõ lệnh sau để kiểm tra xem máy đã có Python chưa:
   ```bash
   python --version
   ```
   *(Lưu ý: trên macOS/Linux có thể bạn cần gõ `python3 --version`). Nếu màn hình hiện ra `Python 3.x.x` thì bạn có thể sang Bước 2.*
3. Nếu máy báo lỗi (không tìm thấy python), hãy vào trang chủ [python.org/downloads](https://www.python.org/downloads/) để tải bản cài đặt.
4. **⚠️ Lưu ý đặc biệt cho Windows:** Khi chạy file cài đặt Python, ở ngay màn hình đầu tiên, bạn **BẮT BUỘC** phải tích chọn ô **"Add python.exe to PATH"** (hoặc "Add Python to environment variables") trước khi nhấn nút *Install Now*.

## Bước 2: Di chuyển vào thư mục dự án
Sử dụng dòng lệnh để di chuyển tới thư mục `text-rank` (nơi chứa file `app.py`):
```bash
cd /đường/dẫn/đến/thư/mục/text-rank
```

## Bước 3: Tạo môi trường ảo (Khuyến nghị)
Môi trường ảo giúp cài đặt các thư viện một cách an toàn mà không làm lỗi máy tính. Gõ lệnh sau vào Terminal:

**Đối với Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Đối với macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```
*(Sau khi chạy thành công, bạn sẽ thấy chữ `(venv)` hiện ở đầu dòng lệnh).*

## Bước 4: Cài đặt thư viện cần thiết
Dự án cần một số thư viện phụ trợ. Hãy copy lệnh sau và dán vào Terminal, sau đó nhấn Enter để cài đặt toàn bộ thư viện từ file `requirements.txt` có sẵn trong dự án:
```bash
pip install -r requirements.txt
```

## Bước 5: Chạy chương trình với giao diện Web
Sau khi cài đặt xong thư viện, bạn chỉ cần gõ lệnh sau để mở giao diện web siêu đẹp và thân thiện:
```bash
streamlit run app.py
```
*(Ngay sau khi gõ lệnh, trình duyệt web của bạn sẽ tự động mở ra trang ứng dụng).*

## Kết quả mong đợi
Màn hình sẽ lập tức in ra:
1. Đoạn văn bản gốc.
2. Bản tóm tắt (chương trình tự động chọn lọc giữ lại khoảng 30% số câu chứa thông tin quan trọng nhất).

---

### Hướng dẫn nâng cao: Tích hợp vào dự án của riêng bạn
Nếu bạn là lập trình viên và muốn sử dụng công cụ này vào một app khác của bạn, chỉ cần copy thư mục `src` sang app của bạn và dùng đoạn code sau:
```python
from src.summarizer import TextRankSummarizer

# Khởi tạo mô hình (giữ lại 30% văn bản)
summarizer = TextRankSummarizer(ratio=0.3) 

summary = summarizer.summarize("Văn bản cần tóm tắt của bạn...")
print(summary)
```
