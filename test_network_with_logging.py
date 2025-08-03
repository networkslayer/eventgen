#!/usr/bin/env python3

import logging
import sys
from splunk_eventgen.eventgen_core import EventGenerator
from splunk_eventgen.lib.logging_config import logger

# Add console handler to the main eventgen logger
console_handler = logging.StreamHandler(sys.stdout)
console_handler.setLevel(logging.INFO)
formatter = logging.Formatter('%(asctime)s %(name)-15s %(levelname)-8s %(message)s')
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)
logger.setLevel(logging.INFO)

# Create a mock args object with verbosity
class MockArgs:
    def __init__(self):
        self.verbosity = logging.INFO
        self.disable_logging = False
        self.configfile = "tests/security/eventgen.conf.network"
        # Add all the attributes that EventGenerator expects
        self.keepoutput = False
        self.devnull = False
        self.modinput = False
        self.count = None
        self.interval = None
        self.backfill = None
        self.end = None
        self.multiprocess = False
        self.generators = None
        self.disableOutputQueue = None
        self.profiler = None
        self.sample = None
        self.counter_output = False
    
    def __iter__(self):
        return iter([])
    
    def __contains__(self, item):
        return hasattr(self, item)

# Run EventGen
args = MockArgs()
eventgen = EventGenerator(args=args)
eventgen.start() 