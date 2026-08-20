import numpy as np
import networkx as nx
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from .preprocessing import split_into_sentences, tokenize_vietnamese

class TextRankSummarizer:
    # ratio : float : số lượng phần trăm câu được chọn để tạo tóm tắt (mặc định là 0.3, tức là 30% số câu)
    
    def __init__(self, ratio: float = 0.3):
        self.ratio = ratio

    def _build_similarity_matrix(self, tfidf_vectors) -> np.ndarray:
        return cosine_similarity(tfidf_vectors)

    def _rank_sentences(self, similarity_matrix: np.ndarray) -> dict:
        """
        xây dựng đồ thị từ ma trận tương đông và áp dụng PageRank.
        trả về 1 dict ánh xạ chỉ số câu -> điểm số
        """
        graph = nx.from_numpy_array(similarity_matrix)
        scores = nx.pagerank(graph, max_iter=200)
        return scores

    def summarize(self, text: str, ratio: float | None = None) -> str:
        """Tóm tắt văn bản tiếng Việt bằng phương pháp TextRank."""

        ratio = ratio if ratio is not None else self.ratio

        # bước 1: chia văn bản thành các câu
        sentences = split_into_sentences(text)
        if len(sentences) <= 1:
            return text.strip()

        # bước 2: phân tách câu bằng phương pháp phân đoạn từ tiếng việt (underthesea)
        tokenized = [tokenize_vietnamese(s) for s in sentences]

        # bước 3: vector hóa câu sử dụng TF-IDF
        vectorizer = TfidfVectorizer()
        tfidf_matrix = vectorizer.fit_transform(tokenized)

        # bước 4: xây dựng ma trận tương đồng
        sim_matrix = self._build_similarity_matrix(tfidf_matrix)

        # bước 5: xếp hạng câu sử dụng PageRank
        scores = self._rank_sentences(sim_matrix)

        # bước 6: chọn các câu hàng đầu (giữ nguyên thứ tự gốc)
        n_select = max(1, round(len(sentences) * ratio))
        ranked_indices = sorted(scores, key=scores.get, reverse=True)[:n_select]
        
        # Sắp xếp theo vị trí gốc để duy trì thứ tự đọc
        ranked_indices.sort()

        summary = ". ".join(sentences[i] for i in ranked_indices) + "."
        return summary
