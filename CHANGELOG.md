# Changelog

All notable changes to this project will be documented in this file.

## [1.0.0] - 2025-10-03

### Added
- Initial release of Portable MCP Web Scraper
- Three MCP tools: `preview_html_structure`, `scrape_web_content`, `scrape_documentation_site`
- Two-step workflow for token efficiency (90% reduction for large sites)
- Automated installation script
- Comprehensive test suite
- GitHub Actions CI/CD workflow
- Complete documentation and examples

### Features
- **Two-Step Workflow**: Get HTML structure preview first, then scrape with targeted filters
- **Token Efficient**: Minimal token usage for AI analysis and decision-making
- **Clean Output**: Automatically removes navigation, ads, and UI elements
- **Portable**: Drop anywhere and add to your MCP servers
- **Multiple Tools**: Single page, multi-page, and documentation site scraping
- **Intelligent Crawling**: Follows internal links for complete documentation extraction

### Technical Details
- Python 3.8+ support
- Selenium WebDriver with Chrome
- BeautifulSoup4 for HTML parsing
- HTML2Text for Markdown conversion
- FastMCP for MCP server implementation
- WebDriver Manager for automatic ChromeDriver management

### Files
- `portable_mcp_scraper.py` - Main MCP server
- `fastmcp.json` - FastMCP configuration
- `install.py` - Automated installation script
- `test_mcp_server.py` - Test script
- `requirements.txt` - Python dependencies
- `setup.py` - Package setup script
- `example_mcp_config.json` - Example MCP client configuration
- Complete documentation and examples
