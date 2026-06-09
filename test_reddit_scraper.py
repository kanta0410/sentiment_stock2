import asyncio
import sys
import os
sys.path.append(os.path.join(os.getcwd(), "backend"))
from app.services.scraper.reddit_scraper import fetch_reddit_sentiment

async def test():
    ticker = "7203.T"
    print(f"Testing Reddit scraper for: {ticker}")
    posts = await fetch_reddit_sentiment(ticker, limit=10)
    print(f"Found {len(posts)} posts")
    for p in posts[:3]:
        print(f" - {p['title']} (Score: {p['score_upvotes']}, Comments: {p['num_comments']})")

    ticker2 = "AAPL"
    print(f"\nTesting Reddit scraper for: {ticker2}")
    posts2 = await fetch_reddit_sentiment(ticker2, limit=10)
    print(f"Found {len(posts2)} posts")
    for p in posts2[:3]:
        print(f" - {p['title']} (Score: {p['score_upvotes']}, Comments: {p['num_comments']})")

if __name__ == "__main__":
    asyncio.run(test())
