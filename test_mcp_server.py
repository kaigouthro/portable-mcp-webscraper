#!/usr/bin/env python3
"""
Test script for the portable MCP web scraper server
"""

import sys
import os
from pathlib import Path

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from portable_mcp_scraper import scraper

def test_html_preview():
    """Test the HTML structure preview functionality"""
    print("🔍 Testing HTML Structure Preview")
    print("=" * 50)
    
    url = "https://cursor.com/docs"
    preview = scraper.get_html_structure_preview(url)
    
    print(f"✅ Preview generated successfully!")
    print(f"📊 Preview length: {len(preview)} characters")
    print("\n📝 HTML Structure Preview:")
    print("-" * 30)
    print(preview)
    print("-" * 30)
    
    return preview

def test_content_scraping():
    """Test the content scraping functionality"""
    print("\n🎯 Testing Content Scraping")
    print("=" * 50)
    
    url = "https://cursor.com/docs"
    content = scraper.scrape_with_filters(
        url,
        include_filters=['h1', 'h2', 'h3', 'p', 'div', 'section', 'article'],
        exclude_filters=['script', 'style', 'nav', 'header', 'footer', 'aside', 'button']
    )
    
    if content:
        print(f"✅ Content scraped successfully!")
        print(f"📊 Content length: {len(content)} characters")
        print("\n📝 Scraped Content:")
        print("-" * 30)
        print(content[:500] + "..." if len(content) > 500 else content)
        print("-" * 30)
        
        # Save to file
        output_dir = Path("./test_output")
        output_dir.mkdir(exist_ok=True)
        
        with open(output_dir / "test_scraped_content.md", 'w', encoding='utf-8') as f:
            f.write(f"# Test Scraped Content\n\n")
            f.write(f"Source: {url}\n\n")
            f.write("---\n\n")
            f.write(content)
        
        print(f"💾 Content saved to: {output_dir / 'test_scraped_content.md'}")
        return True
    else:
        print("❌ Content scraping failed")
        return False

def test_mcp_tools():
    """Test the MCP tool functions directly"""
    print("\n🛠️ Testing MCP Tool Functions")
    print("=" * 50)
    
    # Test the underlying scraper methods directly
    print("Testing scraper methods...")
    
    # Test preview method
    preview = scraper.get_html_structure_preview("https://cursor.com/docs", max_elements=30)
    if preview and "Error" not in preview:
        print(f"✅ Preview method works! Length: {len(preview)} characters")
    else:
        print(f"❌ Preview method failed: {preview}")
        return False
    
    # Test scraping method
    content = scraper.scrape_with_filters(
        url="https://cursor.com/docs",
        include_filters=['h1', 'h2', 'h3', 'p'],
        exclude_filters=['script', 'style', 'nav']
    )
    
    if content and "Error" not in content:
        print(f"✅ Scraping method works! Content length: {len(content)} characters")
        return True
    else:
        print(f"❌ Scraping method failed: {content}")
        return False

if __name__ == "__main__":
    print("🧪 Testing Portable MCP Web Scraper")
    print("=" * 60)
    
    # Test 1: Direct scraper methods
    preview = test_html_preview()
    scraping_success = test_content_scraping()
    
    # Test 2: MCP tool functions
    mcp_success = test_mcp_tools()
    
    print("\n" + "=" * 60)
    print("📊 Test Results Summary:")
    print(f"HTML Preview: {'✅ PASS' if preview and len(preview) > 100 else '❌ FAIL'}")
    print(f"Content Scraping: {'✅ PASS' if scraping_success else '❌ FAIL'}")
    print(f"MCP Tools: {'✅ PASS' if mcp_success else '❌ FAIL'}")
    
    if preview and scraping_success and mcp_success:
        print("\n🎉 All tests passed! The MCP server is ready to use.")
        print("\n📋 Next Steps:")
        print("1. Copy portable_mcp_scraper.py to your MCP servers directory")
        print("2. Add it to your MCP configuration")
        print("3. Restart your MCP client")
        print("4. Use the web scraping tools in your AI conversations!")
    else:
        print("\n💥 Some tests failed. Check the error messages above.")
