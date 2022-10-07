import os
import re
import pathlib
from typing import Union

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import Logger
from Scripts.EntityTypeToMarkdown import EntityTypeToMarkdown
from Scripts.EntityDependencies import EntityDependencies


class WorkedExamples(object):
    """This class is responsible to create an inventory of example records and README.md.
    The records are then subject to validation"""
    README = 'README.md'
    RECORDS = 'records'
    READMES = 'readmes'
    INVENTORY = None
    INLINE_LINK_RE = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')
    ENTITY_TYPE_TO_MD = {} # EntityTypeToMarkdown()

    def __init__(self):
        WorkedExamples.ENTITY_TYPE_TO_MD = EntityTypeToMarkdown()
        self.kinds = {}
        self.mds = []

        self.__get_all_mds()
        self.__get_all_json()
        self.__sort_readme_references()
        WorkedExamples.INVENTORY = self.kinds

    @staticmethod
    def reset():
        WorkedExamples.INVENTORY = None

    def __get_all_mds(self):
        ignore = os.path.join(*Constants.WORKED_EXAMPLES_GUIDE_FOLDER)
        files = Utility.find_files(Constants.WORKED_EXAMPLES_FOLDER, Constants.SCHEMA_ROOT, self.README)  # all README
        self.mds = files
        for file in files:
            if ignore in file:
                continue
            kinds = self.__get_readme_referenced_kinds(file)
            for kind in kinds:
                self.__add_to_readme_to_dictionary(kind, file)

    def __get_all_json(self):
        ignore = os.path.join(*Constants.WORKED_EXAMPLES_GUIDE_FOLDER)
        files = Utility.find_files(Constants.WORKED_EXAMPLES_FOLDER, Constants.SCHEMA_ROOT)  # all .json
        for file in files:
            if ignore in file:
                continue
            js = Utility.load_json(file)
            if isinstance(js, dict):
                if kind := EntityDependencies.determine_kind_from_json_record(js):
                    self.__add_to_kind_dictionary(kind, file)
                    if kind and kind.startswith('osdu:wks:Manifest'):
                        self.__scan_manifest_for_kinds(js, file)

    def __add_to_kind_dictionary(self, kind: Union[str, None], file: str):
        if kind is not None and kind not in ['Unit', 'CRS', 'DateTime', 'AzimuthReference']:
            if kind not in self.kinds:
                self.kinds[kind] = {self.RECORDS: [], self.READMES: []}
            md = self.__find_md_for_file(file)
            self.kinds[kind][self.RECORDS].append(file)
            if md is not None and md not in self.kinds[kind][self.READMES]:
                self.kinds[kind][self.READMES].append(md)

    def __scan_manifest_for_kinds(self, manifest, file: str):
        if isinstance(manifest, dict):
            for k, v in manifest.items():
                if k == Constants.SYS_KIND and isinstance(v, str):
                    self.__add_to_kind_dictionary(v, file)
                else:
                    self.__scan_manifest_for_kinds(v, file)
        elif isinstance(manifest, list):
            for item in manifest:
                self.__scan_manifest_for_kinds(item, file)

    def __add_to_readme_to_dictionary(self, kind: Union[str, None], md: str):
        if kind is not None:
            if kind not in self.kinds:
                self.kinds[kind] = {self.RECORDS: [], self.READMES: []}
            if md is not None and md not in self.kinds[kind][self.READMES]:
                self.kinds[kind][self.READMES].append(md)

    def __find_md_for_file(self, file: str) -> Union[str, None]:
        path = os.path.dirname(file)
        while path is not None:
            md = os.path.join(path, self.README)
            if md in self.mds:
                return md
            path = os.path.dirname(path)
            if path == os.path.dirname(path):
                Logger.log_error_or_warning(f'Warning: {file} could not be associated with a WorkedExample README.md')
                return None
        return None

    def get_jsons_to_validate(self) -> list:
        result = []
        for k, v in self.kinds.items():
            result.extend(v[self.RECORDS])
        return result

    @staticmethod
    def get_worked_examples(in_kind: str, ref_path: str) -> list:
        kind = in_kind
        if in_kind == Constants.SYSTEM_PROPERTIES_KIND:
            kind = 'osdu:wks:AbstractSystemProperties:1.0.0'
        result = []
        if WorkedExamples.INVENTORY is None:
            WorkedExamples()
        if kind in WorkedExamples.INVENTORY:
            readmes = WorkedExamples.INVENTORY[kind].get(WorkedExamples.READMES)
            for r in readmes:
                title = WorkedExamples.__get_readme_title(r)
                to_wex = pathlib.Path(os.path.relpath(r, os.path.dirname(ref_path))).as_posix().replace(' ', '%20')
                lnk = '* Link to worked examples in context &rarr; [Topic: {}]({})'.format(title, to_wex)
                result.append(lnk)
        return result

    @staticmethod
    def __get_readme_title(md_path: str) -> str:
        if os.path.isfile(md_path):
            with open(md_path, encoding=Constants.UTF8) as f:
                content = f.readlines()
            for line in content:
                if line.startswith('#'):
                    return line[1:].strip()
        return ''

    @staticmethod
    def __get_readme_referenced_kinds(md_path: str) -> list:
        result = []
        if os.path.isfile(md_path):
            with open(md_path, encoding=Constants.UTF8) as f:
                content = f.read()
            links = list(WorkedExamples.INLINE_LINK_RE.findall(content))
            for key, value in links:
                if Constants.ER_FOLDER[0] in value:
                    kind = WorkedExamples.__kind_from_rel_path(value)
                    if kind not in result:
                        result.append(kind)
        return result

    @staticmethod
    def __kind_from_rel_path(rel_path: str) -> str:
        without_line = rel_path.split('#')[0]
        parts = without_line.split('/')
        group = parts[-2]
        entity = parts[-1][:-3]  # strip .md
        versions = entity.split('.')
        entity = '.'.join(versions[:-3])
        sem_ver = '.'.join(versions[-3:])
        k_part = [Constants.DEFAULT_KIND_AUTHORITY, Constants.WKS]
        if group not in Constants.NO_SYSTEM_PROPERTIES_GROUP_TYPES:
            entity = '{}{}{}'.format(group, Constants.SEPARATOR_UNESCAPED, entity)
        k_part.extend([entity, sem_ver])
        return ':'.join(k_part)

    def __sort_readme_references(self):
        for value in self.kinds.values():
            value[self.READMES] = sorted(value.get(self.READMES, []))
