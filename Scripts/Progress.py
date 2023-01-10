import wx
from typing import Union


class Progress(object):
    SCHEMAS_RANGE = 0
    SCHEMAS = 0
    __SCHEMA_GAUGE = None
    REF_VALUES = 0
    REF_VALUES_RANGE = 0
    __REFERENCE_VALUE_GAUGE = None
    EXAMPLES = 0
    EXAMPLES_RANGE = 0
    __EXAMPLE_GAUGE = None
    DOCUMENTATIONS = 0
    DOCUMENTATIONS_RANGE = 0
    __DOCUMENTATION_GAUGE = None
    GUIDES_EXAMPLES = 0
    GUIDES_EXAMPLES_RANGE = 0
    __GUIDES_EXAMPLES_GAUGE = None
    SCHEMA_UPGRADE = 0
    SCHEMA_UPGRADE_RANGE = 0
    __SCHEMA_UPGRADE_GAUGE = None

    @staticmethod
    def increment_schemas(finish=False):
        if finish:
            Progress.SCHEMAS = Progress.SCHEMAS_RANGE
        else:
            Progress.SCHEMAS += 1
        Progress.__update_gauge(Progress.__SCHEMA_GAUGE, Progress.SCHEMAS_RANGE, Progress.SCHEMAS)

    @staticmethod
    def increment_examples(finish=False):
        if finish:
            Progress.EXAMPLES = Progress.EXAMPLES_RANGE
        else:
            Progress.EXAMPLES += 1
        Progress.__update_gauge(Progress.__EXAMPLE_GAUGE, Progress.EXAMPLES_RANGE, Progress.EXAMPLES)

    @staticmethod
    def increment_documentations(finish=False):
        if finish:
            Progress.DOCUMENTATIONS = Progress.DOCUMENTATIONS_RANGE
        else:
            Progress.DOCUMENTATIONS += 1
        Progress.__update_gauge(Progress.__DOCUMENTATION_GAUGE, Progress.DOCUMENTATIONS_RANGE, Progress.DOCUMENTATIONS)

    @staticmethod
    def increment_guides_examples(finish=False):
        if finish:
            Progress.GUIDES_EXAMPLES = Progress.GUIDES_EXAMPLES_RANGE
        else:
            Progress.GUIDES_EXAMPLES += 1
        Progress.__update_gauge(Progress.__GUIDES_EXAMPLES_GAUGE, Progress.GUIDES_EXAMPLES_RANGE,
                                Progress.GUIDES_EXAMPLES)

    @staticmethod
    def increment_schema_upgrade(finish=False):
        if finish:
            Progress.SCHEMA_UPGRADE = Progress.SCHEMA_UPGRADE_RANGE
        else:
            Progress.SCHEMA_UPGRADE += 1
        Progress.__update_gauge(Progress.__SCHEMA_UPGRADE_GAUGE, Progress.SCHEMA_UPGRADE_RANGE,
                                Progress.SCHEMA_UPGRADE)

    @staticmethod
    def set_gauge_reference_values_gauge_values(current: int, total: int):
        Progress.__update_gauge(Progress.__REFERENCE_VALUE_GAUGE, total, current)

    @staticmethod
    def __update_gauge(gauge: wx.Gauge, range_value: int, value: int):
        if gauge is None:
            return
        gauge.SetRange(range_value)
        mx = min(gauge.GetRange(), value)
        gauge.SetValue(mx)
        wx.Yield()

    @staticmethod
    def set_gauge_schemas(gauge: wx.Gauge):
        Progress.__SCHEMA_GAUGE = gauge

    @staticmethod
    def set_gauge_reference_values(gauge: wx.Gauge):
        Progress.__REFERENCE_VALUE_GAUGE = gauge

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
    def set_gauge_schema_upgrade(gauge: wx.Gauge):
        Progress.__SCHEMA_UPGRADE_GAUGE = gauge

    @staticmethod
    def __set_default(gauge: Union[wx.Gauge, None]):
        if gauge is not None:
            gauge.SetValue(0)
            gauge.SetRange(100)
            wx.Yield()

    @staticmethod
    def reset():
        Progress.SCHEMAS_RANGE = 0
        Progress.SCHEMAS = 0
        Progress.REF_VALUES = 0
        Progress.REF_VALUES_RANGE = 0
        Progress.EXAMPLES_RANGE = 0
        Progress.EXAMPLES = 0
        Progress.DOCUMENTATIONS_RANGE = 0
        Progress.DOCUMENTATIONS = 0
        Progress.SCHEMA_UPGRADE = 0
        Progress.SCHEMA_UPGRADE_RANGE = 0
        Progress.__set_default(Progress.__SCHEMA_GAUGE)
        Progress.__set_default(Progress.__REFERENCE_VALUE_GAUGE)
        Progress.__set_default(Progress.__EXAMPLE_GAUGE)
        Progress.__set_default(Progress.__DOCUMENTATION_GAUGE)
        Progress.__set_default(Progress.__GUIDES_EXAMPLES_GAUGE)
        Progress.__set_default(Progress.__SCHEMA_UPGRADE_GAUGE)
