import os
from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import Logger
from Scripts.EntityDependencies import EntityDependencies


class SchemaToIndexSchema(object):
    """This class generates the resources to be consumed by the indexer-service to optimize resources.
    All members are static"""
    JSON_PATH = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.GENERATED_FOLDER, Constants.SCHEMA_TO_INDEX_SCHEMA))
    __ENTITY_DEPENDENCIES = None
    __REFERENCE_DATA_INDEX_SCHEMA = None
    __INDEX_SCHEMA = f'{Constants.REFERENCE_DATA_GROUP_TYPE}{Constants.SEPARATOR_UNESCAPED}ReferenceDataIndexTemplate'
    __REQUIRED_INCLUDES = ['AbstractCommonResources', 'AbstractReferenceType']

    @staticmethod
    def generate_resource():
        msg = f'Creating {Constants.SCHEMA_TO_INDEX_SCHEMA}'
        if SchemaToIndexSchema.__initialize_constants():
            Logger.stage_info_push(msg, True)
            print(msg)
            s2i = SchemaToIndexSchema.__generate_schema2index_schema()
            upd = Utility.save_json(s2i, SchemaToIndexSchema.JSON_PATH)
            Logger.stage_info_pop()
            msg = f'Updated {Constants.SCHEMA_TO_INDEX_SCHEMA} successfully.' if upd \
                else f'No changes required for {Constants.SCHEMA_TO_INDEX_SCHEMA}'
            print(msg)
        else:
            Logger.log_error_or_warning(f'Error: {msg} failed.')

    @staticmethod
    def index_schema_template_kind() -> str:
        """Returns the kind suitable to index all boilerplate schemas - or '' on error"""
        SchemaToIndexSchema.__initialize_constants()
        return SchemaToIndexSchema.__REFERENCE_DATA_INDEX_SCHEMA

    @staticmethod
    def __initialize_constants() -> bool:
        if not SchemaToIndexSchema.__ENTITY_DEPENDENCIES:
            SchemaToIndexSchema.__ENTITY_DEPENDENCIES = EntityDependencies().ENTITY_DEPENDENCIES
        if not SchemaToIndexSchema.__REFERENCE_DATA_INDEX_SCHEMA:
            SchemaToIndexSchema.__REFERENCE_DATA_INDEX_SCHEMA = SchemaToIndexSchema.__get_latest_reference_data_schema()
        if not SchemaToIndexSchema.__REFERENCE_DATA_INDEX_SCHEMA:
            Logger.log_error_or_warning(f'Error creating {os.path.basename(SchemaToIndexSchema.JSON_PATH)}. '
                                        f'No {SchemaToIndexSchema.__INDEX_SCHEMA} found.')
        return SchemaToIndexSchema.__ENTITY_DEPENDENCIES and SchemaToIndexSchema.__REFERENCE_DATA_INDEX_SCHEMA

    @staticmethod
    def __get_latest_reference_data_schema() -> str:
        """This method assumes there is only one major version; returns '' if not found (=error)"""
        kind = ''
        for k, dep in SchemaToIndexSchema.__ENTITY_DEPENDENCIES.items():
            if SchemaToIndexSchema.__INDEX_SCHEMA in k and isinstance(dep, dict):
                kind = dep.get(Constants.SYS_KIND, '')
                if superseded := dep.get(Constants.SUPERSEDED_BY_LATEST, ''):
                    kind = SchemaToIndexSchema.__ENTITY_DEPENDENCIES.get(superseded, {}).get(Constants.SYS_KIND, '')
        return kind

    @staticmethod
    def __get_latest_minor_schema(dep: dict) -> str:
        """This method finds the latest minor version for the given major version as given in the dependency dep"""
        kind = dep.get(Constants.SYS_KIND, '')
        major = Constants.major_version_from_kind(kind)
        if superseded := dep.get(Constants.SUPERSEDED_BY_LATEST, ''):
            superseded_kind = SchemaToIndexSchema.__ENTITY_DEPENDENCIES.get(superseded, {}).get(Constants.SYS_KIND, '')
            superseded_major = Constants.major_version_from_kind(superseded_kind)
            if superseded_major == major:
                return superseded_kind
        if superseded := dep.get(Constants.SUPERSEDED_BY, {}):  # step-by-step tracing required
            n_dep = SchemaToIndexSchema.__ENTITY_DEPENDENCIES.get(superseded, {})
            superseded_kind = SchemaToIndexSchema.__get_latest_minor_schema(n_dep)
            superseded_major = Constants.major_version_from_kind(superseded_kind)
            if superseded_major != major:
                return kind  # give up
            return superseded_kind
        return kind

    @staticmethod
    def __generate_schema2index_schema() -> dict[str, str]:
        s2i = {}
        for k, dep in SchemaToIndexSchema.__ENTITY_DEPENDENCIES.items():
            ev = k.split(Constants.SEPARATOR_UNESCAPED)[-1]
            if kind := dep.get(Constants.SYS_KIND):
                gt = dep.get(Constants.GROUP, '')
                if gt == Constants.REFERENCE_DATA_GROUP_TYPE:
                    generated_path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.GENERATED_FOLDER, gt,
                                                      f'{ev}{Constants.JSON_EXTENSION}'))
                    if SchemaToIndexSchema.__is_boilerplate(generated_path):
                        s2i[kind] = SchemaToIndexSchema.__REFERENCE_DATA_INDEX_SCHEMA
                        continue
                elif gt not in [Constants.MASTER_DATA_GROUP_TYPE, Constants.DATASET_DATA_GROUP_TYPE,
                                Constants.WPC_GROUP_TYPE, Constants.WP_GROUP_TYPE]:
                    continue
                if index_kind := SchemaToIndexSchema.__get_latest_minor_schema(dep):
                    s2i[kind] = index_kind
        return SchemaToIndexSchema.__sort_schema2index_schema(s2i)

    @staticmethod
    def __sort_schema2index_schema(in_s2i: dict[str, str]) -> dict[str, str]:
        s2i = {}
        for key in sorted(in_s2i.keys()):
            s2i[key] = in_s2i[key]
        return s2i

    @staticmethod
    def __is_boilerplate(generated: str) -> bool:
        schema = Utility.load_json(generated)
        no_properties = 0
        d_ref_s = []
        all_ofs = schema.get(Constants.PROPERTIES, {}).get(Constants.SYS_DATA, {}).get(Constants.ALL_OF, [])
        for ao in all_ofs:
            t = ao.get(Constants.TYPE, '')
            title = ao.get(Constants.TITLE, '')
            if d_ref := ao.get(Constants.D_REF):
                d_ref_s.append(d_ref)
            if t == Constants.OBJECT and title == Constants.INDIVIDUAL_PROPERTIES:  # this block decides it
                no_properties = len(ao.get(Constants.PROPERTIES, {}))  # the length of the dictionary
        includes = SchemaToIndexSchema.__boilerplate_includes_present(d_ref_s)
        return includes and no_properties == 0

    @staticmethod
    def __boilerplate_includes_present(d_refs: []) -> bool:
        ok = len(d_refs) == 2
        if not ok:
            return ok
        for dr in d_refs:
            ok = ok and (SchemaToIndexSchema.__REQUIRED_INCLUDES[0] in dr or
                         SchemaToIndexSchema.__REQUIRED_INCLUDES[1] in dr)
        return ok