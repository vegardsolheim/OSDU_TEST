import wx


class Progress(object):
    SCHEMA_RANGE = 0
    SCHEMAS = 0
    __SCHEMA_GAUGE = None
    EXAMPLES = 0
    EXAMPLES_RANGE = 0
    __EXAMPLE_GAUGE = None
    DOCUMENTATIONS = 0
    DOCUMENTATION_RANGE = 0
    __DOCUMENTATION_GAUGE = None
    GUIDES_EXAMPLES = 0
    GUIDES_EXAMPLES_RANGE = 0
    __GUIDES_EXAMPLES_GAUGE = None

    @staticmethod
    def increment_schemas():
        Progress.SCHEMAS += 1
        Progress.__update_gauge(Progress.__SCHEMA_GAUGE, Progress.SCHEMA_RANGE, Progress.SCHEMAS)

    @staticmethod
    def increment_examples():
        Progress.EXAMPLES += 1
        Progress.__update_gauge(Progress.__EXAMPLE_GAUGE, Progress.EXAMPLES_RANGE, Progress.EXAMPLES)

    @staticmethod
    def increment_documentations():
        Progress.DOCUMENTATIONS += 1
        Progress.__update_gauge(Progress.__DOCUMENTATION_GAUGE, Progress.DOCUMENTATION_RANGE, Progress.DOCUMENTATIONS)

    @staticmethod
    def increment_guides_examples():
        Progress.DOCUMENTATIONS += 1
        Progress.__update_gauge(Progress.__GUIDES_EXAMPLES_GAUGE, Progress.GUIDES_EXAMPLES_RANGE,
                                Progress.GUIDES_EXAMPLES)

    @staticmethod
    def __update_gauge(gauge: wx.Gauge, range: int, value: int):
        if gauge is None:
            return
        gauge.SetRange(range)
        mx = min(gauge.GetRange(), value)
        gauge.SetValue(mx)
        wx.Yield()

    @staticmethod
    def set_gauge_schemas(gauge: wx.Gauge):
        Progress.__SCHEMA_GAUGE = gauge

    @staticmethod
    def set_gauge_examples(gauge: wx.Gauge):
        Progress.__EXAMPLE_GAUGE = gauge

    @staticmethod
    def set_gauge_documentation(gauge: wx.Gauge):
        Progress.__DOCUMENTATION_GAUGE = gauge

    @staticmethod
    def set_gauge_guides_examples(gauge: wx.Gauge):
        Progress.__GUIDES_EXAMPLES_GAUGE = gauge

    @staticmethod
    def reset():
        Progress.SCHEMA_RANGE = 0
        Progress.SCHEMAS = 0
        Progress.EXAMPLES_RANGE = 0
        Progress.EXAMPLES = 0
        Progress.DOCUMENTATION_RANGE = 0
        Progress.DOCUMENTATIONS = 0
        if Progress.__SCHEMA_GAUGE is not None:
            Progress.__SCHEMA_GAUGE.SetRange(100)
            Progress.__SCHEMA_GAUGE.SetValue(0)
            wx.Yield()
        if Progress.__EXAMPLE_GAUGE is not None:
            Progress.__EXAMPLE_GAUGE.SetRange(100)
            Progress.__EXAMPLE_GAUGE.SetValue(0)
            wx.Yield()
        if Progress.__DOCUMENTATION_GAUGE is not None:
            Progress.__DOCUMENTATION_GAUGE.SetRange(100)
            Progress.__DOCUMENTATION_GAUGE.SetValue(0)
            wx.Yield()
        if Progress.__GUIDES_EXAMPLES_GAUGE is not None:
            Progress.__GUIDES_EXAMPLES_GAUGE.SetRange(100)
            Progress.__GUIDES_EXAMPLES_GAUGE.SetValue(0)
            wx.Yield()
