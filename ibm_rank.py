import re
import requests
from datetime import datetime
from time import sleep
from bs4 import BeautifulSoup


#BASE_URL = "https://research.ibm.com/haifa/ponderthis/challenges/{month}{year}.html"
BASE_URL = "https://research.ibm.com/blog/ponder-this-{month}-{year}"
def month_name(month_index):
    return datetime(1900, month_index, 1).strftime('%B').lower()

def check_url(month, year):
    url = BASE_URL.format(month=month_name(month), year=year)
    print(url)
    try:
        response = requests.get(url, timeout=10)
        response.encoding = 'utf-8'
        key = url.split('/')[-1].split('.')[0] # month + year
        key = key.replace('ponder-this-', '').replace('-', '').title()
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")
            for li in soup.find_all("li"):
                line = li.get_text()
                if re.search(r"(A|P)M [A-Z]{2}T\)", line):
                    if li:
                        for strong in li.find_all('strong'):
                            solver = strong.get_text(strip=True) 
                            solver = solver.replace('*', '')
                            print(key, solver)
    except requests.RequestException as e:
        print(f"Error fetching {url}: {e}")

def main():
    start_year, start_month = 2026, 10 
    now = datetime.now()

    year, month = start_year, start_month
    while (year < now.year) or (year == now.year and month <= now.month):
        check_url(month, year)
        # Step to next month
        month += 1
        if month > 12:
            month = 1
            year += 1
        sleep(0.5)  # Be polite with the server

if __name__ == "__main__":
    main()
