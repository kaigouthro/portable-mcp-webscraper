#!/usr/bin/env python3
"""
Portable MCP Web Scraper Server
A drop-in MCP server for web scraping with two-step workflow efficiency
"""

import os
import sys
import json
import re
import time
from pathlib import Path
from typing import Dict, List, Optional, Any
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup, Tag
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import html2text

from fastmcp import FastMCP, Context
from mcp.types import TextContent, BlobResourceContents, CallToolResult

class WebScraper:
    """Portable web scraper with two-step workflow"""
    
    def __init__(self):
        self.converter = html2text.HTML2Text()
        self.converter.ignore_links = False
        self.converter.ignore_images = False
        self.converter.bypass_tables = False
        self.converter.body_width = 0
    
    def _initialize_driver(self) -> Optional[webdriver.Chrome]:
        """Initialize Chrome WebDriver"""
        options = webdriver.ChromeOptions()
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-extensions")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        try:
            service = Service(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=options)
            driver.implicitly_wait(5)
            driver.set_page_load_timeout(15)
            return driver
        except (WebDriverException, ValueError) as e:
            raise RuntimeError(f"Error initializing WebDriver: {e}") from e
    
    def get_html_structure_preview(self, url: str, max_elements: int = 50) -> str:
        """Get HTML structure preview for AI analysis"""
        driver = self._initialize_driver()
        
        try:
            driver.get(url)
            time.sleep(3)  # Wait for content to load
            
            html_content = driver.page_source
            soup = BeautifulSoup(html_content, "lxml")
            
            # Find main content
            main_content = soup.find('main') or soup.find('article') or soup.find('div', class_=re.compile(r'content|main|docs|prose'))
            
            if not main_content:
                main_content = soup.find('body')
            
            if not main_content:
                return "Error: Could not find main content area"
            
            # Extract key elements
            preview_lines = []
            element_count = 0
            
            for element in main_content.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'div', 'section', 'article', 'main']):
                if element_count >= max_elements:
                    break
                    
                if element.name in ['script', 'style']:
                    continue
                
                # Get attributes
                attrs = []
                if element.attrs:
                    for key, value in element.attrs.items():
                        if isinstance(value, list):
                            value = ' '.join(value)
                        if key in ['class', 'id', 'href', 'src'] and value:
                            attrs.append(f'{key}="{value}"')
                
                # Get text content (first 50 chars)
                text_content = element.get_text(strip=True)
                if text_content:
                    text_content = text_content[:50].replace('\n', ' ')
                    if len(text_content) == 50:
                        text_content += "..."
                else:
                    text_content = ""
                
                # Format
                attrs_str = f" ({', '.join(attrs)})" if attrs else ""
                text_str = f" - {text_content}" if text_content else ""
                
                preview_lines.append(f"<{element.name}>{attrs_str}{text_str}")
                element_count += 1
            
            return "\n".join(preview_lines)
            
        except Exception as e:
            return f"Error generating preview: {e}"
        finally:
            driver.quit()
    
    def scrape_with_filters(self, url: str, include_filters: List[str] = None, exclude_filters: List[str] = None) -> str:
        """Scrape content with custom filters"""
        driver = self._initialize_driver()
        
        try:
            driver.get(url)
            time.sleep(3)
            
            html_content = driver.page_source
            soup = BeautifulSoup(html_content, "lxml")
            
            # Find main content
            main_content = soup.find('main') or soup.find('article') or soup.find('div', class_=re.compile(r'content|main|docs|prose'))
            
            if not main_content:
                main_content = soup.find('body')
            
            if not main_content:
                return None
            
            # Apply include filters
            if include_filters:
                filtered_elements = []
                for filter_tag in include_filters:
                    elements = main_content.find_all(filter_tag)
                    filtered_elements.extend(elements)
                
                # Create new soup with only filtered elements
                new_soup = BeautifulSoup("", "lxml")
                for element in filtered_elements:
                    new_soup.append(element)
                main_content = new_soup
            
            # Apply exclude filters
            if exclude_filters:
                for filter_tag in exclude_filters:
                    for element in main_content.find_all(filter_tag):
                        element.decompose()
            
            # Remove common unwanted elements
            for element in main_content.find_all(['script', 'style', 'nav', 'header', 'footer', 'aside', 'button', 'form', 'input']):
                element.decompose()
            
            # Remove elements with common ad/UI classes
            for element in main_content.find_all('div', class_=re.compile(r'ad|banner|popup|modal|overlay|search|menu|dropdown|toolbar')):
                element.decompose()
            
            # Convert to markdown
            markdown_content = self.converter.handle(str(main_content))
            
            return markdown_content
            
        except Exception as e:
            print(f"Error: {e}")
            return None
        finally:
            driver.quit()

