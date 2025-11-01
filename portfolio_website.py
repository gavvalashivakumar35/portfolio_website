import streamlit as st

st.set_page_config(page_title="Shiva Kumar Gavvala — GenAI & ML Portfolio", layout="wide")

def main():
    # ----- HEADER -----
    st.title("🧠 Shiva Kumar Gavvala — GenAI & ML Portfolio")
    st.markdown("### Data Analytics • Predictive Modeling • Generative AI • LLM Integrations")
    st.markdown("---")

    # Columns for two sections
    col1, col2 = st.columns(2)

    # ==========================
    # SECTION 1 — PREDICTIVE ML PROJECTS
    # ==========================
    with col1:
        st.header("📊 Predictive ML & Data Analytics Projects")

        ml_projects = [
            {
                "title": "Customer Churn Prediction",
                "subtitle": "Predictive analytics & ML — classification + explainability",
                "summary": "End-to-end churn prediction using feature engineering, model stacking, and SHAP-based explainability.",
                "tech": "Python, scikit-learn, XGBoost, SHAP, FastAPI, Docker",
                "repo": "https://github.com/gavvalashivakumar35/ustomer_churn_prediction",
                "details": "Feature engineering on consumption and pricing patterns. Logistic Regression, LightGBM, and XGBoost ensemble. SHAP explainability to identify churn drivers. Deployed via FastAPI with Streamlit dashboard."
            },
            {
                "title": "GenAI Customer Support Assistant (LLM + RAG)",
                "subtitle": "Conversational assistant with retrieval-augmented generation",
                "summary": "AI support bot that searches across tickets, FAQs, and documents to answer user queries contextually.",
                "tech": "OpenAI, FAISS, LangChain, Python, Streamlit",
                "repo": "https://github.com/gavvalashivakumar35/gen_ai_customer_support",
                "details": "Vector search on support knowledge base using FAISS. LLM + RAG pipeline with context grounding and citation generation. Custom intent routing and analytics dashboard for support teams."
            },
            {
                "title": "Enterprise Document Q&A (RAG on PDFs)",
                "subtitle": "Search and answer across large PDF collections",
                "summary": "RAG pipeline for PDF Q&A with OCR, embeddings, and retrieval with citations.",
                "tech": "OCR, LangChain, Vector DB, FastAPI, Streamlit",
                "repo": "https://github.com/gavvalashivakumar35/enterprice_doc_qa",
                "details": "OCR ingestion and chunking for scanned PDFs. Vector DB retrieval with page-level citations. Secure Q&A interface with role-based access control."
            }
        ]

        for proj in ml_projects:
            with st.expander(f"📘 {proj['title']} — {proj['subtitle']}"):
                st.write(proj['summary'])
                st.markdown(f"**Tech Stack:** {proj['tech']}")
                st.markdown(f"**Details:** {proj['details']}")
                st.markdown(f"[📂 GitHub Repo]({proj['repo']})")

    # ==========================
    # SECTION 2 — GENERATIVE AI PROJECTS
    # ==========================
    with col2:
        st.header("🤖 Generative AI & Intelligent Agent Projects")

        genai_projects = [
            {
                "title": "Data Analyst Agent (Llama-4 + LangChain + SQL)",
                "subtitle": "AI-powered data exploration and insight generation",
                "summary": "Built a LangChain-powered agent capable of analyzing structured data and generating insights conversationally.",
                "tech": "Python, LangChain, Llama-4, SQL, Streamlit, Pandas",
                "repo": "https://github.com/gavvalashivakumar35/data_analyst_agent",
                "details": "Natural language query → SQL + visualization automation. Automated correlation analysis & insight generation. Reduced manual data exploration time by 60%. Interactive Streamlit UI for live analytics."
            },
            {
                "title": "AI-Powered Voice Summary Generator",
                "subtitle": "Generative AI + Speech — GPT + ElevenLabs",
                "summary": "Automates report summarization and converts findings into natural speech.",
                "tech": "OpenAI GPT, ElevenLabs, Python, Streamlit",
                "repo": "https://github.com/gavvalashivakumar35/Ai_voice_summary",
                "details": "GPT-based data summarization and storytelling. ElevenLabs integration for realistic voice narration. Visual dashboards with charts and top KPIs. Audio export for narrated business reports."
            },
            {
                "title": "AI Image Dashboard Generator",
                "subtitle": "Data-to-visual dashboard image generation",
                "summary": "Uses OpenAI’s DALL·E model to generate visual dashboards directly from business metrics.",
                "tech": "OpenAI DALL·E, Pandas, Streamlit",
                "repo": "https://github.com/gavvalashivakumar35/Ai_Image_dashboard_ready_gen_ai_project",
                "details": "Extracts KPIs from datasets to craft prompt templates. Auto-generates dashboard-style images for reports. Integrates seamlessly into data storytelling workflows."
            },
            {
                "title": "Data-to-Image Generator (Stable Diffusion)",
                "subtitle": "Convert structured data into stylized visuals",
                "summary": "Stable Diffusion + ControlNet pipeline that visualizes business data as stylized images.",
                "tech": "Stable Diffusion, ControlNet, Python, Gradio",
                "repo": "https://github.com/gavvalashivakumar35/data_to_image_generator",
                "details": "Custom prompts generated from numeric KPIs and categories. Consistent layout and branding via ControlNet. Batch generation for social media and dashboards."
            }
        ]

        for proj in genai_projects:
            with st.expander(f"🧩 {proj['title']} — {proj['subtitle']}"):
                st.write(proj['summary'])
                st.markdown(f"**Tech Stack:** {proj['tech']}")
                st.markdown(f"**Details:** {proj['details']}")
                st.markdown(f"[📂 GitHub Repo]({proj['repo']})")

    st.markdown("---")

    # ==========================
    # CONTACT SECTION
    # ==========================
    st.header("📫 Contact")
    st.markdown("**Email:** [gavvalashivakumar48@gmail.com](mailto:gavvalashivakumar48@gmail.com)")
    st.markdown("**LinkedIn:** [linkedin.com/in/shivakumar-gavvala-119905266](https://linkedin.com/in/shivakumar-gavvala-119905266)")
    st.info("This Streamlit portfolio showcases Machine Learning, Analytics, and Generative AI projects. All repositories are linked to GitHub.")

if __name__ == '__main__':
    main()
