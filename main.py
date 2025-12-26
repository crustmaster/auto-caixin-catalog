import os
import logging
from dotenv import load_dotenv
from scraper import CaixinScraper
from notifier import Notifier

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    # Load environment variables
    load_dotenv()
    
    logger.info("Starting Auto Caixin Catalog task...")
    
    # 1. Fetch Data
    scraper = CaixinScraper()
    issue_data = scraper.fetch_latest_issue()
    
    if not issue_data:
        logger.error("Failed to fetch issue data. Aborting.")
        return

    logger.info(f"Successfully fetched issue: {issue_data['title']} ({len(issue_data['articles'])} articles)")

    # 2. Send Notifications
    notifier = Notifier()
    
    # Send Email
    notifier.send_email(issue_data)
    
    # Send WeChat
    notifier.send_wechat(issue_data)
    
    logger.info("Task completed.")

if __name__ == "__main__":
    main()
