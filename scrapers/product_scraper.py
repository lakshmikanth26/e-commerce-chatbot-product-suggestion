"""
Product Scraper - Main class that coordinates scraping from multiple platforms
"""

import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Optional
import time
from fake_useragent import UserAgent
from urllib.parse import quote_plus
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Constants
ACCEPT_LANGUAGE = 'en-US,en;q=0.9'
HTML_PARSER = 'html.parser'
PRICE_NOT_AVAILABLE = "Price not available"
NO_RATING = "No rating"

class ProductScraper:
    def __init__(self):
        self.ua = UserAgent()
        self.session = requests.Session()
        self.retry_count = 3
        self.retry_delay = 2
        
        # Enhanced headers to mimic real browsers
        self.base_headers = {
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8',
            'Accept-Language': ACCEPT_LANGUAGE,
            'Accept-Encoding': 'gzip, deflate, br',
            'DNT': '1',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'none',
            'Cache-Control': 'max-age=0',
        }
        
    def _get_headers_for_site(self, site: str) -> dict:
        """Get site-specific headers with fresh user agent"""
        headers = self.base_headers.copy()
        headers['User-Agent'] = self.ua.random
        
        # Site-specific modifications
        if site == 'amazon':
            headers['Accept'] = 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8'
            headers['Host'] = 'www.amazon.in'
        elif site == 'flipkart':
            headers['Accept'] = 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8'
            headers['Host'] = 'www.flipkart.com'
            headers['X-User-Agent'] = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36'
        elif site == 'myntra':
            headers['Accept'] = 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8'
            headers['Host'] = 'www.myntra.com'
            
        return headers
        
    def _make_request_with_retry(self, url: str, headers: dict, max_retries: int = 3) -> requests.Response:
        """Make HTTP request with retry logic and exponential backoff"""
        import random
        
        for attempt in range(max_retries):
            try:
                # Random delay between requests
                if attempt > 0:
                    delay = self.retry_delay * (2 ** attempt) + random.uniform(0, 1)
                    logger.info(f"Retry attempt {attempt}, waiting {delay:.2f} seconds...")
                    time.sleep(delay)
                
                response = self.session.get(url, headers=headers, timeout=15, allow_redirects=True)
                
                if response.status_code == 200:
                    return response
                elif response.status_code in [503, 429]:  # Service unavailable or rate limited
                    logger.warning(f"Got status {response.status_code}, retrying...")
                    continue
                else:
                    response.raise_for_status()
                    
            except requests.exceptions.RequestException as e:
                logger.warning(f"Request attempt {attempt + 1} failed: {str(e)}")
                if attempt == max_retries - 1:
                    raise
                    
        raise requests.exceptions.RequestException(f"Failed after {max_retries} attempts")
        
    def search_products(self, query: str, platforms: List[str] = None) -> List[Dict]:
        """
        Search for products across multiple platforms
        
        Args:
            query: Search query string
            platforms: List of platforms to search (default: all)
            
        Returns:
            List of product dictionaries
        """
        if platforms is None:
            platforms = ['amazon', 'flipkart', 'myntra']
            
        all_products = []
        
        for platform in platforms:
            try:
                logger.info(f"Searching {platform} for: {query}")
                products = self._search_platform(platform, query)
                all_products.extend(products)
                time.sleep(1)  # Rate limiting
            except Exception as e:
                logger.error(f"Error searching {platform}: {str(e)}")
                continue
                
        return all_products[:20]  # Limit to top 20 results
    
    def _search_platform(self, platform: str, query: str) -> List[Dict]:
        """Search a specific platform"""
        if platform == 'amazon':
            return self._search_amazon(query)
        elif platform == 'flipkart':
            return self._search_flipkart(query)
        elif platform == 'myntra':
            return self._search_myntra(query)
        else:
            return []
    
    def _search_amazon(self, query: str) -> List[Dict]:
        """Search Amazon for products"""
        try:
            encoded_query = quote_plus(query)
            url = f"https://www.amazon.in/s?k={encoded_query}"
            headers = self._get_headers_for_site('amazon')
            
            response = self._make_request_with_retry(url, headers)
            soup = BeautifulSoup(response.content, HTML_PARSER)
            products = []
            
            # Amazon product containers
            product_containers = soup.find_all('div', {'data-component-type': 's-search-result'})
            
            for container in product_containers[:10]:  # Limit to 10 per platform
                try:
                    # Product title
                    title_elem = container.find('h2', class_='a-size-mini')
                    if not title_elem:
                        title_elem = container.find('span', class_='a-size-medium')
                    
                    title = title_elem.get_text(strip=True) if title_elem else "No title"
                    
                    # Product price
                    price_elem = container.find('span', class_='a-price-whole')
                    if not price_elem:
                        price_elem = container.find('span', class_='a-price')
                    
                    price = price_elem.get_text(strip=True) if price_elem else PRICE_NOT_AVAILABLE
                    
                    # Product link
                    link_elem = container.find('a', {'data-csa-c-type': 'link'})
                    if not link_elem:
                        link_elem = container.find('a')
                    
                    link = f"https://www.amazon.in{link_elem.get('href')}" if link_elem else None
                    
                    # Product image  
                    img_elem = container.find('img', class_='s-image')
                    if not img_elem:
                        img_elem = container.find('img')
                    
                    image = None
                    if img_elem:
                        # Try different image attributes
                        image = img_elem.get('src') or img_elem.get('data-src') or img_elem.get('srcset')
                        if image and 'data:image' in image:
                            # Skip base64 placeholder images
                            image = None
                    
                    # Rating
                    rating_elem = container.find('span', class_='a-icon-alt')
                    rating = rating_elem.get_text(strip=True) if rating_elem else NO_RATING
                    
                    if title and link:
                        products.append({
                            'title': title,
                            'price': price,
                            'rating': rating,
                            'link': link,
                            'platform': 'Amazon',
                            'image': image
                        })
                        
                except Exception as e:
                    logger.error(f"Error parsing Amazon product: {str(e)}")
                    continue
                    
            return products
            
        except Exception as e:
            logger.error(f"Error searching Amazon: {str(e)}")
            return []
    
    def _search_flipkart(self, query: str) -> List[Dict]:
        """Search Flipkart for products"""
        try:
            encoded_query = quote_plus(query)
            url = f"https://www.flipkart.com/search?q={encoded_query}"
            headers = self._get_headers_for_site('flipkart')
            
            response = self._make_request_with_retry(url, headers)
            soup = BeautifulSoup(response.content, HTML_PARSER)
            products = []
            
            # Flipkart product containers (updated selectors)
            product_containers = soup.find_all('div', class_='_1AtVbE') or soup.find_all('div', class_='_13oc-S')
            
            for container in product_containers[:10]:
                try:
                    # Product title
                    title_elem = container.find('div', class_='_4rR01T') or container.find('a', class_='IRpwTa')
                    title = title_elem.get_text(strip=True) if title_elem else "No title"
                    
                    # Product price
                    price_elem = container.find('div', class_='_30jeq3') or container.find('div', class_='_1_WHN1')
                    price = price_elem.get_text(strip=True) if price_elem else PRICE_NOT_AVAILABLE
                    
                    # Product link
                    link_elem = container.find('a', class_='IRpwTa') or container.find('a')
                    link = f"https://www.flipkart.com{link_elem.get('href')}" if link_elem and link_elem.get('href') else None
                    
                    # Product image
                    img_elem = container.find('img', class_='_396cs4')
                    if not img_elem:
                        img_elem = container.find('img')
                    
                    image = None
                    if img_elem:
                        # Try different image attributes
                        image = img_elem.get('src') or img_elem.get('data-src')
                        if image and 'data:image' in image:
                            # Skip base64 placeholder images
                            image = None
                    
                    # Rating
                    rating_elem = container.find('div', class_='_3LWZlK')
                    rating = rating_elem.get_text(strip=True) if rating_elem else NO_RATING
                    
                    if title and link:
                        products.append({
                            'title': title,
                            'price': price,
                            'rating': rating,
                            'link': link,
                            'platform': 'Flipkart',
                            'image': image
                        })
                        
                except Exception as e:
                    logger.error(f"Error parsing Flipkart product: {str(e)}")
                    continue
                    
            return products
            
        except Exception as e:
            logger.error(f"Error searching Flipkart: {str(e)}")
            return []
    
    def _search_myntra(self, query: str) -> List[Dict]:
        """Search Myntra for products - mainly for fashion items"""
        try:
            # Skip Myntra for non-fashion queries to avoid 404s
            fashion_keywords = ['shoes', 'clothing', 'dress', 'shirt', 'pants', 'jacket', 'fashion', 'wear', 'apparel']
            if not any(keyword in query.lower() for keyword in fashion_keywords):
                logger.info(f"Skipping Myntra for non-fashion query: {query}")
                return []
                
            encoded_query = quote_plus(query)
            # Use main search page
            url = f"https://www.myntra.com/{encoded_query}"
            headers = self._get_headers_for_site('myntra')
            
            response = self._make_request_with_retry(url, headers)
            soup = BeautifulSoup(response.content, HTML_PARSER)
            products = []
            
            # Myntra product containers
            product_containers = soup.find_all('li', class_='product-base')
            
            for container in product_containers[:10]:
                try:
                    # Product title
                    brand_elem = container.find('h3', class_='product-brand')
                    product_elem = container.find('h4', class_='product-product')
                    
                    brand = brand_elem.get_text(strip=True) if brand_elem else ""
                    product_name = product_elem.get_text(strip=True) if product_elem else ""
                    title = f"{brand} {product_name}".strip()
                    
                    # Product price
                    price_elem = container.find('div', class_='product-price')
                    price = price_elem.get_text(strip=True) if price_elem else PRICE_NOT_AVAILABLE
                    
                    # Product link
                    link_elem = container.find('a')
                    link = f"https://www.myntra.com{link_elem.get('href')}" if link_elem else None
                    
                    # Product image
                    img_elem = container.find('img')
                    image = None
                    if img_elem:
                        # Try different image attributes
                        image = img_elem.get('src') or img_elem.get('data-src')
                        if image and 'data:image' in image:
                            # Skip base64 placeholder images
                            image = None
                    
                    if title and link:
                        products.append({
                            'title': title,
                            'price': price,
                            'rating': "Check on Myntra",
                            'link': link,
                            'platform': 'Myntra',
                            'image': image
                        })
                        
                except Exception as e:
                    logger.error(f"Error parsing Myntra product: {str(e)}")
                    continue
                    
            return products
            
        except Exception as e:
            logger.error(f"Error searching Myntra: {str(e)}")
            return []
