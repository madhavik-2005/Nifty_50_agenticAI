from langchain_core.documents import Document

def load_financial_knowledge():
    docs = [
        Document(page_content="RBI rate hikes generally increase market volatility."),
        Document(page_content="Positive budget announcements improve banking and infra stocks."),
        Document(page_content="High FII selling often causes short-term NIFTY corrections."),
        Document(page_content="Low volatility periods favor trend-following strategies."),
    ]
    return docs
