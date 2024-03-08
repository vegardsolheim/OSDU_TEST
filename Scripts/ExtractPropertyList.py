import os.path
from typing import Union

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import Logger
from Scripts.EntityDependencies import EntityDependencies


class ExtractPropertyList(object):
    """Given a reference entity type name/version like XyzType.1.0.0 extract the list of properties
    as defined by the schema. Main deliverable property_data_list."""

    def __init__(self, path: str):
        """Given a path to a (generated) schema, prepare the extraction of the properties,
        direct dependencies and direct relationships"""
        self.property_set = set()
        self.path = path
        self.schema = {}
        self.__entity_name = ''
        self.__current_entity_name = ''
        if os.path.isfile(self.path):
            self.schema = Utility.load_json(self.path)
            self.__entity_name = os.path.splitext(os.path.basename(path))[0]
            self.__current_entity_name = self.__entity_name
        cumulative_name = ' '
        self.__process_schema(self.schema, cumulative_name, ' ', False)

    @classmethod
    def from_entity_name(cls, entity_name: str):
        """Given an entity name (for wildcard search) prepare the extraction of the properties,
        direct dependencies and direct relationships"""
        folders = [*Constants.GENERATED_FOLDER, Constants.REFERENCE_DATA_GROUP_TYPE]
        paths = Utility.find_files(folders, Constants.SCHEMA_ROOT, search_expression=f'{entity_name}*')
        path = paths[0] if paths else ''
        return cls(path)

    def __process_schema(self, schema: dict, cumulative_name: str,
                         parent_type: str, deprecated: bool):
        if isinstance(schema, dict):
            if Constants.PROPERTIES in schema:
                self.__process_schema_properties(cumulative_name, parent_type, schema, deprecated)
            elif Constants.TYPE in schema or Constants.CONST in schema:
                self.__process_schema_type(cumulative_name, parent_type, schema, deprecated)
            elif Constants.ALL_OF in schema or Constants.ONE_OF in schema or Constants.ANY_OF in schema:
                self.__process_schema_of(cumulative_name, parent_type, schema, deprecated)
            elif Constants.D_REF in schema:
                self.__process_schema_d_ref(cumulative_name, schema, deprecated)

    def __process_schema_d_ref(self, cumulative_name, schema, deprecated: bool):
        current_schema = self.__current_entity_name
        self.__current_entity_name, ref_schema = Utility.get_referenced_schema(schema[Constants.D_REF], self.schema)
        if len(ref_schema) > 0:
            parent_type = self.__get_referenced_entity(schema[Constants.D_REF])
            self.__process_schema(ref_schema, cumulative_name, parent_type, deprecated)
        self.__current_entity_name = current_schema  # reset

    def __process_schema_of(self, cumulative_name: str, parent_type: str, schema: dict, deprecated):
        for what_of in [Constants.ALL_OF, Constants.ANY_OF, Constants.ONE_OF]:
            if what_of in schema:
                for item in schema[what_of]:
                    self.__process_schema(item, cumulative_name, parent_type, deprecated)

    def __process_schema_type(self, cumulative_name: str, parent_type: str, schema: dict, deprecated: bool):
        typ = schema.get(Constants.TYPE)
        if typ in Constants.BASE_TYPES or 'const' in schema:
            rel = schema.get(Constants.OSDU_RELATIONSHIP)[0].get(Constants.ENTITY_TYPE_LABEL, "") if \
                schema.get(Constants.OSDU_RELATIONSHIP) else ''
            to_add = f'{cumulative_name}|{typ}|{rel}'
            self.property_set.add(to_add)
        elif typ == Constants.ARRAY:
            items = schema[Constants.ITEMS]
            self.__process_schema(items, f'{cumulative_name}[]', parent_type, deprecated)
        elif Constants.ONE_OF in schema or Constants.ANY_OF in schema or Constants.ALL_OF in schema:
            self.__process_schema_of(cumulative_name, parent_type, schema, deprecated)
        elif typ == Constants.OBJECT and \
                cumulative_name.startswith(Constants.SYS_DATA) and \
                cumulative_name != f'{Constants.SYS_DATA}.{Constants.EXTENSION_PROPERTIES}':
            self.property_set.add(f'{cumulative_name}||')

    def __process_schema_properties(self, cumulative_name: str, parent_type: str, schema: dict, deprecated: bool):
        for key, value in schema[Constants.PROPERTIES].items():
            deprecated = deprecated or (isinstance(value, dict) and
                                        value.get(Constants.DESCRIPTION, '').startswith(Constants.DEPRECATED))
            p_name = self.__make_cumulative_name(cumulative_name, key)
            self.__process_schema(value, p_name, parent_type, deprecated)

    @staticmethod
    def __get_referenced_entity(ref: str) -> str:
        parts = ref.split('/')
        if ref.startswith(Constants.HASH_DEFINITIONS):
            return parts[-1]
        else:
            return parts[-1].replace(Constants.JSON_EXTENSION, '')

    @staticmethod
    def __make_cumulative_name(prefix: str, name: str) -> str:
        return name if prefix == ' ' else '.'.join([prefix, name])

    def property_list(self) -> list:
        return sorted(list(self.property_set))

    def property_data_list(self) -> list:
        data_only = [x for x in self.property_set if x.startswith(Constants.SYS_DATA)]
        return sorted(data_only)


