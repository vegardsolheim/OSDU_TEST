from typing import Union


class DerivedPropertiesAndRelationships(object):
    TARGET_PROPERTY = 'TargetPropertyName'
    EXPECTED_TYPE = 'ExpectedType'
    DERIVE_PROPERTY_NAME = 'RelationshipPropertyName'

    def __init__(self):
        self.name_to_pattern = dict()
        self.derived_property_info = dict()

    def add_property_name_to_pattern_lookup(self, property_name: str, pattern: str):
        self.name_to_pattern[property_name] = pattern

    def add_derived_info(self, derived_property_name: str,
                         relation_property: str, target_property: str, property_type: str):
        infos = self.derived_property_info.get(relation_property, list())
        info = {self.DERIVE_PROPERTY_NAME: derived_property_name,
                self.TARGET_PROPERTY: target_property,
                self.EXPECTED_TYPE: property_type}
        infos.append(info)
        self.derived_property_info[relation_property] = infos

    @staticmethod
    def json_schema_to_proposal_cell(schema: Union[dict, None]) -> str:
        if schema is not None:
            relationship = schema.get(DerivedPropertiesAndRelationships.DERIVE_PROPERTY_NAME,
                                      'UndefinedRelationshipName')
            target_prp = schema.get(DerivedPropertiesAndRelationships.TARGET_PROPERTY,
                                    'UndefinedTargetPropertyName')
            return 'Y:{}:{}'.format(relationship, target_prp)
        else:
            return 'N'

    @staticmethod
    def proposal_cell_to_json_schema(proposal: str) -> dict:
        if proposal.startswith('Y:'):
            proposal = proposal[2:]
        relationship = proposal.split(':')[0]
        target_prp = proposal.split(':')[-1]
        return {DerivedPropertiesAndRelationships.DERIVE_PROPERTY_NAME: relationship,
                DerivedPropertiesAndRelationships.TARGET_PROPERTY: target_prp}
