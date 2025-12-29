import feedparser
from newspaper import Article as NewspaperArticle
from datetime import datetime
import time
from typing import List, Dict
from loguru import logger
from ..db.models import Article
from sqlalchemy.orm import Session
import uuid

RSS_FEEDS = {
    'tech_news': [
        'https://techcrunch.com/feed/',
        'https://www.theverge.com/rss/index.xml',
        'https://feeds.arstechnica.com/arstechnica/index',
        'https://www.wired.com/feed/rss',
    ],
    'finance': [
        'https://feeds.finance.yahoo.com/rss/topstories',
        'https://www.cnbc.com/id/100003114/device/rss/rss.html',
        'https://feeds.bloomberg.com/markets/news.rss',
    ],
    'ai_research': [
        'https://arxiv.org/rss/cs.AI',
        'https://arxiv.org/rss/cs.LG',
    ],
    'general_news': [
        'https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml',
        'http://feeds.bbci.co.uk/news/rss.xml',
        'https://www.reuters.com/rssFeed/topNews',
    ]
}

def fetch_rss_feeds(db: Session):
    """Fetch latest articles from configured RSS feeds"""
    for content_type, urls in RSS_FEEDS.items():
        for url in urls:
            logger.info(f"Fetching RSS feed: {url}")
            feed = feedparser.parse(url)
            for entry in feed.entries:
                process_entry(db, entry, content_type)

def process_entry(db: Session, entry: Dict, content_type: str):
    """Extract and save article from RSS entry"""
    url = entry.link
    
    # Check if article already exists
    existing = db.query(Article).filter(Article.url == url).first()
    if existing:
        return

    try:
        # Extract full content using Newspaper3k
        article_data = NewspaperArticle(url)
        article_data.download()
        article_data.parse()
        
        # Determine published date
        pub_date = article_data.publish_date
        if not pub_date:
            # Fallback to feed date
            if 'published_parsed' in entry:
                pub_date = datetime.fromtimestamp(time.mktime(entry.published_parsed))
            else:
                pub_date = datetime.now()

        new_article = Article(
            id=uuid.uuid4(),
            url=url,
            title=article_data.title or entry.title,
            content=article_data.text,
            source=entry.get('source', {}).get('title', url.split('/')[2]),
            author=", ".join(article_data.authors) if article_data.authors else None,
            published_date=pub_date,
            content_type=content_type,
            decay_function='fast_decay' if content_type in ['tech_news', 'finance'] else 'medium_decay'
        )
        
        db.add(new_article)
        db.commit()
        logger.info(f"Saved article: {new_article.title}")
        
        # TODO: Trigger vector indexing
        
    except Exception as e:
        logger.error(f"Error processing article {url}: {str(e)}")
        db.rollback()
