import requests
from bs4 import BeautifulSoup
import logging

logger = logging.getLogger(__name__)

class CaixinScraper:
    BASE_URL = "https://weekly.caixin.com/"
    HEADERS = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36"
    }

    def fetch_latest_issue(self):
        """
        Fetches the latest issue of Caixin Weekly.
        Returns a dictionary with issue details and articles.
        """
        try:
            logger.info("Fetching main page...")
            response = requests.get(self.BASE_URL, headers=self.HEADERS)
            response.raise_for_status()
            response.encoding = 'utf-8'
            soup = BeautifulSoup(response.text, 'html.parser')

            # Find latest issue URL
            latest_issue_div = soup.find('div', class_='focus xsj')
            if not latest_issue_div:
                logger.error("Could not find latest issue div on main page.")
                return None

            cover_link_tag = latest_issue_div.find('div', class_='mi').find('a')
            if not cover_link_tag:
                logger.error("Could not find cover link on main page.")
                return None
            
            issue_url = cover_link_tag['href']
            logger.info(f"Latest Issue URL: {issue_url}")

            return self.fetch_issue_content(issue_url)

        except Exception as e:
            logger.error(f"Error fetching latest issue: {e}")
            return None

    def fetch_issue_content(self, issue_url):
        try:
            logger.info(f"Fetching issue page: {issue_url}")
            response = requests.get(issue_url, headers=self.HEADERS)
            response.raise_for_status()
            response.encoding = 'utf-8'
            soup = BeautifulSoup(response.text, 'html.parser')

            issue_data = {
                "url": issue_url,
                "title": "",
                "date": "",
                "cover_image": "",
                "articles": []
            }

            # Parse Issue Info
            container = soup.find('div', class_='magazine-container')
            if container:
                title_div = container.find('div', class_='title')
                if title_div:
                    issue_data["title"] = title_div.get_text(strip=True)
                
                source_div = container.find('div', class_='source')
                if source_div:
                    issue_data["date"] = source_div.get_text(strip=True)

            # Parse Cover Image
            cover_div = soup.find('div', class_='cover')
            if cover_div:
                img = cover_div.find('img')
                if img:
                    issue_data["cover_image"] = img.get('src', '')

            # Parse Cover Story
            report_div = soup.find('div', class_='report')
            if report_div:
                dl = report_div.find('dl')
                if dl:
                    dt = dl.find('dt')
                    dd = dl.find('dd')
                    article = {
                        "category": "封面报道",
                        "title": dt.get_text(strip=True) if dt else "",
                        "url": dt.find('a')['href'] if dt and dt.find('a') else "",
                        "summary": dd.get_text(strip=True) if dd else ""
                    }
                    issue_data["articles"].append(article)

            # Parse Other Articles
            # Articles are distributed in magContentlf2, magContentce, magContentri2
            columns = ['magContentlf2', 'magContentce', 'magContentri2']
            
            for col_class in columns:
                col_div = soup.find('div', class_=col_class)
                if not col_div:
                    continue
                
                # Iterate through children to respect order of headers and articles
                current_category = "其他"
                for child in col_div.children:
                    if child.name == 'div' and 'magIntrotit' in child.get('class', []):
                        current_category = child.get_text(strip=True)
                    elif child.name == 'dl':
                        dt = child.find('dt')
                        dd_summary = None
                        # The summary is usually in a dd that does not have class 'date'
                        for dd in child.find_all('dd'):
                            if 'date' not in dd.get('class', []):
                                dd_summary = dd
                                break
                        
                        if dt:
                            a_tag = dt.find('a')
                            if a_tag:
                                article = {
                                    "category": current_category,
                                    "title": a_tag.get_text(strip=True),
                                    "url": a_tag['href'],
                                    "summary": dd_summary.get_text(strip=True) if dd_summary else ""
                                }
                                issue_data["articles"].append(article)

            return issue_data

        except Exception as e:
            logger.error(f"Error parsing issue content: {e}")
            return None
