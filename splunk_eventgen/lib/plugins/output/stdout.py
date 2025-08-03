from splunk_eventgen.lib.outputplugin import OutputPlugin


class StdOutOutputPlugin(OutputPlugin):
    useOutputQueue = False
    name = "stdout"
    MAXQUEUELENGTH = 10000

    def __init__(self, sample, output_counter=None):
        OutputPlugin.__init__(self, sample, output_counter)

    def flush(self, q):
        for x in q:
            raw_content = x.get("_raw", "").rstrip()
            print(raw_content)

    def bulksend(self, events):
        for event in events:
            raw_content = event.get("_raw", "").rstrip()
            print(raw_content)


def load():
    """Returns an instance of the plugin"""
    return StdOutOutputPlugin