# Initialize the scraper
scraper = WebScraper()

# Create MCP server
mcp_server = FastMCP("web-scraper")

@mcp_server.tool()
def preview_html_structure(url: str, max_elements: int = 50) -> str:
    """
    Get a clean HTML structure preview of a webpage for AI analysis.
    
    This tool provides a minimal, token-efficient preview of the HTML structure
    that an AI can use to determine what content to scrape. Use this FIRST before
    scraping to analyze the page structure and determine appropriate filters.
    
    PARAMETERS:
        url (str, required): The URL to analyze
            Examples: "https://cursor.com/docs", "https://react.dev/learn"
        
        max_elements (int, optional): Maximum number of elements to include in preview
            Default: 50
            Range: 10-200 (recommended: 20-50 for most pages)
            Higher values = more detail but more tokens
    
    USAGE EXAMPLES:
        1. Basic analysis: preview_html_structure("https://example.com")
        2. Detailed analysis: preview_html_structure("https://docs.example.com", 100)
        3. Quick overview: preview_html_structure("https://site.com", 20)
    
    WORKFLOW:
        Step 1: Use this tool to analyze page structure
        Step 2: Review the output to identify relevant tags
        Step 3: Use scrape_web_content with appropriate filters
    
    RETURNS:
        A structured preview showing HTML elements, attributes, and minimal text content
        Format: <tagname> (attributes) - text content preview
    """
    try:
        preview = scraper.get_html_structure_preview(url, max_elements)
        return preview
    except Exception as e:
        return f"Error generating HTML preview: {e}"

