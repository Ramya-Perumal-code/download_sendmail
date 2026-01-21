import requests
from bs4 import BeautifulSoup
import os
import time

def download_csv_from_website(url, target_filename):
    """
    Scrapes the given URL for CSV links and downloads the specified file.
    Includes responsible scraping practices like User-Agent and rate limiting.
    """
    # 1. Identify your scraper with a User-Agent header
    # This is a best practice to show you are a responsible bot
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'From': 'your-email@example.com'  # Optional: helps site owners contact you if needed
    }

    print(f"Fetching content from: {url}")
    try:
        # Use headers in the request
        response = requests.get(url, headers=headers)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching the website: {e}")
        return

    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Find all links that end with .csv
    csv_links = []
    for link in soup.find_all('a'):
        href = link.get('href')
        if href and href.endswith('.csv'):
            if not href.startswith('http'):
                base_url = url.rsplit('/', 1)[0]
                href = f"{base_url}/{href}"
            csv_links.append(href)

    if not csv_links:
        print("No CSV links found on the page.")
        return

    print(f"Found {len(csv_links)} CSV links.")
    
    target_link = next((link for link in csv_links if target_filename in link), None)
    
    if target_link:
        # 2. Rate Limiting: Wait a second before the next request
        # This prevents overwhelming the server with rapid-fire requests
        print("Waiting 1 second to be respectful to the server...")
        time.sleep(1)

        print(f"Downloading: {target_link}")
        try:
            csv_response = requests.get(target_link, headers=headers)
            csv_response.raise_for_status()
            
            local_filename = os.path.basename(target_link)
            with open(local_filename, 'wb') as f:
                f.write(csv_response.content)
            print(f"Successfully downloaded: {local_filename}")
        except requests.exceptions.RequestException as e:
            print(f"Error downloading the CSV: {e}")
    else:
        print(f"Could not find a link for {target_filename}")

if __name__ == "__main__":
    # Example URL with CSV files
    target_url = "https://vincentarelbundock.github.io/Rdatasets/datasets.html"
    # File we want to download
    file_to_download = "ConsumerGood.csv"
    
    download_csv_from_website(target_url, file_to_download)
