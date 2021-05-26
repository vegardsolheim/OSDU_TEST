import os
import pathlib
from typing import Union

from Scripts.Constants import Constants
from Scripts.Utility import Utility


class WorkedExamples(object):
    """This class is responsible to create an inventory of example records and README.md.
    The records are then subject to validation"""
    INVENTORY_JSON = 'WorkedExamplesInventory.json'
    README = 'README.md'
    RECORDS = 'records'
    READMES = 'readmes'
    INVENTORY = None
    INVENTORY_PATH = os.path.join(*Constants.WORKED_EXAMPLES_FOLDER, INVENTORY_JSON)

    def __init__(self):
        self.kinds = dict()
        self.mds = list()
        self.__get_all_mds()
        self.__get_all_json()
        Utility.save_json(self.kinds, self.INVENTORY_PATH, sort_keys=True)

    def __get_all_mds(self):
        files = Utility.find_files(Constants.WORKED_EXAMPLES_FOLDER, Constants.SCHEMA_ROOT, self.README)  # all README
        self.mds = files

    def __get_all_json(self):
        files = Utility.find_files(Constants.WORKED_EXAMPLES_FOLDER, Constants.SCHEMA_ROOT)  # all .json
        for file in files:
            js = Utility.load_json(file)
            if isinstance(js, dict):
                kind = js.get(Constants.SYS_KIND)
                self.__add_to_kind_dictionary(kind, file)

    def __add_to_kind_dictionary(self, kind: Union[str, None], file: str):
        if kind is not None:
            if kind not in self.kinds:
                self.kinds[kind] = {self.RECORDS: [], self.READMES: []}
            md = self.__find_md_for_file(file)
            self.kinds[kind][self.RECORDS].append(file)
            if md is not None and md not in self.kinds[kind][self.READMES]:
                self.kinds[kind][self.READMES].append(md)

    def __find_md_for_file(self, file: str) -> Union[str, None]:
        result = None
        path = os.path.dirname(file)
        while path is not None:
            md = os.path.join(path, self.README)
            if md in self.mds:
                return md
            path = os.path.dirname(path)
        return result

    def get_jsons_to_validate(self) -> list:
        result = list()
        for k, v in self.kinds.items():
            result.extend(v[self.RECORDS])
        return result

    @staticmethod
    def get_worked_examples(kind: str, ref_path: str) -> list:
        result = list()
        if WorkedExamples.INVENTORY is None:
            if not os.path.isfile(WorkedExamples.INVENTORY_PATH):
                WorkedExamples()
            WorkedExamples.INVENTORY = Utility.load_json(WorkedExamples.INVENTORY_PATH)
        if kind in WorkedExamples.INVENTORY:
            readmes = WorkedExamples.INVENTORY[kind].get(WorkedExamples.READMES)
            for r in readmes:
                title = WorkedExamples.__get_readme_title(r)
                to_wex = pathlib.Path(os.path.relpath(r, os.path.dirname(ref_path))).as_posix()
                lnk = '* Link to worked examples in context &rarr; [Topic: {}]({})'.format(title, to_wex)
                result.append(lnk)
        return result

    @staticmethod
    def __get_readme_title(md_path: str) -> str:
        if os.path.isfile(md_path):
            with open(md_path) as f:
                content = f.readlines()
            for line in content:
                if line.startswith('#'):
                    return line[1:].strip()
        return ''
