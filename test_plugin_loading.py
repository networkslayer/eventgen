#!/usr/bin/env python3

import os
import sys
import imp

# Add the current directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_plugin_loading():
    """Test if plugins can be loaded manually"""
    
    # Test the plugin directory
    plugin_dir = "splunk_eventgen/lib/plugins/rater"
    print(f"Plugin directory exists: {os.path.exists(plugin_dir)}")
    print(f"Plugin directory contents: {os.listdir(plugin_dir)}")
    
    # Try to load the config plugin manually
    try:
        mod_name, mod_path, mod_desc = imp.find_module("config", [plugin_dir])
        module = imp.load_module("config", mod_name, mod_path, mod_desc)
        plugin = module.load()
        print(f"Successfully loaded config plugin: {plugin}")
        return True
    except Exception as e:
        print(f"Failed to load config plugin: {e}")
        return False

if __name__ == "__main__":
    test_plugin_loading() 