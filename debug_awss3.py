#!/usr/bin/env python3

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'splunk_eventgen'))

from splunk_eventgen.lib.plugins.output.awss3 import AwsS3OutputPlugin
from splunk_eventgen.lib.eventgensamples import Sample

# Create a mock sample
class MockSample:
    def __init__(self):
        self.name = "test"
        self.app = "test_app"
        self.outputMode = "awss3"
        self.awsS3BucketName = "eventgen-logs"
        self.awsRegion = "us-east-1"
        self.awsS3ObjectPrefix = "eventgen/test/"
        self.awsS3EventPerKey = 3
        self.maxQueueLength = 3

# Test the plugin
sample = MockSample()
plugin = AwsS3OutputPlugin(sample)

print("Plugin created successfully")
print(f"Bucket: {plugin.awsS3bucketname}")
print(f"Region: {plugin._client.meta.region_name}")

# Test a simple upload
test_data = ["test event 1\n", "test event 2\n", "test event 3\n"]
try:
    plugin._sendPayloads(test_data)
    print("Upload successful!")
except Exception as e:
    print(f"Upload failed: {e}") 