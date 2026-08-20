import streamlit as st
from src.summarizer import TextRankSummarizer

st.set_page_config(
    page_title="Tóm Tắt Văn Bản bằng TextRank",
    page_icon="📝",
    layout="wide"
)

st.title("📝 Hệ Thống Tóm Tắt Văn Bản Bằng TextRank")
st.markdown("""
Ứng dụng này sử dụng thuật toán **TextRank** để tự động trích xuất những câu quan trọng nhất từ văn bản tiếng Việt của bạn. 
Hãy dán một đoạn văn bản dài (như bài báo, tin tức) vào ô bên dưới để xem kết quả.
""")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Nhập văn bản cần tóm tắt")
    input_text = st.text_area(
        label="Văn bản gốc",
        label_visibility="hidden",
        height=400,
        placeholder="Dán nội dung bài viết vào đây..."
    )

    ratio = st.slider("Tỷ lệ giữ lại câu", min_value=0.1, max_value=0.9, value=0.3, step=0.1, 
                      help="Chọn 0.3 nghĩa là giữ lại 30% số câu quan trọng nhất của văn bản.")

    # Theo như best practices của Streamlit phiên bản mới
    submit_button = st.button("🚀 Tóm Tắt Ngay", type="primary")

with col2:
    st.subheader("Kết quả tóm tắt")
    if submit_button:
        if not input_text.strip():
            st.warning("Vui lòng nhập văn bản trước khi tóm tắt!")
        else:
            with st.spinner("Đang tính toán ma trận và xếp hạng câu..."):
                summarizer = TextRankSummarizer(ratio=ratio)
                summary = summarizer.summarize(input_text)
                
                st.success("Tóm tắt thành công!")
                st.container(border=True).write(summary)
                
                original_len = len(input_text.split())
                summary_len = len(summary.split())
                if original_len > 0:
                    compression_ratio = (1 - summary_len / original_len) * 100
                    st.caption(f"📊 Độ dài giảm từ **{original_len} từ** xuống còn **{summary_len} từ** (Tỷ lệ nén: **{compression_ratio:.1f}%**).")
    else:
        st.info("Kết quả sẽ hiển thị ở đây sau khi bạn bấm nút.")
        
st.markdown("---")
st.markdown("<div style='text-align: center; color: gray;'>Ứng dụng minh họa thuật toán TextRank</div>", unsafe_allow_html=True)
