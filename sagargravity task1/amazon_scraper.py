import requests
from bs4 import BeautifulSoup
import csv
import time
import random
from datetime import datetime

def scrape_amazon_laptops(max_pages=50):
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept-Language': 'en-US,en;q=0.9',
        'Accept-Encoding': 'gzip, deflate, br',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
        'Sec-Fetch-Dest': 'document',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': 'none',
        'Sec-Fetch-User': '?1',
        'Cache-Control': 'max-age=0'
    }

    scraped_data = []

    
    for page in range(1, max_pages + 1):
        url = f"https://www.amazon.in/s?k=laptop&page={page}" if page > 1 else "https://www.amazon.in/s?k=laptop"
        print(f"Fetching data from {url} (Page {page})...")
        
        try:
            response = requests.get(url, headers=headers)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching page {page}: {e}")
            break

        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Check if we hit a CAPTCHA page
        if "Type the characters you see in this image" in soup.text or "To discuss automated access to Amazon data please contact" in soup.text:
            print(f"\nAmazon blocked the request with a CAPTCHA on page {page}.")
            print("Stopping the scrape to save what we have so far.")
            break

        # Find all product containers
        products = soup.find_all('div', {'data-component-type': 's-search-result'})
        
        if not products:
            print(f"\nNo products found on page {page}. We might have reached the end or Amazon blocked us silently.")
            break

        for product in products:
            # Title
            title_elem = product.find('h2')
            title = title_elem.text.strip() if title_elem else "N/A"
            
            # Price
            price_elem = product.find('span', class_='a-price-whole')
            price = price_elem.text.strip() if price_elem else "N/A"
            
            # Rating
            rating_elem = product.find('span', class_='a-icon-alt')
            rating = rating_elem.text.strip() if rating_elem else "N/A"
            
            # Image
            image_elem = product.find('img', class_='s-image')
            image_url = image_elem['src'] if image_elem and 'src' in image_elem.attrs else "N/A"
            
            # Ad / Organic Result
            is_ad = "Organic"
            sponsor_elements = product.find_all('span', class_='a-color-secondary')
            for el in sponsor_elements:
                if 'Sponsored' in el.text:
                    is_ad = "Ad"
                    break
                    
            if is_ad == "Organic":
                s_label = product.select_one('.puis-sponsored-label-text, .puis-sponsored-label-info-icon')
                if s_label:
                    is_ad = "Ad"
                    
            scraped_data.append({
                'Title': title,
                'Price': price,
                'Rating': rating,
                'Image URL': image_url,
                'Result Type': is_ad
            })

        print(f"Scraped {len(products)} products from page {page}. Total so far: {len(scraped_data)}")
        
        # Check if there is a next page
        next_button = soup.find('a', class_='s-pagination-next')
        if not next_button or 's-pagination-disabled' in next_button.get('class', []):
            print("\nNo more pages left to scrape.")
            break
            
        # Add a random delay to avoid getting blocked too quickly by Amazon
        if page < max_pages:
            delay = random.uniform(2, 5)
            print(f"Waiting for {delay:.2f} seconds before the next page...")
            time.sleep(delay)

    if not scraped_data:
        print("No products were scraped at all.")
        return

    # Generate filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"amazon_laptops_{timestamp}.csv"
    
    # Save to CSV
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['Title', 'Price', 'Rating', 'Image URL', 'Result Type']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for row in scraped_data:
            writer.writerow(row)
            
    print(f"\nSuccessfully scraped {len(scraped_data)} products and saved to {filename}")

if __name__ == "__main__":
    scrape_amazon_laptops(max_pages=50)
