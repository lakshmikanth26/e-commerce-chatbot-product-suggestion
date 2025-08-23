"""
UI Components - Streamlit UI components for the chatbot
"""

import streamlit as st
import hashlib
from typing import List, Dict

# Import constants for consistency
PRICE_NOT_AVAILABLE = "Price not available"
NO_RATING = "No rating"

class UIComponents:
    def __init__(self):
        self.platform_colors = {
            'Amazon': '#FF9900',
            'Flipkart': '#047BD6', 
            'Myntra': '#FF3F6C'
        }
    
    def render_header(self):
        """Render the main header"""
        st.title("🛒 Shopping Assistant Chatbot")
        st.markdown("---")
        st.markdown(
            """
            <div style="text-align: center; padding: 10px; background-color: #f0f2f6; border-radius: 10px; margin-bottom: 20px;">
                <h3 style="color: #1f77b4; margin: 0;">Find products from Amazon, Flipkart, Myntra & More!</h3>
                <p style="margin: 5px 0 0 0; color: #666;">Just tell me what you're looking for and I'll find the best deals</p>
            </div>
            """, 
            unsafe_allow_html=True
        )
    
    def render_sidebar(self):
        """Render the sidebar with information and controls"""
        with st.sidebar:
            st.header("🎯 How to Use")
            st.markdown("""
            **Just type what you're looking for!**
            
            **Examples:**
            - "I need a smartphone under ₹20,000"
            - "Looking for running shoes for men"
            - "Show me laptops with good battery"
            - "Find wireless headphones"
            
            **Supported Platforms:**
            - 🟠 Amazon India
            - 🔵 Flipkart
            - 🟡 Myntra
            """)
            
            st.header("💡 Tips")
            st.markdown("""
            - Be specific about your needs
            - Mention budget if you have one
            - Include preferred features
            - Click on products to visit store
            
            **Note**: If scraping is blocked, demo mode will activate automatically.
            """)
            
            st.header("⚙️ Settings")
            
            # Demo mode toggle
            if 'demo_mode' not in st.session_state:
                st.session_state.demo_mode = False
                
            st.session_state.demo_mode = st.checkbox(
                "🎭 Demo Mode", 
                value=st.session_state.demo_mode,
                help="Skip scraping and show demo products"
            )
            
            st.header("🔄 Clear Chat")
            if st.button("Clear Conversation", type="secondary"):
                st.session_state.messages = []
                st.rerun()
    
    def render_chat_interface(self):
        """Render the chat messages"""
        # Display chat messages from history
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
                
                # Display products if available
                if message["role"] == "assistant" and "products" in message:
                    if message["products"]:
                        self.display_products(message["products"])
    
    def display_products(self, products: List[Dict]):
        """Display products in a grid layout"""
        if not products:
            return
            
        st.markdown("### 🛍️ Products Found:")
        
        # Create columns for grid layout with consistent spacing
        cols_per_row = 2
        rows = len(products) // cols_per_row + (1 if len(products) % cols_per_row > 0 else 0)
        
        # Add custom CSS for better grid layout
        st.markdown("""
        <style>
        .stColumn {
            padding: 0 10px;
        }
        .stColumn > div {
            height: 100%;
        }
        </style>
        """, unsafe_allow_html=True)
        
        for row in range(rows):
            cols = st.columns(cols_per_row, gap="medium")
            
            for col_idx in range(cols_per_row):
                product_idx = row * cols_per_row + col_idx
                
                if product_idx >= len(products):
                    break
                    
                product = products[product_idx]
                
                with cols[col_idx]:
                    self.render_product_card(product)
    
    def render_product_card(self, product: Dict):
        """Render a single product card using Streamlit native components"""
        platform = product.get('platform', 'Unknown')
        platform_color = self.platform_colors.get(platform, '#666666')
        
        # Create a container with consistent card styling
        with st.container():
            st.markdown("""
                <style>
                .product-card {
                    border: 1px solid #ddd;
                    border-radius: 15px;
                    padding: 20px;
                    margin: 15px 0;
                    background-color: #ffffff;
                    box-shadow: 0 4px 8px rgba(0,0,0,0.1);
                    height: 480px;
                    display: flex;
                    flex-direction: column;
                    justify-content: space-between;
                }
                .product-image {
                    width: 100%;
                    height: 200px;
                    object-fit: cover;
                    border-radius: 10px;
                    margin-bottom: 15px;
                }
                .image-placeholder {
                    width: 100%;
                    height: 200px;
                    background-color: #f0f0f0;
                    border-radius: 10px;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    margin-bottom: 15px;
                    font-size: 24px;
                    color: #888;
                }
                </style>
                <div class="product-card">
            """, unsafe_allow_html=True)
            # Platform badge
            st.markdown(
                f"""
                <div style="
                    background-color: {platform_color}; 
                    color: white; 
                    padding: 8px 12px; 
                    border-radius: 20px; 
                    font-size: 12px; 
                    font-weight: bold;
                    text-align: center;
                    margin-bottom: 10px;
                    display: inline-block;
                    width: 100%;
                    box-sizing: border-box;
                ">
                    {platform}
                </div>
                """, 
                unsafe_allow_html=True
            )
            
            # Product Image with fixed dimensions
            image_url = product.get('image')
            if image_url and image_url.startswith('http'):
                try:
                    st.markdown(
                        f'<img src="{image_url}" class="product-image" alt="Product Image">',
                        unsafe_allow_html=True
                    )
                except:
                    # If image fails to load, show placeholder
                    st.markdown('<div class="image-placeholder">📷</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="image-placeholder">📷</div>', unsafe_allow_html=True)
            
            # Product title with fixed height container
            title = product.get('title', 'No title available')
            # Clean up the title
            if title and title != 'No title':
                # Remove extra whitespace and format nicely
                title = ' '.join(title.split())
                if len(title) > 80:  # Shorter to fit better
                    title = title[:77] + "..."
            else:
                title = "Product Title Not Available"
            
            st.markdown(
                f"""
                <div style="
                    height: 60px; 
                    overflow: hidden; 
                    margin-bottom: 10px;
                    display: flex;
                    align-items: flex-start;
                ">
                    <strong style="
                        font-size: 16px; 
                        line-height: 1.3; 
                        color: #333;
                    ">{title}</strong>
                </div>
                """, 
                unsafe_allow_html=True
            )
            
            # Price with consistent formatting
            price = product.get('price', 'Price not available')
            if price and price != PRICE_NOT_AVAILABLE:
                # Clean price formatting
                if not price.startswith('₹') and not price.startswith('Rs') and not price.startswith('$'):
                    # Remove any existing currency symbols and clean
                    clean_price = ''.join(filter(lambda x: x.isdigit() or x == '.' or x == ',', str(price)))
                    if clean_price:
                        price = f"₹{clean_price}"
                price_display = f"<div style='color: #e74c3c; font-size: 20px; font-weight: bold; margin: 10px 0;'>{price}</div>"
            else:
                price_display = "<div style='color: #666; font-size: 16px; margin: 10px 0;'>Price not available</div>"
            
            st.markdown(price_display, unsafe_allow_html=True)
            
            # Rating with consistent styling
            rating = product.get('rating', 'No rating')
            if rating and rating != NO_RATING:
                rating_text = f"⭐ {rating}"
            else:
                rating_text = "⭐ Rating not available"
            
            st.markdown(
                f"<div style='color: #666; font-size: 14px; margin-bottom: 15px;'>{rating_text}</div>", 
                unsafe_allow_html=True
            )
            
            # Close the product card div
            st.markdown("</div>", unsafe_allow_html=True)
        
        # Visit store button with improved styling
        if product.get('link'):
            # Create unique key using hash of full link + title + platform
            unique_str = f"{product.get('link', '')}{product.get('title', '')}{platform}"
            unique_key = f"btn_{hashlib.md5(unique_str.encode()).hexdigest()[:10]}"
            
            # Custom button styling
            button_color = self.platform_colors.get(platform, '#007bff')
            
            # Create clickable link button
            st.markdown(
                f"""
                <a href="{product.get('link')}" target="_blank" style="text-decoration: none;">
                    <div style="
                        background-color: {button_color};
                        color: white;
                        padding: 12px 24px;
                        border-radius: 25px;
                        text-align: center;
                        font-weight: bold;
                        margin-top: 15px;
                        cursor: pointer;
                        transition: all 0.3s ease;
                        border: none;
                        display: block;
                        width: 100%;
                        box-sizing: border-box;
                    " onmouseover="this.style.opacity='0.8'" onmouseout="this.style.opacity='1'">
                        🛒 Visit {platform}
                    </div>
                </a>
                """, 
                unsafe_allow_html=True
            )
        
        st.markdown("---")
    
    def show_loading(self, message: str = "Searching for products..."):
        """Show loading spinner with message"""
        return st.spinner(message)
    
    def show_error(self, error_message: str):
        """Show error message"""
        st.error(f"❌ {error_message}")
    
    def show_success(self, success_message: str):
        """Show success message"""
        st.success(f"✅ {success_message}")
    
    def show_info(self, info_message: str):
        """Show info message"""
        st.info(f"ℹ️ {info_message}")
