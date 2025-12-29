from apscheduler.schedulers.background import BackgroundScheduler
from ..services.scraper import fetch_rss_feeds
from ..services.processor import process_new_articles
from ..db.session import SessionLocal
from loguru import logger

def scheduled_job():
    logger.info("Starting scheduled job: RSS Fetch and Process")
    db = SessionLocal()
    try:
        fetch_rss_feeds(db)
        process_new_articles(db)
        logger.info("Scheduled job completed successfully")
    except Exception as e:
        logger.error(f"Error in scheduled job: {str(e)}")
    finally:
        db.close()

def start_scheduler():
    scheduler = BackgroundScheduler()
    # Add job to run every 1 hour
    scheduler.add_job(scheduled_job, 'interval', hours=1)
    scheduler.start()
    logger.info("Scheduler started")
