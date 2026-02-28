import streamlit as st
import requests
import os
# ─────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────

# uses service name inside Docker, falls back to localhost for local dev
API_URL = os.getenv("API_URL", "http://localhost:8000")

st.set_page_config(
    page_title="AWS Bedrock AI Copilot",
    page_icon="🤖",
    layout="centered"
)

# ─────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────

st.title("🤖 AWS Bedrock AI Copilot")
st.caption("Powered by Amazon Nova Lite on AWS Bedrock")

# health check badge at top
try:
    health = requests.get(f"{API_URL}/health", timeout=3)
    if health.status_code == 200:
        data = health.json()
        st.success(f"✅ API Online | Model: {data['model']} | Region: {data['region']}")
    else:
        st.error("❌ API Offline — make sure FastAPI server is running")
except Exception:
    st.error("❌ Cannot reach API — run: uvicorn app.main:app --reload --port 8000")

st.divider()

# ─────────────────────────────────────────
# TABS
# ─────────────────────────────────────────

tab1, tab2, tab3 = st.tabs(["💬 Ask", "📄 Summarize", "🔍 Ask Document"])


# ─────────────────────────────────────────
# TAB 1 — GENERAL Q&A
# ─────────────────────────────────────────

with tab1:
    st.subheader("Ask Anything")
    st.write("Ask a general question — no document needed.")

    question = st.text_area(
        "Your question",
        placeholder="e.g. What is AWS Bedrock?",
        height=100
    )

    if st.button("Ask", key="ask_btn", type="primary"):
        if not question.strip():
            st.warning("Please enter a question.")
        else:
            with st.spinner("Thinking..."):
                try:
                    response = requests.post(
                        f"{API_URL}/ask",
                        json={"question": question},
                        timeout=30
                    )
                    if response.status_code == 200:
                        result = response.json()
                        st.success("Answer")
                        st.write(result["answer"])
                    else:
                        st.error(f"Error {response.status_code}: {response.json().get('detail')}")
                except Exception as e:
                    st.error(f"Could not reach API: {str(e)}")


# ─────────────────────────────────────────
# TAB 2 — DOCUMENT SUMMARIZATION
# ─────────────────────────────────────────

with tab2:
    st.subheader("Summarize a Document")
    st.write("Upload a `.txt` or `.pdf` file to get an AI summary.")

    uploaded_file = st.file_uploader(
        "Choose a file",
        type=["txt", "pdf"],
        key="summarize_upload"
    )

    if uploaded_file:
        st.info(f"📎 {uploaded_file.name} — {round(uploaded_file.size / 1024, 1)} KB")

    if st.button("Summarize", key="summarize_btn", type="primary"):
        if not uploaded_file:
            st.warning("Please upload a file first.")
        else:
            with st.spinner("Summarizing..."):
                try:
                    response = requests.post(
                        f"{API_URL}/summarize",
                        files={"file": (uploaded_file.name, uploaded_file.getvalue())},
                        timeout=60
                    )
                    if response.status_code == 200:
                        result = response.json()
                        st.success("Summary")
                        st.write(result["summary"])
                        st.divider()
                        col1, col2 = st.columns(2)
                        col1.metric("File", result["filename"])
                        col2.metric("Document Length", f"{result['char_count']:,} chars")
                    else:
                        st.error(f"Error {response.status_code}: {response.json().get('detail')}")
                except Exception as e:
                    st.error(f"Could not reach API: {str(e)}")


# ─────────────────────────────────────────
# TAB 3 — DOCUMENT Q&A
# ─────────────────────────────────────────

with tab3:
    st.subheader("Ask About a Document")
    st.write("Upload a document and ask a specific question about it.")

    uploaded_doc = st.file_uploader(
        "Choose a file",
        type=["txt", "pdf"],
        key="ask_doc_upload"
    )

    if uploaded_doc:
        st.info(f"📎 {uploaded_doc.name} — {round(uploaded_doc.size / 1024, 1)} KB")

    doc_question = st.text_area(
        "Your question about the document",
        placeholder="e.g. What are the key findings?",
        height=100
    )

    if st.button("Ask Document", key="ask_doc_btn", type="primary"):
        if not uploaded_doc:
            st.warning("Please upload a file first.")
        elif not doc_question.strip():
            st.warning("Please enter a question.")
        else:
            with st.spinner("Analyzing document..."):
                try:
                    response = requests.post(
                        f"{API_URL}/ask-document",
                        data={"question": doc_question},
                        files={"file": (uploaded_doc.name, uploaded_doc.getvalue())},
                        timeout=60
                    )
                    if response.status_code == 200:
                        result = response.json()
                        st.success("Answer")
                        st.write(result["answer"])
                        st.divider()
                        col1, col2 = st.columns(2)
                        col1.metric("File", result["filename"])
                        col2.metric("Question", result["question"][:50] + "...")
                    else:
                        st.error(f"Error {response.status_code}: {response.json().get('detail')}")
                except Exception as e:
                    st.error(f"Could not reach API: {str(e)}")


# ─────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────

st.divider()
st.caption("Built with FastAPI · AWS Bedrock · Amazon Nova Lite · Streamlit")