import requests
from bs4 import BeautifulSoup

def fetch_caixin_weekly():
    url = "https://weekly.caixin.com/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36"
    }
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        response.encoding = 'utf-8'
        return response.text
    except Exception as e:
        print(f"Error fetching URL: {e}")
        return None

def parse_weekly_content(html):
    if not html:
        return
    
    soup = BeautifulSoup(html, 'html.parser')
    
    # Find the latest issue URL from the main page
    latest_issue_div = soup.find('div', class_='focus xsj')
    if not latest_issue_div:
        print("Could not find latest issue div.")
        return

    # The middle part usually has the cover link
    cover_link_tag = latest_issue_div.find('div', class_='mi').find('a')
    if not cover_link_tag:
        print("Could not find cover link.")
        return
        
    issue_url = cover_link_tag['href']
    print(f"Latest Issue URL: {issue_url}")
    
    # Fetch the issue page
    print("Fetching issue page...")
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36"
    }
    try:
        resp = requests.get(issue_url, headers=headers)
        resp.raise_for_status()
        resp.encoding = 'utf-8'
        
        with open("issue_page.html", "w", encoding="utf-8") as f:
            f.write(resp.text)
        print("Saved issue page to issue_page.html")
        
    except Exception as e:
        print(f"Failed to fetch issue page: {e}")


if __name__ == "__main__":
    html = fetch_caixin_weekly()
    if html:
        with open("caixin_weekly.html", "w", encoding="utf-8") as f:
            f.write(html)
        print("Saved to caixin_weekly.html")
        parse_weekly_content(html)
