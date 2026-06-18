import streamlit as st

st.set_page_config(
    page_title="AI 文档助手",
    page_icon="📄",
)

st.title("AI 文档智能问答系统")
st.write("上传文档并输入问题，系统将根据文档内容生成回答。")

uploaded_file = st.file_uploader(
    "上传文档",
    type=["txt", "pdf"],
)

question = st.text_input("请输入你想询问的问题")

if st.button("提交问题"):
    if uploaded_file is None:
        st.warning("请先上传一份文档。")
    elif not question.strip():
        st.warning("请输入问题。")
    else:
        st.success("界面运行正常，下一步接入文档解析和大模型。")