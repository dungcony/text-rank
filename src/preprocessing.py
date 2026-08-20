import re
from underthesea import word_tokenize
from .constants import VIETNAMESE_STOPWORDS

def split_into_sentences(text: str) -> list[str]:
    # chuẩn hóa khoảng trắng và loại bỏ khoảng trắng thừa
    text = re.sub(r'\s+', ' ', text.strip())
    
    # tách văn bản thành các câu dựa trên dấu chấm, chấm than, chấm hỏi
    sentences = re.split(r'(?<=[.!?])\s+', text)
    
    # loại bỏ các câu trống và loại bỏ dấu chấm cuối cùng
    sentences = [s.strip().rstrip('.').strip() for s in sentences if s.strip()]
    
    # loại bỏ các câu ngắn (có ít hơn 5 ký tự) để tránh các câu không có ý nghĩa
    sentences = [s for s in sentences if len(s) >= 5]
    return sentences

def tokenize_vietnamese(text: str) -> str:
    tokens = word_tokenize(text, format="text").lower().split()
    tokens = [t for t in tokens if t not in VIETNAMESE_STOPWORDS and len(t) > 1]
    return " ".join(tokens)
