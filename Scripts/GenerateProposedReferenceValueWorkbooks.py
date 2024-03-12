import os
import copy
from typing import Union

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import Logger
from Scripts.ReferenceValueProposalWorkbook import ReferenceValueProposalWorkbook
from Scripts.EntityDependencies import EntityDependencies
from Scripts.PPDMLists import PPDMLists
from Scripts.TypeCatalog import TypeCatalog


class GenerateProposedReferenceValueWorkbooks(object):
    """Scan all Generated/reference-data schema definitions, which include AbstractReferenceType.1.0.0.json
    and check whether a proposal workbook in the reference-values repo path (via environment REFERENCE_VALUES_REPO)
    exists. If not, create an empty workbook with the schema's properties."""
    EXCLUDED = [
        'IndexPropertyPathConfiguration.1',
        'QualityDataRuleSet.2',
        'QualityDataRuleSet.2',
        'QualityDataRule.1',
        'UnitOfMeasureConfiguration.1'
    ]
    PPDM_LISTS = []

    def __init__(self):
        if not EntityDependencies.ENTITY_DEPENDENCIES:
            EntityDependencies()
        self.count_created = 0
        self.generated = []
        existing = set()
        defined = set()
        self.PPDM_LISTS = PPDMLists.ppdm_list_info_dict().keys()
        paths = copy.deepcopy(Constants.GENERATED_FOLDER)
        paths.append('reference-data')
        schema_files = Utility.find_files(paths, Constants.SCHEMA_ROOT)
        for file in schema_files:
            if self.__is_reference(file):
                entity = os.path.splitext(os.path.basename(file))[0]
                defined.add(entity)
        files = Utility.find_files(['Published'], Constants.REFERENCE_VALUES_REPO,
                                   search_expression='*' + ReferenceValueProposalWorkbook.XLS)
        for file in files:
            entity = os.path.splitext(os.path.basename(file))[0]
            existing.add(entity)
        files = Utility.find_files(['Authoring'], Constants.REFERENCE_VALUES_REPO,
                                   search_expression='*' + ReferenceValueProposalWorkbook.XLS)
        for file in files:
            entity = os.path.splitext(os.path.basename(file))[0]
            existing.add(entity)
        for entity in defined:
            etv = f'{Constants.REFERENCE_DATA_GROUP_TYPE}{Constants.SEPARATOR_UNESCAPED}{entity}'
            is_deprecated = EntityDependencies.ENTITY_DEPENDENCIES.get(etv, {}).get('superseded_by',
                                                                                    etv) != etv
            entity_major = TypeCatalog.manifest_key(entity)
            if (entity_major not in existing and
                    entity_major not in self.EXCLUDED and
                    entity_major not in self.PPDM_LISTS and
                    not is_deprecated):
                book = ReferenceValueProposalWorkbook(entity)
                book.save_wb()
                self.count_created += 1
                self.generated.append(book.xls_path)

    @staticmethod
    def __is_reference(path: str) -> bool:
        schema = Utility.load_json(path)
        return (
            GenerateProposedReferenceValueWorkbooks.__process(schema)
            if schema is not None
            else False
        )

    @staticmethod
    def __process(schema: Union[list, dict, str]) -> bool:
        if isinstance(schema, dict):
            if is_ref := GenerateProposedReferenceValueWorkbooks.__process_dict(schema):
                return is_ref
        elif isinstance(schema, list):
            for item in schema:
                if is_ref := GenerateProposedReferenceValueWorkbooks.__process(item):
                    return is_ref
        elif GenerateProposedReferenceValueWorkbooks.__is_abstract_reference_type(schema):
            return True
        return False

    @staticmethod
    def __is_abstract_reference_type(value: Union[list, dict, str]) -> bool:
        return isinstance(value, str) and '/AbstractReferenceType.1.0.0.json' in value

    @staticmethod
    def __process_dict(schema: dict) -> bool:
        assert isinstance(schema, dict)
        for value in schema.values():
            if GenerateProposedReferenceValueWorkbooks.__is_abstract_reference_type(value):
                return True
            if is_ref := GenerateProposedReferenceValueWorkbooks.__process(value):
                return is_ref
        return False
