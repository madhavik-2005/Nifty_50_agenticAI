from langchain_community.llms import Ollama
from rag.knowledge_loader import load_financial_knowledge
from rag.vector_store import create_vector_store
from rag.rag_chain import build_rag_prompt

class ReasoningAgent:
    def __init__(self):
        self.llm = Ollama(model="llama3")

        docs = load_financial_knowledge()
        self.vector_store = create_vector_store(docs)

    def explain(self, market, sentiment, risk, decision):
        query = f"""
Market trend: {market["price_series"][-5:]}
Sentiment: {sentiment["rolling_score"]}
Risk: {risk["risk"]}
"""

        retrieved_docs = self.vector_store.similarity_search(query, k=2)
        context = "\n".join([d.page_content for d in retrieved_docs])

        prompt = build_rag_prompt(
            context,
            market,
            sentiment["rolling_score"],
            risk["risk"],
            decision["decision"]
        )

        return self.llm(prompt)