class RelationshipCompositionChaser(object):
    """Given a reference entity type name/version like XyzType.1.0.0 extract the list of properties
    as defined by the schema. Main deliverable property_data_list."""
    __COMMON_RESOURCES_REL = {
        EntityDependencies.CARDINALITY: "1",
        EntityDependencies.NAME: "allOf",
        EntityDependencies.TARGET_ENTITY: Constants.COMMON_RESOURCES_NAME,
        EntityDependencies.TARGET_GROUP: "abstract",
        Constants.TYPE: "composition"
    }

    def __init__(self, path_or_schema: Union[dict, str]):
        """Given a path to a (generated) schema, prepare the extraction of the properties,
        direct dependencies and direct relationships"""
        self.property_set = set()
        self.path = path_or_schema if isinstance(path_or_schema, str) else ''
        self.schema = path_or_schema if isinstance(path_or_schema, dict) else {}
        self.__sidecar_info = []
        self.direct_dependencies = []
        self.direct_relationships = []
        self.inherited_from = []
        self.__entity_name = ''
        self.__current_entity_name = ''
        if os.path.isfile(self.path):
            self.schema = Utility.load_json(self.path)
            self.__entity_name = os.path.splitext(os.path.basename(self.path))[0]
            self.__group_type = os.path.basename(os.path.dirname(self.path))
        else:
            self.__entity_name = self.schema.get(Constants.TITLE, 'NoName')
            self.__group_type = self.schema.get(Constants.D_ID, '_/_').split('/')[-2]
        if self.schema:
            self._sidecar_info = Constants.extract_side_car_info(self.schema)
            self.__current_entity_name = self.__entity_name
        cumulative_path = ''
        deprecated = self.schema.get(Constants.DESCRIPTION, '').startswith(Constants.DEPRECATED)
        self.__process_schema_dict(self.schema, cumulative_path, deprecated)

    def __process_schema_dict(self, schema: dict, cumulative_path: str, deprecated: bool):
        if isinstance(schema, dict):
            if Constants.PROPERTIES in schema:
                cumulative_path = self.__make_cumulative_path(cumulative_path, Constants.PROPERTIES)
                self.__process_schema_properties(cumulative_path, schema, deprecated)
            elif Constants.TYPE in schema or Constants.CONST in schema:
                self.__process_schema_type(cumulative_path, schema, deprecated)
            elif Constants.ALL_OF in schema or Constants.ONE_OF in schema or Constants.ANY_OF in schema:
                self.__process_schema_of(cumulative_path, schema, deprecated)
            elif Constants.D_REF in schema:
                self.__process_schema_d_ref(cumulative_path, schema, deprecated)

    def __process_schema_d_ref(self, cumulative_path, schema, deprecated: bool):
        current_schema = self.__current_entity_name
        in_main_schema = self.__in_main_schema()
        self.__current_entity_name, ref_schema = Utility.get_referenced_schema(schema[Constants.D_REF], self.schema)
        title = ref_schema.get(Constants.TITLE, 'NoTitle')
        cumulative_path = self.__augment_all_one_any_of_cumulative_path(cumulative_path, title)
        if in_main_schema:
            self.__add_direct_dependency(schema[Constants.D_REF], cumulative_path, deprecated)
        if ref_schema:
            self.__process_schema_dict(ref_schema, cumulative_path, deprecated)
        self.__current_entity_name = current_schema  # reset

    def __process_schema_of(self, cumulative_path: str, schema: dict, deprecated):
        for what_of in [Constants.ALL_OF, Constants.ANY_OF, Constants.ONE_OF]:
            if what_of in schema:
                self.__augment_with_common_resources(cumulative_path)
                cp = self.__make_cumulative_path(cumulative_path, what_of)
                for item in schema[what_of]:
                    self.__process_schema_dict(item, cp, deprecated)

    def __process_schema_type(self, cumulative_path: str, schema: dict, deprecated: bool):
        typ = schema.get(Constants.TYPE)
        if typ in Constants.BASE_TYPES or Constants.CONST in schema:
            self.__add_relationships(cumulative_path, schema, deprecated)
            rel = schema.get(Constants.OSDU_RELATIONSHIP)[0].get(Constants.ENTITY_TYPE_LABEL, "") if \
                schema.get(Constants.OSDU_RELATIONSHIP) else ''
            to_add = f'{self.__get_instance_path(cumulative_path)}|{typ}|{rel}'
            self.property_set.add(to_add)
        elif typ == Constants.ARRAY:
            items = schema[Constants.ITEMS]
            cumulative_path = self.__make_cumulative_path(cumulative_path, Constants.ITEMS)
            self.__process_schema_dict(items, cumulative_path, deprecated)
        elif Constants.ONE_OF in schema or Constants.ANY_OF in schema or Constants.ALL_OF in schema:
            self.__process_schema_of(cumulative_path, schema, deprecated)
        elif typ == Constants.OBJECT:
            self.__process_schema_object(cumulative_path, schema, deprecated)

    def __process_schema_object(self, cumulative_path: str, schema: dict, deprecated: bool):
        if Constants.PATTERN_PROPERTIES in schema:
            for key, value in schema[Constants.PATTERN_PROPERTIES].items():
                if key == Constants.ANY_KIND_PATTERN:
                    name = 'AnyKind'
                elif key == Constants.ANY_REFERENCE_DATA_RECORD_ID:
                    name = 'AnyReferenceDataRecordID'
                else:
                    name = 'AnyPattern'
                cp = self.__make_cumulative_path(cumulative_path, name)
                self.__process_schema_type(cp, value, deprecated)
        elif Constants.PROPERTIES in schema:
            self.__process_schema_properties(cumulative_path, schema, deprecated)
        else:
            self.property_set.add(f'{self.__get_instance_path(cumulative_path)}||')

    def __process_schema_properties(self, cumulative_name: str, schema: dict, in_deprecated: bool):
        for key, value in schema[Constants.PROPERTIES].items():
            deprecated = in_deprecated or (isinstance(value, dict) and
                                           value.get(Constants.DESCRIPTION, '').startswith(Constants.DEPRECATED))
            p_name = self.__make_cumulative_path(cumulative_name, key)
            self.__process_schema_dict(value, p_name, deprecated)

    def __add_direct_dependency(self, d_ref: str, cumulative_path: str, deprecated: bool):
        entity = os.path.splitext(os.path.basename(d_ref))[0]
        if entity not in self.direct_dependencies:
            self.direct_dependencies.append(entity)
        cardinality = self.__determine_cardinality(cumulative_path)
        name = self.__get_relationship_name(cumulative_path)
        group = Utility.get_group_from_entity(d_ref)
        rel = {EntityDependencies.NAME: name, EntityDependencies.TARGET_GROUP: group,
               EntityDependencies.TARGET_ENTITY: entity, Constants.TYPE: EntityDependencies.COMPOSITION,
               EntityDependencies.CARDINALITY: cardinality}
        if deprecated:
            rel[EntityDependencies.IS_DEPRECATED] = deprecated
        self.direct_relationships.append(rel)
        self.__update_inherited_from(entity)

    def __augment_with_common_resources(self, cumulative_path: str):
        if (not self.__in_main_schema() or
                cumulative_path or  # we are deeper in the schema hierarchy, skip this
                self.__group_type in Constants.NO_SYSTEM_PROPERTIES_GROUP_TYPES or
                Constants.is_generic_entity_type(self.__entity_name)):  # not relevant
            return
        # all other entity types get AbstractCommonResources programmatically injected
        self.direct_dependencies.append(Constants.COMMON_RESOURCES_NAME)
        self.direct_relationships.append(self.__COMMON_RESOURCES_REL)

    def __add_relationships(self, cumulative_path: str, schema: dict, deprecated: bool):
        if self.__in_main_schema() and cumulative_path != f'{Constants.PROPERTIES}.{Constants.SYS_ID}':
            pattern = schema.get(Constants.PATTERN, '')
            if pattern != Constants.ANY_KIND_PATTERN and pattern.startswith(Constants.SRN_NAMESPACE_PREFIX_P):
                groups, entities = Constants.unpack_pattern(pattern)
                if len(groups) == 0 and len(entities) == 0 and \
                        pattern not in [Constants.ANY_KIND_PATTERN,
                                        Constants.ANY_REFERENCE_DATA_KIND,
                                        Constants.ANY_KIND_PATTERN_OPT_SEMVER,
                                        Constants.ANY_KIND_PATTERN_MAJ_SEMVER]:
                    Logger.log_error_or_warning(
                        f'Error: relationship pattern for {self.__get_instance_path(cumulative_path)} '
                        f'does not resolve: {pattern}')
                else:
                    self.__populate_relationship(cumulative_path, groups, entities, deprecated)

    def __update_inherited_from(self, entity: str):
        name = Constants.entity_name_from_entity_version(entity)
        version = entity.replace(f'{name}.', '')
        inherited = Constants.ABSTRACTIONS.get(name)
        if inherited and inherited not in self.inherited_from:
            kind = f'{Constants.DEFAULT_KIND_AUTHORITY}:{Constants.WKS}:{name}:{version}'
            self.inherited_from.append({'name': inherited, 'kind': kind})

    def __populate_relationship(self, cumulative_path: str, groups: list[str], entities: list[str], deprecated: bool):
        cardinality = self.__determine_cardinality(cumulative_path)
        for i, entity in enumerate(entities):
            group = groups[i]
            relation = {EntityDependencies.NAME: self.__get_relationship_name(cumulative_path),
                        EntityDependencies.TARGET_GROUP: group, EntityDependencies.TARGET_ENTITY: entity,
                        Constants.TYPE: EntityDependencies.RELATION,
                        EntityDependencies.CARDINALITY: cardinality}
            if deprecated:
                relation[EntityDependencies.IS_DEPRECATED] = deprecated
            for sc in self.__sidecar_info:
                if sc.get(Constants.GROUP_TYPE_LABEL, '') == group and \
                        sc.get(Constants.ENTITY_TYPE_LABEL, '') == entity:
                    relation[Constants.X_SIDE_CAR] = True
            self.direct_relationships.append(relation)

    @staticmethod
    def __determine_cardinality(cumulative_path):
        cardinality = '1'
        if Constants.ITEMS in cumulative_path:
            if cumulative_path.endswith(Constants.ITEMS):
                cardinality = '*'
            else:
                instance_path = RelationshipCompositionChaser.__get_instance_path(cumulative_path)
                if instance_path.endswith('[]'):
                    cardinality = '*'
        return cardinality

    @staticmethod
    def __get_relationship_name(cumulative_path: str) -> str:
        parts = cumulative_path.split('.')
        if len(parts) == 1 and RelationshipCompositionChaser.__is_all_one_any_of_prefixed(parts[0]):
            return parts[0].split(':')[0]
        return RelationshipCompositionChaser.__get_instance_path(cumulative_path)

    @staticmethod
    def __get_instance_path(cumulative_path: str) -> str:
        schema_levels = cumulative_path.split('.')
        schema_levels.append('')  # we need to look one ahead
        instance_levels = []
        for i, part in enumerate(schema_levels):
            if part in [Constants.ALL_OF, Constants.ONE_OF, Constants.ANY_OF]:
                continue
            elif part == '':
                continue
            elif RelationshipCompositionChaser.__is_all_one_any_of_prefixed(part):
                continue
            elif part == Constants.PROPERTIES:
                if i > 0 and schema_levels[i - 1] == Constants.PROPERTIES:
                    instance_levels.append(part)  # not a schema artefact, e.g., as in GeoJSON
            elif part == Constants.ITEMS:
                instance_levels[-1] = f'{instance_levels[-1]}[]'
            else:
                instance_levels.append(part)
        return '.'.join(instance_levels)

    @staticmethod
    def __is_all_one_any_of_prefixed(part) -> bool:
        return (part.startswith(f'{Constants.ALL_OF}:') or
                part.startswith(f'{Constants.ONE_OF}:') or
                part.startswith(f'{Constants.ANY_OF}:'))

    @staticmethod
    def __make_cumulative_path(prefix: str, name: str) -> str:
        return name if not prefix else '.'.join([prefix, name])

    @staticmethod
    def __augment_all_one_any_of_cumulative_path(cumulative_path: str, title: str) -> str:
        if cumulative_path.endswith(Constants.ALL_OF) or cumulative_path.endswith(
                Constants.ONE_OF) or cumulative_path.endswith(Constants.ANY_OF):
            return f'{cumulative_path}:{title}'
        return cumulative_path

    def __in_main_schema(self) -> bool:
        return self.__entity_name == self.__current_entity_name

    def property_list(self) -> list:
        return sorted(list(self.property_set))

    def property_data_list(self) -> list:
        data_only = [x for x in self.property_set if x.startswith(Constants.SYS_DATA)]
        return sorted(data_only)
