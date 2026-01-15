from langchain_core.prompts import PromptTemplate

def build_rag_prompt(context, market, sentiment, risk, decision):
    return f"""
Use the retrieved financial context below to explain the decision.

Context:
{context}

Market data: {market}
Sentiment score: {sentiment}
Risk level: {risk}
Decision: {decision}

Explain clearly for an investor.
"""
