# 📚 MCP Web Scraper Usage Guide

## 🚀 Quick Start

The MCP Web Scraper provides three powerful tools for efficient web scraping. Use them in this recommended order:

1. **`preview_html_structure`** - Analyze page structure first
2. **`scrape_web_content`** - Scrape single pages with filters
3. **`scrape_documentation_site`** - Scrape entire documentation sites

## 🛠️ Tool 1: preview_html_structure

**Purpose:** Get a clean HTML structure preview for AI analysis

### Parameters
- **`url`** (required): The URL to analyze
- **`max_elements`** (optional): Maximum elements to include (default: 50, range: 10-200)

### Usage Examples
```python
# Basic analysis
preview_html_structure("https://cursor.com/docs")

# Detailed analysis
preview_html_structure("https://docs.example.com", 100)

# Quick overview
preview_html_structure("https://site.com", 20)
```

### Output Format
```
<div> (class="container") - Main content area
<h1> (class="title") - Page Title
<p> (class="description") - Page description text...
```

## 🛠️ Tool 2: scrape_web_content

**Purpose:** Scrape single pages with custom filtering

### Parameters
- **`url`** (required): The URL to scrape
- **`include_tags`** (optional): HTML tags to include (default: comprehensive list)
- **`exclude_tags`** (optional): HTML tags to exclude (default: navigation/UI elements)
- **`save_to_file`** (optional): Save content to file (default: false)
- **`output_dir`** (optional): Directory to save files (default: "./scraped_content")

### Common Tag Filters

#### For Documentation
```python
include_tags = ['h1', 'h2', 'h3', 'p', 'code', 'pre', 'ul', 'ol', 'li']
exclude_tags = ['nav', 'footer', 'aside', 'script', 'style']
```

#### For Articles
```python
include_tags = ['h1', 'h2', 'h3', 'p', 'blockquote', 'ul', 'ol', 'li']
exclude_tags = ['nav', 'footer', 'aside', 'script', 'style']
```

#### For Clean Content
```python
include_tags = ['h1', 'h2', 'h3', 'p', 'div']
exclude_tags = ['nav', 'footer', 'aside', 'script', 'style', 'button', 'form']
```

### Usage Examples
```python
# Basic scraping
scrape_web_content("https://example.com")

# Filtered content
scrape_web_content("https://docs.com", 
                  include_tags=['h1', 'h2', 'p'], 
                  exclude_tags=['nav', 'footer'])

# Save to file
scrape_web_content("https://site.com", 
                  save_to_file=True, 
                  output_dir="./docs")

# Documentation focus
scrape_web_content("https://docs.com", 
                  include_tags=['h1', 'h2', 'h3', 'p', 'code', 'pre'], 
                  exclude_tags=['nav', 'footer', 'aside', 'script', 'style'])
```

## 🛠️ Tool 3: scrape_documentation_site

**Purpose:** Scrape entire documentation sites with intelligent crawling

### Parameters
- **`base_url`** (required): The base URL of the documentation site
- **`max_pages`** (optional): Maximum pages to scrape (default: 10, range: 1-100)
- **`include_tags`** (optional): HTML tags to include (same as scrape_web_content)
- **`exclude_tags`** (optional): HTML tags to exclude (same as scrape_web_content)
- **`save_to_files`** (optional): Save each page to separate file (default: true)
- **`output_dir`** (optional): Directory to save files (default: "./documentation")

### Usage Examples
```python
# Basic site scraping
scrape_documentation_site("https://docs.example.com")

# Limited pages
scrape_documentation_site("https://docs.com", max_pages=5)

# Custom filters
scrape_documentation_site("https://docs.com", 
                         include_tags=['h1', 'h2', 'p'], 
                         exclude_tags=['nav', 'footer'])

# Save to specific directory
scrape_documentation_site("https://docs.com", 
                         save_to_files=True, 
                         output_dir="./my_docs")

# Documentation focus
scrape_documentation_site("https://docs.com", 
                         include_tags=['h1', 'h2', 'h3', 'p', 'code', 'pre'], 
                         exclude_tags=['nav', 'footer', 'aside', 'script', 'style'])
```

## 💡 Recommended Workflows

### Two-Step Workflow (Most Efficient)
1. **Analyze:** Use `preview_html_structure` to understand page structure
2. **Scrape:** Use `scrape_web_content` with appropriate filters

### Documentation Extraction
1. **Preview:** `preview_html_structure("https://docs.com")`
2. **Extract:** `scrape_documentation_site("https://docs.com", max_pages=20)`

### Single Page Analysis
1. **Preview:** `preview_html_structure("https://article.com")`
2. **Scrape:** `scrape_web_content("https://article.com", include_tags=['h1', 'h2', 'p'])`

## 🎯 Common Use Cases

### 1. Extract API Documentation
```python
# Step 1: Preview structure
preview_html_structure("https://api-docs.example.com")

# Step 2: Extract with code focus
scrape_web_content("https://api-docs.example.com", 
                  include_tags=['h1', 'h2', 'h3', 'p', 'code', 'pre'], 
                  exclude_tags=['nav', 'footer', 'aside', 'script', 'style'])
```

### 2. Scrape Tutorial Content
```python
# Step 1: Preview structure
preview_html_structure("https://tutorial.example.com")

# Step 2: Extract tutorial content
scrape_web_content("https://tutorial.example.com", 
                  include_tags=['h1', 'h2', 'h3', 'p', 'ul', 'ol', 'li', 'code'], 
                  exclude_tags=['nav', 'footer', 'aside', 'script', 'style'])
```

### 3. Extract Complete Documentation Site
```python
# One-step extraction
scrape_documentation_site("https://docs.example.com", 
                         max_pages=50, 
                         include_tags=['h1', 'h2', 'h3', 'p', 'code', 'pre'], 
                         exclude_tags=['nav', 'footer', 'aside', 'script', 'style'])
```

## 🔧 Troubleshooting

### Common Issues

1. **Empty Content:** Check if the page requires JavaScript to load content
2. **Too Much Content:** Use more restrictive `exclude_tags`
3. **Missing Content:** Use less restrictive `include_tags`
4. **Slow Performance:** Reduce `max_pages` or `max_elements`

### Debugging Steps

1. Start with `preview_html_structure` to understand the page
2. Use small `max_pages` values for testing
3. Check the output and adjust filters accordingly
4. Use `save_to_file=True` to review the actual content

## 📊 Performance Tips

- **Token Efficiency:** Use `preview_html_structure` first to minimize token usage
- **Filtering:** Always exclude navigation, scripts, and UI elements
- **Testing:** Start with small `max_pages` values
- **File Saving:** Use `save_to_file=True` for large content to avoid token limits

## 🎉 Best Practices

1. **Always preview first** - Use `preview_html_structure` before scraping
2. **Use appropriate filters** - Match filters to content type
3. **Test with small samples** - Start with `max_pages=5` for testing
4. **Save to files** - Use `save_to_file=True` for large content
5. **Clean output** - Always exclude navigation and UI elements

---

**Ready to scrape efficiently!** 🚀
