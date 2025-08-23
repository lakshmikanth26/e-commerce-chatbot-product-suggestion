"""
Chat Handler - Processes user input and generates responses
"""

import re
from typing import Dict, List
from scrapers.product_scraper import ProductScraper

class ChatHandler:
    def __init__(self):
        self.product_scraper = ProductScraper()
        self.greeting_responses = [
            "Hello! I'm your shopping assistant. What product are you looking for today?",
            "Hi there! I can help you find products from Amazon, Flipkart, Myntra and more. What do you need?",
            "Welcome! Tell me what you're shopping for and I'll find the best options for you!"
        ]
        
    def process_user_input(self, user_input: str) -> Dict:
        """
        Process user input and return appropriate response
        
        Args:
            user_input: User's message
            
        Returns:
            Dictionary with response message and products
        """
        user_input = user_input.strip().lower()
        
        # Check for greetings
        if self._is_greeting(user_input):
            return {
                "message": self._get_greeting_response(),
                "products": []
            }
        
        # Check for help requests
        if self._is_help_request(user_input):
            return {
                "message": self._get_help_response(),
                "products": []
            }
        
        # Extract product search query
        search_query = self._extract_search_query(user_input)
        
        if not search_query:
            return {
                "message": "I couldn't understand what product you're looking for. Could you please be more specific? For example: 'I need a smartphone under 20000' or 'Looking for running shoes'",
                "products": []
            }
        
        # Determine platforms based on user input
        platforms = self._determine_platforms(user_input)
        
        # Check if demo mode is enabled
        import streamlit as st
        demo_mode = getattr(st.session_state, 'demo_mode', False)
        
        if demo_mode:
            # Use demo products directly
            products = self._get_demo_products(search_query)
            if products:
                return {
                    "message": f"🎭 **Demo Mode**: Here are sample results for '{search_query}':",
                    "products": products
                }
        
        # Search for products
        products = self.product_scraper.search_products(search_query, platforms)
        
        if not products:
            # Show fallback demo data when scraping fails
            products = self._get_demo_products(search_query)
            if products:
                return {
                    "message": f"⚠️ **Demo Mode**: Scraping is currently blocked by platforms. Here are sample results for '{search_query}' to demonstrate the interface:",
                    "products": products
                }
            else:
                return {
                    "message": f"I couldn't find any products for '{search_query}'. Try using different keywords or check your spelling.",
                    "products": []
                }
        
        # Generate response message
        response_message = self._generate_product_response(search_query, len(products), platforms)
        
        return {
            "message": response_message,
            "products": products
        }
    
    def _is_greeting(self, text: str) -> bool:
        """Check if user input is a greeting"""
        greetings = ['hi', 'hello', 'hey', 'good morning', 'good afternoon', 'good evening']
        return any(greeting in text for greeting in greetings)
    
    def _is_help_request(self, text: str) -> bool:
        """Check if user is asking for help"""
        help_keywords = ['help', 'how to use', 'what can you do', 'how does this work']
        return any(keyword in text for keyword in help_keywords)
    
    def _get_greeting_response(self) -> str:
        """Return a greeting response"""
        import random
        return random.choice(self.greeting_responses)
    
    def _get_help_response(self) -> str:
        """Return help information"""
        return """
        I'm your shopping assistant! Here's how I can help you:
        
        🔍 **Search for products**: Just tell me what you're looking for
        - Example: "I need a smartphone under 15000"
        - Example: "Looking for running shoes for men"
        - Example: "Show me laptops with good battery life"
        
        🛒 **Multiple platforms**: I search across Amazon, Flipkart, Myntra, and more
        
        💡 **Tips for better results**:
        - Be specific about your requirements (brand, price range, features)
        - Mention the category (electronics, clothing, shoes, etc.)
        - Include any preferences (color, size, budget)
        
        Just type what you're looking for and I'll find the best options for you!
        """
    
    def _extract_search_query(self, text: str) -> str:
        """Extract search query from user input"""
        # Remove common phrases and extract the main product query
        text = text.lower()
        
        # Remove common prefixes
        prefixes_to_remove = [
            "i want", "i need", "looking for", "show me", "find me", "search for",
            "i'm looking for", "can you find", "help me find", "get me"
        ]
        
        for prefix in prefixes_to_remove:
            if text.startswith(prefix):
                text = text[len(prefix):].strip()
                break
        
        # Remove articles
        text = re.sub(r'\b(a|an|the)\b', '', text).strip()
        
        # Clean up extra spaces
        text = ' '.join(text.split())
        
        return text if text else ""
    
    def _determine_platforms(self, text: str) -> List[str]:
        """Determine which platforms to search based on user input"""
        platforms = []
        
        if 'amazon' in text:
            platforms.append('amazon')
        if 'flipkart' in text:
            platforms.append('flipkart')
        if 'myntra' in text:
            platforms.append('myntra')
        
        # If no specific platform mentioned, search all
        if not platforms:
            platforms = ['amazon', 'flipkart', 'myntra']
        
        return platforms
    
    def _generate_product_response(self, query: str, product_count: int, platforms: List[str]) -> str:
        """Generate response message for product search results"""
        platform_names = {
            'amazon': 'Amazon',
            'flipkart': 'Flipkart', 
            'myntra': 'Myntra'
        }
        
        platform_list = [platform_names.get(p, p) for p in platforms]
        platform_str = ", ".join(platform_list[:-1]) + f" and {platform_list[-1]}" if len(platform_list) > 1 else platform_list[0]
        
        return f"I found {product_count} products for '{query}' from {platform_str}. Click on any product to visit the store page!"
    
    def _get_demo_products(self, query: str) -> List[Dict]:
        """Generate demo products based on search query"""
        query_lower = query.lower()
        
        # Different demo products for different categories
        if any(word in query_lower for word in ['phone', 'smartphone', 'mobile']):
            return [
                {
                    'title': 'Samsung Galaxy A54 5G (Awesome Blue, 128GB)',
                    'price': '₹26,999',
                    'rating': '4.3 out of 5 stars',
                    'link': 'https://www.amazon.in/demo-product-1',
                    'platform': 'Amazon',
                    'image': 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=300&h=300&fit=crop'
                },
                {
                    'title': 'OnePlus Nord CE 3 Lite 5G (Pastel Lime, 8GB RAM)',
                    'price': '₹19,999',
                    'rating': '4.1 out of 5 stars',
                    'link': 'https://www.flipkart.com/demo-product-1',
                    'platform': 'Flipkart',
                    'image': 'https://images.unsplash.com/photo-1592899677977-9c10ca588bbd?w=300&h=300&fit=crop'
                },
                {
                    'title': 'Xiaomi Redmi Note 12 Pro 5G (Glacier Blue, 6GB)',
                    'price': '₹23,999',
                    'rating': '4.2 out of 5 stars',
                    'link': 'https://www.amazon.in/demo-product-2',
                    'platform': 'Amazon',
                    'image': None
                }
            ]
        elif any(word in query_lower for word in ['shoe', 'shoes', 'footwear', 'running', 'sports']):
            return [
                {
                    'title': 'Nike Air Max 270 Running Shoes for Men',
                    'price': '₹8,995',
                    'rating': '4.5 out of 5 stars',
                    'link': 'https://www.myntra.com/demo-product-1',
                    'platform': 'Myntra',
                    'image': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=300&h=300&fit=crop'
                },
                {
                    'title': 'Adidas Ultraboost 22 Men\'s Running Shoes',
                    'price': '₹12,499',
                    'rating': '4.4 out of 5 stars',
                    'link': 'https://www.amazon.in/demo-product-3',
                    'platform': 'Amazon',
                    'image': None
                },
                {
                    'title': 'Puma RS-X Reinvention Sneakers',
                    'price': '₹6,999',
                    'rating': '4.2 out of 5 stars',
                    'link': 'https://www.flipkart.com/demo-product-2',
                    'platform': 'Flipkart',
                    'image': None
                }
            ]
        elif any(word in query_lower for word in ['laptop', 'computer', 'programming', 'coding']):
            return [
                {
                    'title': 'Dell Inspiron 15 3000 Laptop (Intel Core i5, 8GB RAM)',
                    'price': '₹52,990',
                    'rating': '4.3 out of 5 stars',
                    'link': 'https://www.amazon.in/demo-product-4',
                    'platform': 'Amazon',
                    'image': 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=300&h=300&fit=crop'
                },
                {
                    'title': 'HP Pavilion Gaming Laptop (AMD Ryzen 5, 16GB RAM)',
                    'price': '₹65,990',
                    'rating': '4.4 out of 5 stars',
                    'link': 'https://www.flipkart.com/demo-product-3',
                    'platform': 'Flipkart',
                    'image': None
                }
            ]
        elif any(word in query_lower for word in ['headphone', 'earphone', 'audio', 'wireless', 'bluetooth']):
            return [
                {
                    'title': 'Sony WH-CH720N Wireless Noise Canceling Headphones',
                    'price': '₹8,990',
                    'rating': '4.4 out of 5 stars',
                    'link': 'https://www.amazon.in/demo-product-5',
                    'platform': 'Amazon',
                    'image': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=300&h=300&fit=crop'
                },
                {
                    'title': 'boAt Airdopes 141 Bluetooth Truly Wireless Earbuds',
                    'price': '₹1,299',
                    'rating': '4.0 out of 5 stars',
                    'link': 'https://www.flipkart.com/demo-product-4',
                    'platform': 'Flipkart',
                    'image': None
                }
            ]
        else:
            # Generic demo products
            return [
                {
                    'title': f'Sample Product for "{query}" - Premium Quality',
                    'price': '₹2,999',
                    'rating': '4.2 out of 5 stars',
                    'link': 'https://www.amazon.in/demo-sample',
                    'platform': 'Amazon',
                    'image': None
                },
                {
                    'title': f'Best "{query}" - Top Rated Choice',
                    'price': '₹1,999',
                    'rating': '4.3 out of 5 stars',
                    'link': 'https://www.flipkart.com/demo-sample',
                    'platform': 'Flipkart',
                    'image': None
                }
            ]
