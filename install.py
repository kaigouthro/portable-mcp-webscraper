#!/usr/bin/env python3
"""
Installation script for the Portable MCP Web Scraper
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path

def install_dependencies():
    """Install required Python packages"""
    print("📦 Installing dependencies...")
    
    dependencies = [
        "selenium>=4.22.0",
        "beautifulsoup4>=4.12.0", 
        "html2text>=2020.1.16",
        "webdriver-manager>=4.0.0",
        "fastmcp>=2.10.3",
        "lxml>=5.2.2"
    ]
    
    for dep in dependencies:
        try:
            print(f"Installing {dep}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", dep])
            print(f"✅ {dep} installed successfully")
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install {dep}: {e}")
            return False
    
    return True

def create_mcp_config():
    """Create MCP configuration file"""
    print("\n⚙️ Creating MCP configuration...")
    
    # Get current directory
    current_dir = Path(__file__).parent.absolute()
    server_path = current_dir / "portable_mcp_scraper.py"
    
    # MCP configuration
    mcp_config = {
        "mcpServers": {
            "web-scraper": {
                "command": "python",
                "args": [str(server_path)],
                "description": "Portable MCP Web Scraper with two-step workflow efficiency"
            }
        }
    }
    
    # Save configuration
    config_file = current_dir / "mcp_config.json"
    with open(config_file, 'w') as f:
        import json
        json.dump(mcp_config, f, indent=2)
    
    print(f"✅ MCP configuration saved to: {config_file}")
    print("\n📋 To use this MCP server:")
    print(f"1. Copy the configuration from: {config_file}")
    print("2. Add it to your MCP client configuration")
    print("3. Restart your MCP client")
    print("4. Use the web scraping tools in your AI conversations!")
    
    return True

def test_installation():
    """Test the installation"""
    print("\n🧪 Testing installation...")
    
    try:
        # Test imports
        from portable_mcp_scraper import scraper, preview_html_structure, scrape_web_content
        print("✅ All imports successful")
        
        # Test basic functionality
        preview = preview_html_structure("https://example.com", max_elements=5)
        if preview and "Error" not in preview:
            print("✅ Basic functionality test passed")
            return True
        else:
            print("❌ Basic functionality test failed")
            return False
            
    except Exception as e:
        print(f"❌ Installation test failed: {e}")
        return False

def main():
    """Main installation function"""
    print("🚀 Installing Portable MCP Web Scraper")
    print("=" * 50)
    
    # Step 1: Install dependencies
    if not install_dependencies():
        print("❌ Dependency installation failed")
        return False
    
    # Step 2: Create MCP configuration
    if not create_mcp_config():
        print("❌ MCP configuration creation failed")
        return False
    
    # Step 3: Test installation
    if not test_installation():
        print("❌ Installation test failed")
        return False
    
    print("\n🎉 Installation completed successfully!")
    print("\n📋 What's included:")
    print("• portable_mcp_scraper.py - The MCP server")
    print("• fastmcp.json - FastMCP configuration")
    print("• mcp_config.json - MCP client configuration")
    print("• README.md - Documentation")
    print("• test_mcp_server.py - Test script")
    
    print("\n🔧 Available MCP Tools:")
    print("• preview_html_structure - Get HTML structure preview")
    print("• scrape_web_content - Scrape single page with filters")
    print("• scrape_documentation_site - Scrape entire documentation site")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
