# 🚀 MCP Web Scraper - Quick Reference

## 🛠️ Available Tools

### 1. `preview_html_structure`
**Purpose:** Analyze page structure before scraping
```python
preview_html_structure(url, max_elements=50)
```

### 2. `scrape_web_content`
**Purpose:** Scrape single page with filters
```python
scrape_web_content(url, include_tags=[], exclude_tags=[], save_to_file=False, output_dir="./scraped_content")
```

### 3. `scrape_documentation_site`
**Purpose:** Scrape entire documentation sites
```python
scrape_documentation_site(base_url, max_pages=10, include_tags=[], exclude_tags=[], save_to_files=True, output_dir="./documentation")
```

## 🎯 Common Filter Presets

### Documentation Focus
```python
include_tags = ['h1', 'h2', 'h3', 'p', 'code', 'pre', 'ul', 'ol', 'li']
exclude_tags = ['nav', 'footer', 'aside', 'script', 'style']
```

### Article Focus
```python
include_tags = ['h1', 'h2', 'h3', 'p', 'blockquote', 'ul', 'ol', 'li']
exclude_tags = ['nav', 'footer', 'aside', 'script', 'style']
```

### Clean Content
```python
include_tags = ['h1', 'h2', 'h3', 'p', 'div']
exclude_tags = ['nav', 'footer', 'aside', 'script', 'style', 'button', 'form']
```

## 💡 Quick Workflows

### Two-Step (Most Efficient)
1. `preview_html_structure("https://site.com")`
2. `scrape_web_content("https://site.com", include_tags=[...], exclude_tags=[...])`

### Documentation Extraction
1. `preview_html_structure("https://docs.com")`
2. `scrape_documentation_site("https://docs.com", max_pages=20)`

### Single Page Analysis
1. `preview_html_structure("https://article.com")`
2. `scrape_web_content("https://article.com", include_tags=['h1', 'h2', 'p'])`

## 🔧 Common Parameters

### `max_elements` (preview_html_structure)
- **Default:** 50
- **Range:** 10-200
- **Tip:** Use 20-50 for most pages

### `max_pages` (scrape_documentation_site)
- **Default:** 10
- **Range:** 1-100
- **Tip:** Start with 5 for testing

### `include_tags` / `exclude_tags`
- **Default:** Comprehensive lists provided
- **Tip:** Always exclude ['nav', 'footer', 'aside', 'script', 'style']

## 🚨 Troubleshooting

- **Empty content:** Page may require JavaScript
- **Too much content:** Use more restrictive `exclude_tags`
- **Missing content:** Use less restrictive `include_tags`
- **Slow performance:** Reduce `max_pages` or `max_elements`

## 📚 Full Documentation

See `USAGE_GUIDE.md` for complete examples and detailed parameter descriptions.

---

**Ready to scrape!** 🎉
