from newspaper import Article
from transformers.pipelines import pipeline
from typing import List, Dict, cast

summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")

def summarize_article(url: str) -> str:
    article = Article(url)
    article.download()
    article.parse()

    if not article.text.strip():
        return "Failed to extract article text."

    # Run the summarization and cast result to expected type
    summary_output = summarizer(
        article.text,
        max_length=150,
        min_length=40,
        do_sample=False
    )

    # Optional cast to satisfy static type checker
    summary_result = cast(List[Dict[str, str]], summary_output)

    return summary_result[0]["summary_text"]
