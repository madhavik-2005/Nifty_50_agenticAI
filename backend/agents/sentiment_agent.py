from agents.base_agent import BaseAgent
from data.news_data import fetch_news
from data.news_cleaning import clean_news
from models.summarizer import Summarizer
from models.finbert import FinBERT
from state import SENTIMENT_WINDOW

class SentimentAgent(BaseAgent):
    def __init__(self):
        super().__init__("SentimentAgent")
        self.summarizer = Summarizer()
        self.finbert = FinBERT()

    def step(self):
        news = clean_news(fetch_news())
        summaries = self.summarizer.summarize(news)
        score = self.finbert.score(summaries)

        SENTIMENT_WINDOW.append(score)
        rolling = sum(SENTIMENT_WINDOW) / len(SENTIMENT_WINDOW)

        return {
            "sentiment_series": list(SENTIMENT_WINDOW),
            "rolling_score": rolling
        }
