"""
E-commerce Shopping Chatbot
A chatbot that helps users find products across multiple platforms
"""

import streamlit as st
import time
from typing import List, Dict
from scrapers.product_scraper import ProductScraper
from utils.chat_handler import ChatHandler
from utils.ui_components import UIComponents

def initialize_session_state():
    """Initialize session state variables"""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "product_scraper" not in st.session_state:
        st.session_state.product_scraper = ProductScraper()
    if "chat_handler" not in st.session_state:
        st.session_state.chat_handler = ChatHandler()

def main():
    """Main application function"""
    st.set_page_config(
        page_title="Shopping Assistant Chatbot",
        page_icon="🛒",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    initialize_session_state()
    
    # UI Components
    ui = UIComponents()
    
    # Header
    ui.render_header()
    
    # Sidebar
    ui.render_sidebar()
    
    # Main chat interface
    ui.render_chat_interface()
    
    # Chat input
    if prompt := st.chat_input("What product are you looking for?"):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Process user request and get products
        with st.chat_message("assistant"):
            with st.spinner("Searching for products..."):
                response = st.session_state.chat_handler.process_user_input(prompt)
                st.markdown(response["message"])
                
                if response["products"]:
                    ui.display_products(response["products"])
        
        # Add assistant response to chat history
        st.session_state.messages.append({
            "role": "assistant", 
            "content": response["message"],
            "products": response.get("products", [])
        })

if __name__ == "__main__":
    main()
