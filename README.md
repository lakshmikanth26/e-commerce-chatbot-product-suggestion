# 🛒 E-commerce Shopping Chatbot

A Python-based intelligent shopping assistant that helps users find products across multiple e-commerce platforms including Amazon, Flipkart, and Myntra. The chatbot provides a conversational interface where users can describe their product needs and get curated results with direct links to purchase.

## ✨ Features

- **Multi-Platform Search**: Searches across Amazon India, Flipkart, and Myntra simultaneously
- **Intelligent Query Processing**: Understands natural language product requests
- **Interactive Web Interface**: Beautiful Streamlit-based chat interface
- **Product Cards**: Visual product display with prices, ratings, and direct store links
- **Real-time Results**: Live web scraping for up-to-date product information
- **Smart Filtering**: Extracts relevant product information from user queries
- **Rate Limited**: Respectful scraping with built-in delays

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd e-commerce-chatbot-product-suggestion
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser:**
   The application will automatically open at `http://localhost:8501`

## 💬 How to Use

### Example Queries

The chatbot understands natural language queries. Here are some examples:

- "I need a smartphone under ₹20,000"
- "Looking for running shoes for men"
- "Show me laptops with good battery life"
- "Find wireless headphones with noise cancellation"
- "I want a dress for party wear"
- "Search for gaming mouse under 2000"

### Query Tips

- **Be Specific**: Mention budget, brand preferences, or specific features
- **Include Category**: Specify product category (phone, laptop, shoes, etc.)
- **Budget Range**: Mention your price range for better filtering
- **Features**: Include important features you're looking for

## 🏗️ Project Structure

```
e-commerce-chatbot-product-suggestion/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── scrapers/                       # Web scraping modules
│   ├── __init__.py
│   └── product_scraper.py          # Main scraper class
├── utils/                          # Utility modules
│   ├── __init__.py
│   ├── chat_handler.py             # Chat processing logic
│   └── ui_components.py            # Streamlit UI components
└── README.md                       # This file
```

## 🛠️ Technical Details

### Architecture

- **Frontend**: Streamlit for web interface
- **Backend**: Python with requests and BeautifulSoup for web scraping
- **Data Processing**: Natural language processing for query understanding
- **Rate Limiting**: Built-in delays to respect website terms

### Supported Platforms

1. **Amazon India** (`amazon.in`)
   - Product titles, prices, ratings, images
   - Direct product page links

2. **Flipkart** (`flipkart.com`)
   - Product information with ratings
   - Store page redirection

3. **Myntra** (`myntra.com`)
   - Fashion and lifestyle products
   - Brand and product details

### Key Components

#### ProductScraper (`scrapers/product_scraper.py`)
- Handles web scraping for all platforms
- Implements rate limiting and error handling
- Returns structured product data

#### ChatHandler (`utils/chat_handler.py`)
- Processes user input and extracts search queries
- Determines which platforms to search
- Generates appropriate responses

#### UIComponents (`utils/ui_components.py`)
- Streamlit UI components
- Product card rendering
- Chat interface management

## 🎨 User Interface

### Main Features

- **Chat Interface**: Conversational UI for natural interactions
- **Product Grid**: Visual display of search results
- **Platform Tags**: Color-coded platform identification
- **Direct Links**: Click-to-visit functionality for each product
- **Sidebar Help**: Usage instructions and tips
- **Responsive Design**: Works on desktop and mobile devices

### Product Cards Include:

- Product title and description
- Current price information
- Customer ratings (when available)
- Platform identification
- Direct "Visit Store" buttons

## ⚙️ Configuration

### Customization Options

You can customize the chatbot by modifying:

1. **Supported Platforms**: Add new platforms in `product_scraper.py`
2. **UI Theme**: Modify colors and styling in `ui_components.py`
3. **Response Templates**: Update chat responses in `chat_handler.py`
4. **Search Limits**: Adjust result counts per platform

### Adding New Platforms

To add support for a new e-commerce platform:

1. Create a new method in `ProductScraper` class (e.g., `_search_newplatform()`)
2. Add platform name to the default platforms list
3. Update UI colors in `UIComponents` if desired

## 🔧 Troubleshooting

### Common Issues

1. **No Results Found**:
   - Check your internet connection
   - Try different search keywords
   - Verify the platforms are accessible

2. **Slow Response Times**:
   - Normal due to real-time web scraping
   - Rate limiting ensures respectful scraping

3. **Links Not Working**:
   - Some platforms may block direct links
   - Try copying and pasting the URL manually

### Error Handling

The application includes comprehensive error handling:
- Network timeouts
- Invalid HTML structure changes
- Missing product information
- Rate limiting responses

## 📝 Usage Examples

### Basic Search
```
User: "I need a laptop"
Bot: Searches all platforms and displays laptop options
```

### Specific Search
```
User: "Show me Samsung smartphones under 25000 from Amazon"
Bot: Searches only Amazon for Samsung phones in specified budget
```

### Category Search
```
User: "Looking for running shoes for women"
Bot: Finds athletic footwear across all platforms
```

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Add New Platforms**: Implement scrapers for additional e-commerce sites
2. **Improve UI**: Enhance the user interface and user experience
3. **Better NLP**: Improve natural language processing for queries
4. **Performance**: Optimize scraping performance and response times
5. **Features**: Add filtering, sorting, or comparison features

## ⚠️ Important Notes

### Legal Compliance
- This tool is for educational and personal use
- Respects robots.txt and implements rate limiting
- Does not store or cache scraped data
- Users should comply with platform terms of service

### Limitations
- Dependent on website structure (may break if sites change)
- Rate limited to prevent server overload
- Results limited to prevent overwhelming display
- No real-time price tracking or inventory status

## 📄 License

This project is for educational purposes. Please ensure compliance with the terms of service of the e-commerce platforms you're scraping.

## 🆘 Support

If you encounter any issues or have questions:

1. Check the troubleshooting section above
2. Ensure all dependencies are installed correctly
3. Verify your Python version meets requirements
4. Check internet connectivity

---

**Happy Shopping! 🛍️**

*Built with ❤️ using Python, Streamlit, and BeautifulSoup*