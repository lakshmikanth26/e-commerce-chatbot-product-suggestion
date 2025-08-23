#!/usr/bin/env python3
"""
Quick test script for the Shopping Chatbot
"""

def test_imports():
    """Test that all imports work correctly"""
    try:
        from scrapers.product_scraper import ProductScraper
        from utils.chat_handler import ChatHandler
        from utils.ui_components import UIComponents
        print("✅ All imports successful!")
        return True
    except Exception as e:
        print(f"❌ Import error: {e}")
        return False

def test_product_scraper():
    """Test product scraper initialization"""
    try:
        scraper = ProductScraper()
        print("✅ ProductScraper initialized successfully!")
        return True
    except Exception as e:
        print(f"❌ ProductScraper error: {e}")
        return False

def test_chat_handler():
    """Test chat handler with demo data"""
    try:
        handler = ChatHandler()
        
        # Test demo products
        demo_products = handler._get_demo_products("smartphone")
        if demo_products:
            print(f"✅ Demo products generated: {len(demo_products)} items")
            print(f"   Sample product: {demo_products[0]['title']}")
            return True
        else:
            print("❌ No demo products generated")
            return False
    except Exception as e:
        print(f"❌ ChatHandler error: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Testing Shopping Chatbot Components")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_product_scraper,
        test_chat_handler
    ]
    
    passed = 0
    for test in tests:
        if test():
            passed += 1
        print()
    
    print(f"📊 Test Results: {passed}/{len(tests)} tests passed")
    
    if passed == len(tests):
        print("🎉 All tests passed! Your chatbot is ready to run.")
        print("🚀 Start with: streamlit run app.py")
    else:
        print("⚠️ Some tests failed. Check the errors above.")

if __name__ == "__main__":
    main()