@mcp_server.tool()
def scrape_web_content(
    url: str, 
    include_tags: List[str] = None, 
    exclude_tags: List[str] = None,
    save_to_file: bool = False,
    output_dir: str = "./scraped_content"
) -> str:
    """
    Scrape web content with custom filtering for clean, focused output.
    
    This tool scrapes a webpage and returns clean Markdown content,
    optionally filtered by specific HTML tags. Use AFTER preview_html_structure
    to get clean, focused content based on the page analysis.
    
    PARAMETERS:
        url (str, required): The URL to scrape
            Examples: "https://cursor.com/docs", "https://react.dev/learn"
        
        include_tags (List[str], optional): HTML tags to include in the output
            Default: ['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'div', 'section', 'article', 'main', 'ul', 'ol', 'li', 'table', 'code', 'pre', 'a', 'img']
            Common values: ['h1', 'h2', 'h3', 'p', 'div', 'section', 'article', 'main', 'ul', 'ol', 'li', 'table', 'code', 'pre', 'a', 'img', 'span', 'strong', 'em']
            Examples: ['h1', 'h2', 'h3', 'p'] for just headings and paragraphs
        
        exclude_tags (List[str], optional): HTML tags to exclude from the output
            Default: ['script', 'style', 'nav', 'header', 'footer', 'aside', 'button', 'form', 'input']
            Common values: ['script', 'style', 'nav', 'header', 'footer', 'aside', 'button', 'form', 'input', 'ad', 'banner', 'popup', 'modal', 'overlay']
            Examples: ['nav', 'footer', 'aside', 'script', 'style'] to remove navigation and scripts
        
        save_to_file (bool, optional): Whether to save the content to a file
            Default: False
            True: Saves content to a .md file in the output directory
            False: Returns content as string only
        
        output_dir (str, optional): Directory to save files when save_to_file is True
            Default: "./scraped_content"
            Examples: "./docs", "./output", "./scraped_content"
    
    USAGE EXAMPLES:
        1. Basic scraping: scrape_web_content("https://example.com")
        2. Filtered content: scrape_web_content("https://docs.com", include_tags=['h1', 'h2', 'p'], exclude_tags=['nav', 'footer'])
        3. Save to file: scrape_web_content("https://site.com", save_to_file=True, output_dir="./docs")
        4. Documentation only: scrape_web_content("https://docs.com", include_tags=['h1', 'h2', 'h3', 'p', 'code', 'pre'], exclude_tags=['nav', 'footer', 'aside', 'script', 'style'])
    
    FILTERING TIPS:
        - Use preview_html_structure first to see what tags are available
        - For documentation: include ['h1', 'h2', 'h3', 'p', 'code', 'pre', 'ul', 'ol', 'li']
        - For articles: include ['h1', 'h2', 'h3', 'p', 'blockquote', 'ul', 'ol', 'li']
        - Always exclude ['script', 'style', 'nav', 'footer', 'aside'] for clean content
    
    RETURNS:
        Clean Markdown content of the scraped webpage, optionally saved to file
    """
    try:
        # Default filters for documentation
        if not include_tags:
            include_tags = ['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'div', 'section', 'article', 'main', 'ul', 'ol', 'li', 'table', 'code', 'pre', 'a', 'img']
        
        if not exclude_tags:
            exclude_tags = ['script', 'style', 'nav', 'header', 'footer', 'aside', 'button', 'form', 'input']
        
        content = scraper.scrape_with_filters(url, include_filters=include_tags, exclude_filters=exclude_tags)
        
        if not content:
            return "Error: Could not scrape content from the URL"
        
        # Save to file if requested
        if save_to_file:
            output_path = Path(output_dir)
            output_path.mkdir(exist_ok=True)
            
            # Create filename from URL
            parsed_url = urlparse(url)
            filename = f"{parsed_url.netloc}_{parsed_url.path.replace('/', '_').replace('.', '_')}.md"
            if filename.endswith('_.md'):
                filename = filename[:-4] + '.md'
            
            file_path = output_path / filename
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(f"# Scraped Content\n\n")
                f.write(f"Source: {url}\n")
                f.write(f"Scraped: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                f.write("---\n\n")
                f.write(content)
            
            return f"Content scraped successfully and saved to: {file_path}\n\n{content}"
        
        return content
        
    except Exception as e:
        return f"Error scraping content: {e}"

@mcp_server.tool()
def scrape_documentation_site(
    base_url: str,
    max_pages: int = 10,
    include_tags: List[str] = None,
    exclude_tags: List[str] = None,
    save_to_files: bool = True,
    output_dir: str = "./documentation"
) -> str:
    """
    Scrape an entire documentation site with intelligent crawling.
    
    This tool crawls a documentation site, following internal links,
    and scrapes clean content from multiple pages. Perfect for extracting
    complete documentation sets with minimal effort.
    
    PARAMETERS:
        base_url (str, required): The base URL of the documentation site
            Examples: "https://cursor.com/docs", "https://react.dev/learn", "https://docs.python.org"
        
        max_pages (int, optional): Maximum number of pages to scrape
            Default: 10
            Range: 1-100 (recommended: 5-20 for most sites)
            Higher values = more content but longer processing time
        
        include_tags (List[str], optional): HTML tags to include in the output
            Default: ['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'div', 'section', 'article', 'main', 'ul', 'ol', 'li', 'table', 'code', 'pre', 'a', 'img']
            Common values: ['h1', 'h2', 'h3', 'p', 'div', 'section', 'article', 'main', 'ul', 'ol', 'li', 'table', 'code', 'pre', 'a', 'img', 'span', 'strong', 'em']
            Examples: ['h1', 'h2', 'h3', 'p', 'code', 'pre'] for documentation focus
        
        exclude_tags (List[str], optional): HTML tags to exclude from the output
            Default: ['script', 'style', 'nav', 'header', 'footer', 'aside', 'button', 'form', 'input']
            Common values: ['script', 'style', 'nav', 'header', 'footer', 'aside', 'button', 'form', 'input', 'ad', 'banner', 'popup', 'modal', 'overlay']
            Examples: ['nav', 'footer', 'aside', 'script', 'style', 'button'] for clean content
        
        save_to_files (bool, optional): Whether to save each page to a separate file
            Default: True
            True: Saves each page as a separate .md file
            False: Returns all content as a single string
        
        output_dir (str, optional): Directory to save files when save_to_files is True
            Default: "./documentation"
            Examples: "./docs", "./output", "./scraped_docs"
    
    USAGE EXAMPLES:
        1. Basic site scraping: scrape_documentation_site("https://docs.example.com")
        2. Limited pages: scrape_documentation_site("https://docs.com", max_pages=5)
        3. Custom filters: scrape_documentation_site("https://docs.com", include_tags=['h1', 'h2', 'p'], exclude_tags=['nav', 'footer'])
        4. Save to specific directory: scrape_documentation_site("https://docs.com", save_to_files=True, output_dir="./my_docs")
        5. Documentation focus: scrape_documentation_site("https://docs.com", include_tags=['h1', 'h2', 'h3', 'p', 'code', 'pre'], exclude_tags=['nav', 'footer', 'aside', 'script', 'style'])
    
    WORKFLOW RECOMMENDATION:
        Step 1: Use preview_html_structure on the main page to understand structure
        Step 2: Use scrape_documentation_site with appropriate filters
        Step 3: Review the output and adjust filters if needed
    
    FILTERING TIPS:
        - For documentation: include ['h1', 'h2', 'h3', 'p', 'code', 'pre', 'ul', 'ol', 'li']
        - For articles: include ['h1', 'h2', 'h3', 'p', 'blockquote', 'ul', 'ol', 'li']
        - Always exclude ['script', 'style', 'nav', 'footer', 'aside'] for clean content
        - Start with max_pages=5 to test, then increase if needed
    
    RETURNS:
        Summary of scraped content with file paths and page information
        Format: "Scraped X pages. Files saved to: [list of files]"
    """
    try:
        driver = scraper._initialize_driver()
        scraped_pages = []
        
        try:
            # Start with the base URL
            urls_to_scrape = [base_url]
            scraped_urls = set()
            
            while urls_to_scrape and len(scraped_pages) < max_pages:
                current_url = urls_to_scrape.pop(0)
                
                if current_url in scraped_urls:
                    continue
                
                scraped_urls.add(current_url)
                
                # Scrape the current page
                content = scraper.scrape_with_filters(current_url, include_filters=include_tags, exclude_filters=exclude_tags)
                
                if content and len(content.strip()) > 50:
                    page_info = {
                        'url': current_url,
                        'content_length': len(content),
                        'title': 'Unknown'
                    }
                    
                    # Try to extract title
                    try:
                        driver.get(current_url)
                        time.sleep(2)
                        page_info['title'] = driver.title or 'Untitled'
                    except:
                        pass
                    
                    # Save to file if requested
                    if save_to_files:
                        output_path = Path(output_dir)
                        output_path.mkdir(exist_ok=True)
                        
                        # Create filename from URL
                        parsed_url = urlparse(current_url)
                        filename = f"page_{len(scraped_pages) + 1:02d}_{parsed_url.path.replace('/', '_').replace('.', '_')}.md"
                        if filename.endswith('_.md'):
                            filename = filename[:-4] + '.md'
                        
                        file_path = output_path / filename
                        
                        with open(file_path, 'w', encoding='utf-8') as f:
                            f.write(f"# {page_info['title']}\n\n")
                            f.write(f"Source: {current_url}\n")
                            f.write(f"Scraped: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                            f.write("---\n\n")
                            f.write(content)
                        
                        page_info['file_path'] = str(file_path)
                    
                    scraped_pages.append(page_info)
                    
                    # Find more links to scrape (if we haven't hit the limit)
                    if len(scraped_pages) < max_pages:
                        try:
                            driver.get(current_url)
                            time.sleep(2)
                            
                            # Find internal links
                            links = driver.find_elements("tag name", "a")
                            for link in links:
                                try:
                                    href = link.get_attribute("href")
                                    if href and base_url in href and href not in scraped_urls:
                                        urls_to_scrape.append(href)
                                        if len(urls_to_scrape) >= max_pages:
                                            break
                                except:
                                    continue
                        except:
                            pass
                
                time.sleep(1)  # Be respectful to the server
        
        finally:
            driver.quit()
        
        # Generate summary
        summary_lines = [
            f"# Documentation Scraping Summary",
            f"",
            f"**Base URL:** {base_url}",
            f"**Pages Scraped:** {len(scraped_pages)}",
            f"**Total Content:** {sum(page['content_length'] for page in scraped_pages):,} characters",
            f"",
            f"## Scraped Pages:",
            f""
        ]
        
        for i, page in enumerate(scraped_pages, 1):
            summary_lines.append(f"### {i}. {page['title']}")
            summary_lines.append(f"- **URL:** {page['url']}")
            summary_lines.append(f"- **Content Length:** {page['content_length']:,} characters")
            if 'file_path' in page:
                summary_lines.append(f"- **Saved to:** {page['file_path']}")
            summary_lines.append("")
        
        return "\n".join(summary_lines)
        
    except Exception as e:
        return f"Error scraping documentation site: {e}"

if __name__ == "__main__":
    # Run the MCP server
    mcp_server.run()
