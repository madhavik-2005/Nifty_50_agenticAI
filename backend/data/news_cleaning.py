import re

def clean_news(news):
    return [re.sub(r"[^a-zA-Z ]", "", n.lower()) for n in news]