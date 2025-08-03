#!/usr/bin/env python3

import os
import sys
import imp
from splunk_eventgen.eventgen_core import EventGenerator
import argparse

# Add the current directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Create a mock args object
args = argparse.Namespace()
args.configfile = 'test_replay.conf'
args.verbosity = None
args.disable_logging = False
args.keepoutput = False
args.devnull = False
args.modinput = False
args.count = None
args.interval = None
args.backfill = None
args.end = None
args.generators = None
args.outputters = None
args.disableOutputQueue = False
args.multiprocess = False
args.profiler = False
args.generator_queue_size = 500
args.sample = None
args.counter_output = False

def debug_plugin_loading():
    """Debug the plugin loading mechanism"""
    
    # Simulate the EventGen plugin loading
    FILE_PATH = os.path.dirname(os.path.realpath("splunk_eventgen/eventgen_core.py"))
    plugin_dir = os.path.join(FILE_PATH, "lib", "plugins", "rater")
    
    print(f"FILE_PATH: {FILE_PATH}")
    print(f"Plugin directory: {plugin_dir}")
    print(f"Plugin directory exists: {os.path.exists(plugin_dir)}")
    print(f"Plugin directory contents: {os.listdir(plugin_dir)}")
    
    # Simulate the _initializePlugins method
    plugins = {}
    ret = []
    
    dirname = os.path.abspath(plugin_dir)
    print(f"Looking for plugins in: {dirname}")
    
    if not os.path.isdir(dirname):
        print(f"Directory {dirname} does not exist")
        return
    
    # Loop through all files in passed dirname looking for plugins
    for filename in os.listdir(dirname):
        filename = dirname + os.sep + filename
        
        # If the file exists
        if os.path.isfile(filename):
            # Split file into a base name plus extension
            basename = os.path.basename(filename)
            base, extension = os.path.splitext(basename)
            
            # If we're a python file and we don't start with _
            if extension == ".py" and not basename.startswith("_"):
                print(f"Found plugin file: {filename}")
                try:
                    # Import the module
                    mod_name, mod_path, mod_desc = imp.find_module(base, [dirname])
                    module = imp.load_module(base, mod_name, mod_path, mod_desc)
                    plugin = module.load()
                    
                    # set plugin to something like rater.config
                    pluginname = "rater." + base
                    plugins[pluginname] = plugin
                    
                    print(f"Successfully loaded plugin: {pluginname} -> {plugin}")
                    ret.append(base)
                    
                except Exception as e:
                    print(f"Failed to load plugin {base}: {e}")
    
    print(f"Loaded plugins: {list(plugins.keys())}")
    return plugins

if __name__ == "__main__":
    debug_plugin_loading() 

# Test EventGen initialization
try:
    eg = EventGenerator(args)
    print("EventGen initialized successfully")
    print("Plugins loaded:", list(eg.config.plugins.keys()))
    print("Rater plugins:", [k for k in eg.config.plugins.keys() if k.startswith('rater.')])
except Exception as e:
    print("Error initializing EventGen:", e) 