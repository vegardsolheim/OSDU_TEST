import os
import pathlib

from Scripts.Constants import Constants
from Scripts.Utility import Utility


class SupportedFormatsReport(object):
    WPC = 'work-product-component'
    GENERATED_WPC = [Constants.GENERATED_FOLDER[0], WPC]
    SUPPORTED_FORMATS_REPORT_PATH = os.path.join(Constants.SCHEMA_ROOT, Constants.ER_FOLDER[0], WPC, 'README.md')

    def __init__(self):
        self.generated = sorted(Utility.find_files(self.GENERATED_WPC, Constants.SCHEMA_ROOT))
        self.report_path = self.SUPPORTED_FORMATS_REPORT_PATH
        self.report_dir = os.path.dirname(self.report_path)
        self.lines = ['# Supported Bulk Standards']
        self.__link_to_overview_md()
        self.lines.extend([
            '| Schema ID (kind) | Description | Supported File Formats / Standards|',
            '|----|----|----|'])

    def create_report(self):
        for item in self.generated:
            schema = Utility.load_json(item)
            elements = list()
            kind = schema.get(Constants.X_SCHEMA_SOURCE, '')
            kind_link = self.__link_to_md(kind, item)
            elements.append(kind_link)
            description = schema.get(Constants.DESCRIPTION, '-')
            if description == "":
                description = '-'
            elements.append(description)
            elements.append(Constants.formatted_comma_separated_list(schema))
            self.lines.append(Constants.COL_SEP + Constants.COL_SEP.join(elements) + Constants.COL_SEP)
        self.__link_to_overview_md()
        Utility.save_md(self.lines, self.report_path)

    def __link_to_md(self, kind: str, path: str) -> str:
        lnk = Utility.make_md_path(path)
        ref = pathlib.Path(os.path.relpath(lnk, self.report_dir)).as_posix()
        result = '&rarr; [{}]({})'.format(kind, ref)
        return result

    def __link_to_overview_md(self):
        self.overview = Constants.get_overview_readme_path()
        ref = pathlib.Path(os.path.relpath(self.overview, self.report_dir)).as_posix()
        self.lines.append(' ')
        self.lines.append('[Back to Overview README]({})'.format(ref))
        self.lines.append(' ')
