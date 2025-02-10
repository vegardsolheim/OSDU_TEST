from openpyxl.worksheet.worksheet import Worksheet
from typing import Union, Tuple
from Scripts.Constants import Constants
from Scripts.EntityDependencies import EntityDependencies
from Scripts.EntityInfo import EntityInfo


class IncludedSchemaFragments(object):
    DEFAULT_FRAGMENTS = ['abstract--AbstractCommonResources',
                         'abstract--AbstractDataset',
                         'abstract--AbstractFile',
                         'abstract--AbstractFileCollection',
                         'abstract--AbstractFacility',
                         'abstract--AbstractMaster',
                         'abstract--AbstractProject',
                         'abstract--AbstractReferenceType',
                         'abstract--AbstractWorkProductComponent',
                         'abstract--AbstractWPCActivity',
                         'abstract--AbstractWPCGroupType',
                         'abstract--AbstractContent']
    ACR = DEFAULT_FRAGMENTS[0]
    DEFAULT_USAGE = {Constants.ABSTRACT: [],
                     Constants.DATASET_DATA_GROUP_TYPE: [ACR, *DEFAULT_FRAGMENTS[1:4]],
                     Constants.MASTER_DATA_GROUP_TYPE: [ACR, *DEFAULT_FRAGMENTS[4:7]],
                     Constants.REFERENCE_DATA_GROUP_TYPE: [ACR, DEFAULT_FRAGMENTS[7]],
                     Constants.WPC_GROUP_TYPE: [ACR, *DEFAULT_FRAGMENTS[8:11]],
                     Constants.WP_GROUP_TYPE: [ACR, *DEFAULT_FRAGMENTS[8:11]],
                     Constants.CONTENT: [DEFAULT_FRAGMENTS[11]]}
    LEGACY_VERSION = '1.0.0'
    USED = 'used'
    HEADERS = {'Schema Fragment': Constants.NAME, 'Schema Version': Constants.VERSION, 'Used': USED}

    def __init__(self, reference: Union[dict, str, Worksheet, None], new_version=None):
        self.er = EntityDependencies().ENTITY_DEPENDENCIES
        self.fragments, self.legacy = self.__defaults()
        self.latest_fragments = self.__get_latest_fragments()
        if isinstance(reference, dict) and Constants.SYS_DATA in reference.get(Constants.PROPERTIES, {}):
            self.__fragment_versions_from_schema(reference, new_version)
        elif isinstance(reference, str):  # this is a group-type string
            self.__set_group_type_defaults(reference)
        elif isinstance(reference, Worksheet):
            self.__extract_from_sheet(reference)
        elif reference is None and new_version is None:
            self.fragments = self.legacy

    def __fragment_versions_from_schema(self, reference, new_version):
        if not (all_of := reference[Constants.PROPERTIES][Constants.SYS_DATA].get(Constants.ALL_OF)):
            return
        for one in all_of:
            if d_ref := one.get(Constants.D_REF):
                ei = EntityInfo.from_path(d_ref)
                e_version = ei.entity_version()
                er_dep = self.er.get(e_version)
                version = '.'.join(e_version.split('.')[-3:])
                name = ei.kind_entity_type()
                if fragment := self.fragments.get(name):
                    fragment[self.USED] = 'Used'
                    if new_version:
                        latest_version = self.latest_fragments.get(fragment.get(Constants.NAME, ''), '1.0.0')
                        if latest_version != version:
                            fragment[Constants.VERSION] = latest_version
                            fragment[self.USED] = f'Used, updated from {version} to {latest_version}'
                        continue
                    fragment[Constants.VERSION] = version
                    if er_dep:
                        fragment[Constants.SYS_KIND] = er_dep.get(Constants.SYS_KIND)

    def __extract_from_sheet(self, sheet: Worksheet):
        lut = {}
        results = []
        for row in sheet.iter_rows():
            row_no = row[0].row
            if row_no == 1:
                labels = self.get_headers()
                for cell in row:
                    if cell.value and cell.value in labels[:2]:
                        lut[cell.column] = self.HEADERS[cell.value]
            else:
                item = {lut[cell.column]: str(cell.value).strip() for cell in row if cell.column in lut}
                results.append(item)
        for item in results:
            if Constants.NAME in item and Constants.VERSION in item:
                etv = f'{Constants.ABSTRACT}{Constants.SEPARATOR_UNESCAPED}{item[Constants.NAME]}'
                if fragment := self.fragments.get(etv):
                    fragment[Constants.VERSION] = item[Constants.VERSION]

    def set_fragment_version_path(self, entity_type: str) -> str:
        if fragment := self.fragments.get(f'{Constants.ABSTRACT}{Constants.SEPARATOR_UNESCAPED}{entity_type}'):
            version = fragment[Constants.VERSION]
            group = fragment[Constants.GROUP]
            return f'../{group}/{entity_type}.{version}{Constants.JSON_EXTENSION}'
        return 'error'

    def get_fragment_version(self, entity_type: str) -> str:
        if fragment := self.fragments.get(f'{Constants.ABSTRACT}{Constants.SEPARATOR_UNESCAPED}{entity_type}'):
            version = fragment[Constants.VERSION]
            return f'{entity_type}.{version}'
        return ''

    @staticmethod
    def get_headers() -> list:
        return list(IncludedSchemaFragments.HEADERS.keys())

    @staticmethod
    def get_keys() -> list:
        return list(IncludedSchemaFragments.HEADERS.values())

    def __set_group_type_defaults(self, group_type: str):
        for fragment_key in self.DEFAULT_USAGE.get(group_type, []):
            if fragment := self.fragments.get(fragment_key):
                fragment[self.USED] = 'Candidate or used'

    def __defaults(self) -> Tuple[dict, dict]:
        fragments = {}
        legacy = {}
        for fragment in self.DEFAULT_FRAGMENTS:
            key = f'{fragment}.{self.LEGACY_VERSION}'
            if er_dep := self.er.get(key):
                self.__set_one_fragment_version(er_dep, fragment, legacy)
            for key, dep in self.er.items():
                if key.startswith(f'{fragment}.'):
                    er_dep = dep
                    if Constants.SUPERSEDED_BY_LATEST in dep:
                        er_dep = self.er.get(dep[Constants.SUPERSEDED_BY_LATEST], dep)
                    self.__set_one_fragment_version(er_dep, fragment, fragments)
                    break
        assert (len(fragments) == len(legacy))
        return fragments, legacy

    def __set_one_fragment_version(self, er_dep, fragment_name, fragments):
        kind = er_dep.get(Constants.SYS_KIND)
        version = kind.split(':')[-1] if kind else self.LEGACY_VERSION
        fragments[fragment_name] = {Constants.SYS_KIND: kind,
                                    Constants.GROUP: er_dep.get(Constants.GROUP),
                                    Constants.NAME: er_dep.get(EntityDependencies.ENTITY_NAME),
                                    Constants.VERSION: version,
                                    self.USED: ' '}

    def __get_latest_fragments(self) -> dict:
        fragments = {}
        for key, dep in self.er.items():
            if '*' in key:
                continue  # inheritance to skip: no real abstract fragments
            if group := dep.get(Constants.GROUP):
                name = dep.get(EntityDependencies.ENTITY_NAME)
                if group == Constants.ABSTRACT and name not in fragments:
                    er_dep = dep
                    if Constants.SUPERSEDED_BY_LATEST in dep:
                        er_dep = self.er.get(dep[Constants.SUPERSEDED_BY_LATEST], dep)
                    kind = er_dep.get(Constants.SYS_KIND)
                    version = kind.split(':')[-1] if kind else self.LEGACY_VERSION
                    fragments[name] = version
        return fragments

    def get_latest_fragment_version(self, abstract_fragment: str) -> str:
        return self.latest_fragments.get(abstract_fragment, self.LEGACY_VERSION)
