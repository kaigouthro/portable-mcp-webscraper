# 🚀 Portable MCP Web Scraper Package

## 📦 What's Included

This package contains everything you need to add web scraping capabilities to your MCP servers:

### Core Files
- **`portable_mcp_scraper.py`** - The main MCP server (drop this anywhere)
- **`fastmcp.json`** - FastMCP configuration
- **`mcp_config.json`** - Ready-to-use MCP client configuration

### Documentation & Setup
- **`README.md`** - Complete documentation
- **`install.py`** - Automated installation script
- **`test_mcp_server.py`** - Test script to verify everything works

### Dependencies
- **`requirements.txt`** - Python package dependencies
- **`pyproject.toml`** - Project configuration

## 🚀 Quick Start

### Option 1: Automated Installation
```bash
python install.py
```

### Option 2: Manual Setup
1. **Install dependencies:**
   ```bash
   pip install selenium beautifulsoup4 html2text webdriver-manager fastmcp lxml
   ```

2. **Copy to your MCP servers directory:**
   ```bash
   cp portable_mcp_scraper.py /path/to/your/mcp/servers/
   ```

3. **Add to your MCP configuration** (e.g., `~/.cursor/mcp.json`):
   ```json
   {
     "mcpServers": {
       "web-scraper": {
         "command": "python",
         "args": ["/path/to/your/mcp/servers/portable_mcp_scraper.py"]
       }
     }
   }
   ```

4. **Restart your MCP client**

## 🛠️ Available Tools

### 1. `preview_html_structure`
Get a clean HTML structure preview for AI analysis.

**Use Case:** Analyze page structure before scraping
**Token Efficiency:** ~500-1000 tokens vs full content

### 2. `scrape_web_content`
Scrape single page with custom filtering.

**Use Case:** Extract clean content from specific pages
**Features:** Custom include/exclude filters, file saving

### 3. `scrape_documentation_site`
Scrape entire documentation sites with intelligent crawling.

**Use Case:** Extract complete documentation
**Features:** Multi-page crawling, automatic link following

## 💡 Two-Step Workflow Benefits

1. **Step 1:** Get HTML structure preview (~500-1000 tokens)
2. **Step 2:** Scrape with AI-determined filters (clean, focused content)

**Efficiency Gains:**
- For 100-page documentation: ~90% token reduction
- AI only analyzes structure, not full content
- Clean, focused output without manual filtering
- Massive cost savings for large documentation sites

## 🧪 Testing

Run the test script to verify everything works:
```bash
python test_mcp_server.py
```

## 📋 Example Usage

### Basic Single Page Scraping
```python
# Get structure preview first
preview = preview_html_structure("https://cursor.com/docs")

# Then scrape with filters
content = scrape_web_content(
    url="https://cursor.com/docs",
    include_tags=["h1", "h2", "h3", "p", "div"],
    exclude_tags=["nav", "footer", "aside"],
    save_to_file=True
)
```

### Documentation Site Scraping
```python
# Scrape entire documentation site
summary = scrape_documentation_site(
    base_url="https://cursor.com/docs",
    max_pages=20,
    save_to_files=True,
    output_dir="./cursor_docs"
)
```

## 🔧 Requirements

- Python 3.8+
- Google Chrome browser
- ChromeDriver (automatically managed)

## 🎯 Perfect For

- **AI Agents** that need to scrape documentation on-demand
- **Documentation Analysis** with minimal token usage
- **Content Extraction** from complex websites
- **Multi-page Scraping** with intelligent crawling
- **Cost-Effective** web scraping for AI workflows

## 📞 Support

If you encounter any issues:
1. Check that Google Chrome is installed
2. Verify all dependencies are installed
3. Run the test script to diagnose problems
4. Check the README.md for detailed troubleshooting

---

**Ready to drop and use!** 🎉
