import os
import copy
from typing import Tuple, Union

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import Logger
from Scripts.PPDMLists import PPDMLists
from Scripts.TypeCatalog import TypeCatalog


class ReferenceValueRepoScanner(object):
    def __init__(self, priority_list: list):
        self.books = {}
        self.manifests = {}
        self.type_catalog = {}
        if Constants.REFERENCE_VALUES_REPO is not None:
            self.type_catalog = self.__load_type_catalog()
            folders = [[item.strip()] for item in priority_list]
            for folder in reversed(folders):
                files = Utility.find_files(
                    folder,
                    Constants.REFERENCE_VALUES_REPO,
                    search_expression=f'*{Constants.EXCEL_EXTENSION}',
                )
                for file in files:
                    entity = os.path.splitext(os.path.basename(file))[0]
                    self.books[entity] = file
            files = Utility.find_files(
                ['Manifests', 'reference-data'],
                Constants.REFERENCE_VALUES_REPO,
                search_expression=f'*{Constants.JSON_EXTENSION}',
            )
            for file in files:
                entity = os.path.splitext(os.path.basename(file))[0]
                self.manifests[entity] = file
        else:
            Logger.log_error_or_warning('Warning: Environment setting "REFERENCE_VALUES_REPO" to connect to the '
                                        'reference-data repository is missing ')

    def get_state__and_governance_for_entity(self, entity: str) -> Tuple[str, str]:
        manifest_key = TypeCatalog.manifest_key(entity)
        state = 'Unknown'
        governance = state
        if manifest_key in self.books and manifest_key in self.manifests:
            book_path = self.books[manifest_key]
            manifest_path = self.manifests[manifest_key]
            state = os.path.basename(os.path.dirname(book_path))
            governance = os.path.basename(os.path.dirname(manifest_path))
        elif manifest_key in self.manifests:
            governance = os.path.basename(os.path.dirname(self.manifests[manifest_key]))
            if _ := PPDMLists.ppdm_list_info_dict().get(manifest_key):
                state = 'Published by PPDM'
                governance += ', governed by PPDM'
        return state, governance

    def find_latest_manifest_version(self, entity: str) -> Union[str, None]:
        start_with = '.'.join(entity.split('.')[:-2])
        return next(
            (key for key in self.manifests.keys() if key.startswith(start_with)),
            None,
        )

    @staticmethod
    def __load_type_catalog() -> dict:
        folders = copy.deepcopy(Constants.MANIFESTS_FOLDER)
        folders.append(Constants.TYPE)
        search = Constants.TYPE_MANIFESTS.format('Type*')
        result = Utility.find_files(Constants.MANIFESTS_FOLDER, Constants.REFERENCE_VALUES_REPO, search)
        catalog = {}
        if len(result) > 0:
            path = list(reversed(result))[0]
            catalog = {}
            raw_catalog = Utility.load_json(path)
            for item in raw_catalog.get(Constants.MANIFEST_REF_DATA):
                data = item.get(Constants.SYS_DATA, {})
                name = data.get('Name', '')
                if Constants.skip_this(name):
                    continue
                if key := data.get('SchemaKind'):
                    g_a = data.get('GovernanceAuthorities', [])
                    for i, aut in enumerate(g_a):
                        g_a[i] = aut.replace(Constants.MANIFEST_SRN_NAMESPACE,
                                             Constants.DEFAULT_SRN_NAMESPACE)
                    catalog[key] = data
        return catalog

    def find_reference_value_workbook(self, entity: str) -> str:
        return self.books[entity] if entity in self.books else ''

    def find_reference_value_manifest(self, entity: str) -> str:
        return self.manifests[entity] if entity in self.manifests else ''

    def find_type_catalog_entry(self, kind: str) -> dict:
        if kind == 'ns:wks:None:0.0.0':
            return {}
        catalog_item = self.type_catalog.get(kind)
        if catalog_item is not None:
            return catalog_item
        search = ':'.join(kind.split(':')[:3])
        return next(
            (
                item
                for k, item in self.type_catalog.items()
                if k.startswith(search)
            ),
            {},
        )
