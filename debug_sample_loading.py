from splunk_eventgen.lib.eventgenconfig import Config

c = Config('test_replay.conf')
c.parse()
print('Samples loaded:', len(c.samples))
for s in c.samples:
    print('Sample:', s.name)
    s.loadSample()
    print('SampleDict:', s.sampleDict)
    print('Tokens:', s.tokens) 