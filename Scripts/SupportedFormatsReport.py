import os
import pathlib

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import Logger


class SupportedFormatsReport(object):
    WPC = 'work-product-component'
    GENERATED_WPC = [Constants.GENERATED_FOLDER[0], WPC]
    SUPPORTED_FORMATS_REPORT_PATH = os.path.join(Constants.SCHEMA_ROOT, Constants.ER_FOLDER[0], WPC, 'README.md')

    def __init__(self):
        self.generated = sorted(Utility.find_files(self.GENERATED_WPC, Constants.SCHEMA_ROOT))
        self.report_path = self.SUPPORTED_FORMATS_REPORT_PATH
        self.report_dir = os.path.dirname(self.report_path)
        self.lines = ['# Example Formats', '',
                      'Entities belonging to the work-product-component group-type are usually associated with dataset '
                      'content, often managed by the File and/or Dataset Service. OSDU promotes industry standard '
                      'formats to facilitate interoperability. The example formats provide a hint of supported formats. '
                      'For the very flexible comma-separated values format (csv), please refer to the OSDU governed '
                      'standards, which are documented as [OSDU-Forum recommended CSV Templates]'
                      '(https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/wikis/'
                      'Principles-for-Creating-OSDU-CSV-Templates#approved-templates).', '']
        self.__link_to_overview_md()
        self.lines.extend([
            '| Schema ID (kind) | Description | Example File Formats / Standards|',
            '|----|----|----|'])


    def create_report(self):
        Logger.stage_info_push('Supported Formats Report')
        for item in self.generated:
            schema = Utility.load_json(item)
            kind = schema.get(Constants.X_SCHEMA_SOURCE, '')
            kind_link = self.__link_to_md(kind, item)
            elements = [kind_link]
            description = schema.get(Constants.DESCRIPTION, '-')
            if description == "":
                description = '-'
            description = description.replace('\n', ' ')
            elements.append(description)
            elements.append(Constants.formatted_comma_separated_list(schema))
            self.lines.append(Constants.COL_SEP + Constants.COL_SEP.join(elements) + Constants.COL_SEP)
        self.__link_to_overview_md()
        Utility.save_md(self.lines, self.report_path)
        Logger.stage_info_pop()

    def __link_to_md(self, kind: str, path: str) -> str:
        lnk = Utility.make_md_path(path)
        ref = pathlib.Path(os.path.relpath(lnk, self.report_dir)).as_posix()
        return f'&rarr; [{kind}]({ref})'

    def __link_to_overview_md(self):
        self.overview = Constants.get_overview_readme_path()
        ref = pathlib.Path(os.path.relpath(self.overview, self.report_dir)).as_posix()
        self.lines.append(' ')
        self.lines.append(f'[Back to Overview README]({ref})')
        self.lines.append(' ')
