import contextlib
import os
import re
import copy
from typing import Tuple, Union


class Constants(object):
    # JSON schema keywords
    PATTERN = 'pattern'
    DEFAULT = 'default'
    D_REF = '$ref'
    D_ID = '$id'
    D_SCHEMA = '$schema'
    ITEMS = 'items'
    CONST = 'const'
    STRING = 'string'
    INTEGER = 'integer'
    NUMBER = 'number'
    BOOLEAN = 'boolean'
    NONE_TYPE = 'none'
    ALL_OF = 'allOf'
    ONE_OF = 'oneOf'
    ANY_OF = 'anyOf'
    ALL_ONE_ANY_OF = [ALL_OF, ONE_OF, ANY_OF]
    TYPE = 'type'
    OBJECT = 'object'
    ARRAY = 'array'
    BASE_TYPES = [STRING, INTEGER, NUMBER, BOOLEAN]
    # Keep below up to date with Schema Usage Guide Appendix "Reserved Property Names":
    RESERVED_PROPERTY_NAMES = ['VirtualProperties', 'AssociatedIdentities']
    FORMAT = 'format'
    EXAMPLE = 'example'
    PROPERTIES = 'properties'
    ADDITIONAL_PROPERTIES = 'additionalProperties'
    PATTERN_PROPERTIES = 'patternProperties'
    REQUIRED = 'required'
    TITLE = 'title'
    DESCRIPTION = 'description'
    URL = 'url'
    ENUM = 'enum'
    NAME = 'name'
    VERSION = 'version'
    GROUP = 'group'
    #
    JSON_EXTENSION = '.json'
    EXCEL_EXTENSION = '.xlsx'
    UTF8 = 'utf-8'
    SCHEMA_ROOT = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
    TEMPLATE = 'Template.json'
    TEMPLATES_FOLDER = ['Templates']
    SCRIPTS_TEMPLATES_FOLDER = ['Templates', '_TemplatesUsedByScripts']
    GENERATED_FOLDER = ['Generated']
    AUTHORING_FOLDER = ['Authoring']
    PUBLISHED_FOLDER = ['Published']
    PROPOSALS_FOLDER = ['Proposals']
    MANIFESTS_FOLDER = ['Manifests']
    EXAMPLES_FOLDER = ['Examples']
    DDMS_FOOTPRINT_CACHE_FOLDER = ['_doc', '_DDMS', 'Cache']
    DDMS_FOOTPRINT_INVENTORY_FILE = os.path.join(SCHEMA_ROOT, '_doc', '_DDMS', 'DdmsFootprintInventory.json')
    CHANGE_LOGS = 'ChangeLogs'
    SCHEMA_UPGRADE_RESOURCES = 'SchemaUpgradeResources'
    SCHEMA_UPGRADE_RESOURCES_FOLDER = str(os.path.join(SCHEMA_ROOT, SCHEMA_UPGRADE_RESOURCES))
    SCHEMA_UPGRADE_KNOWN_ERRORS = 'KnownValidationErrors.json'
    # Reference Value Workbook Cell Tags:
    UNPACK_JSON = 'UNPACK_JSON:'
    UNPACK_LOOK_UP_JSON = 'UNPACK_LOOKUP_JSON:'
    SCRIPTS = 'Scripts'
    REFERENCE_VALUES = 'ReferenceValues'
    REFERENCE_VALUES_REPO = os.path.join(SCHEMA_ROOT, REFERENCE_VALUES)
    REFERENCE_VALUES_RESOURCES = 'Resources'
    REFERENCE_DATA_WITHOUT_VALUES = ['IndexPropertyPathConfiguration', 'QualityDataRuleSet']
    WORKED_EXAMPLES_FOLDER = ['Examples', 'WorkedExamples']
    WORKED_EXAMPLES_GUIDE_FOLDER = [*WORKED_EXAMPLES_FOLDER, '_Guide']
    GUIDES = 'Guides'
    MIGRATION_FOLDER = [GUIDES, 'MigrationGuides']
    OSDU_STANDARD_RECORDS = 'OsduStandardRecords'
    PROPOSAL_TEMPLATE = 'Proposals_Template.xlsx'
    ER_FOLDER = ['E-R']
    DIAGRAMS_FOLDER = '_diagrams'
    FRAGMENT_RELATIONS = 'FragmentRelations'
    CHANGE_REPORTS_FOLDER = '_ChangeReports'
    CHANGE_REPORT_PREFIX = 'ChangeReport'
    GEO_JSON_FEATURES = 'features'
    GEO_JSON_OSDU_PROPERTIES = 'GeoJsonWithOsduProperties'
    ANY_CRS_GEO_JSON_OSDU_PROPERTIES = 'AnyCrsGeoJsonWithOsduProperties'
    RESOURCES = 'AbstractSystemProperties.1.0.0.json'
    ABSTRACT_COMMON_RESOURCES = 'AbstractCommonResources'
    ABSTRACT_REFERENCE_DATA = 'AbstractReferenceType'
    ABSTRACT_MASTER = 'AbstractMaster'
    ABSTRACT_FACILITY = 'AbstractFacility'
    ABSTRACT_PROJECT = 'AbstractProject'
    ABSTRACT_WPC_GROUP_TYPE = 'AbstractWPCGroupType'
    ABSTRACT_WORK_PRODUCT_COMPONENT = 'AbstractWorkProductComponent'
    ABSTRACT_WPC_ACTIVITY = 'AbstractWPCActivity'
    ABSTRACT_PROJECT_ACTIVITY = 'AbstractProjectActivity'
    ABSTRACT_DATASET = 'AbstractDataset'
    ABSTRACT_FILE = 'AbstractFile'
    ABSTRACT_FILE_COLLECTION = 'AbstractFileCollection'
    ABSTRACT_COMMON_RESOURCES_DEFAULT_VERSION = 'AbstractCommonResources.1.0.0'
    DOCUMENTATION_EXCEPTIONS = {
        ABSTRACT_COMMON_RESOURCES_DEFAULT_VERSION: {
            'ResourceSecurityClassification': {
                DESCRIPTION: 'DEPRECATED: This security classification is merely decorative; '
                             'the security classification associated to the legal.legaltags[] '
                             'is evaluated by platform services instead.'}}}
    LICENSE_TEXT = 'License.txt'
    SLIM_MASTER_TYPES = ['ReferencePoint', 'ChainedReferencePoint']
    LICENSE_KEY = 'x-osdu-license'
    SYS_ID = 'id'
    SYS_KIND = 'kind'
    SYS_DATA = 'data'
    SYS_LEGAL = 'legal'
    SYS_ACL = 'acl'
    SYS_META = 'meta'
    INACTIVE_INDICATOR = 'InactiveIndicator'
    GROUP_TYPES = [
        'master-data',
        'work-product',
        'work-product-component',
        'reference-data',
        'data-collection',
        'dataset',
        'type',
        'nested',
        'nested-allOf',
        'content',
        'index'
    ]
    MIXED_GROUP_TYPES = 'Entity-derived group-type'
    MASTER_DATA_GROUP_TYPE = GROUP_TYPES[0]
    WP_GROUP_TYPE = GROUP_TYPES[1]
    WPC_GROUP_TYPE = GROUP_TYPES[2]
    REFERENCE_DATA_GROUP_TYPE = GROUP_TYPES[3]  # watch that reference-data stays
    DATA_COLLECTION = GROUP_TYPES[4]
    DATASET_DATA_GROUP_TYPE = GROUP_TYPES[5]  # watch that dataset stays
    TYPE_GROUP_TYPE = GROUP_TYPES[6]
    NESTED = GROUP_TYPES[7]  # watch that nested stays
    NESTED_ALL_OF = GROUP_TYPES[8]  # watch that nested stays
    CONTENT = GROUP_TYPES[9]
    INDEX = GROUP_TYPES[10]
    # special group-type
    ABSTRACT = 'abstract'
    MANIFEST = 'manifest'
    EXCEPTIONAL_GROUP_TYPES = [CONTENT, INDEX]
    NO_SYSTEM_PROPERTIES_GROUP_TYPES = [ABSTRACT, MANIFEST, DATA_COLLECTION,
                                        CONTENT, INDEX]  # they are NOT group-types having system properties!
    REF_DATA_SCHEMA_WORKBOOK_PREFIX = 'schema-'
    SIDE_CAR = 'SideCar'
    GENERIC = 'Generic'
    NESTED_OPTIONS = [NESTED, NESTED_ALL_OF]
    ANY_OBJECT = 'AnyObject'
    ANY_GROUP = 'any-group-type'
    EMPTY_OBJECT = {'type': 'object'}
    DEPENDENCIES = 'DependenciesAndRelationships.json'
    REF_VALUE_INGESTION_SEQUENCE = 'ReferenceValueTypeDependencies.json'
    MERGED_MANIFESTS = 'MergedManifests'
    MERGED_MANIFEST = 'MergedManifest'
    COMPONENTS = 'Components'
    SUPERSEDED_BY = 'superseded_by'
    SUPERSEDED_BY_LATEST = 'superseded_by_latest'
    SCHEMA_STATUS_SETTINGS = 'SchemaStatus.json'
    SCHEMA_TO_INDEX_SCHEMA = 'SchemaToIndexSchema.json'
    PROPOSAL_TEMPLATE_JSON = 'Proposals_Template.json'
    TO_SKIP_IN_GENERATED = [SCHEMA_STATUS_SETTINGS, SCHEMA_TO_INDEX_SCHEMA, PROPOSAL_TEMPLATE_JSON]
    TYPE_MANIFESTS = '{}.Manifests.json'
    REFERENCE_VALUES_FOLDER = ['Generated', 'reference-values']
    DICTIONARY_EXT = '.dictionary'
    DICTIONARY = 'osdu-spelling' + DICTIONARY_EXT
    DICTIONARY_NEW_WORDS_EXT = '.new' + DICTIONARY_EXT
    SPELLING_ERROR_REPORT = 'osdu-spelling-error-report.txt'
    INDIVIDUAL_PROPERTIES = 'IndividualProperties'
    EXTENSION_PROPERTIES = 'ExtensionProperties'
    STRING_FORMATS = ['date-time', 'date', 'time', 'email', 'idn-email', 'hostname', 'idn-hostname', 'ipv4', 'ipv6',
                      'uri', 'uri-reference', 'iri', 'iri-reference', 'uri-template', 'json-pointer',
                      'relative-json-pointer', 'regex']
    HASH_DEFINITIONS = '#/definitions/'
    DEFINITIONS = 'definitions'
    SRN_NAMESPACE_PREFIX = 'namespace'
    SRN_NAMESPACE_PREFIX_P = '^[\\w\\-\\.]+'
    SLASH_SEPARATOR = '\\-\\-'
    SEPARATOR_UNESCAPED = '--'
    ANY_PATTERN = '[\\w\\-\\.\\:\\%]+'
    ANY_VERSION_OR_NONE = '[0-9]*$'
    ANY_VERSION = '[0-9]+$'
    ANY_GROUP_PATTERN = '[\\w\\-\\.]+'
    ANY_ENTITY_PATTERN = ANY_GROUP_PATTERN
    ANY_GROUP_ENTITY_PATTERN_PREFIX = '[\\w\\-\\.]*'
    ANY_KIND_PATTERN = '^[\\w\\-\\.]+:[\\w\\-\\.]+:[\\w\\-\\.]+:[0-9]+.[0-9]+.[0-9]+$'
    ANY_KIND_PATTERN_OPT_SEMVER = '^[\\w\\-\\.]+:[\\w\\-\\.]+:[\\w\\-\\.]+:([0-9]+)?(\\.)?([0-9]+)?(\\.)?([0-9]+)?$'
    ANY_KIND_PATTERN_MAJ_SEMVER = '^[\\w\\-\\.]+:[\\w\\-\\.]+:[\\w\\-\\.]+:[0-9]+.$'
    ANY_REFERENCE_DATA_KIND = '^[\\w\\-\\.]+:[\\w\\-\\.]+:reference-data--[\\w\\-\\.]+:([0-9]+)?(.[0-9]+)?(.[0-9]+)?$'
    ANY_REFERENCE_DATA_RECORD_ID = '^[\\w\\-\\.]+:reference-data\\-\\-[\\w\\-\\.]+:[\\w\\-\\.\\:\\%]+:[0-9]*$'
    __KIND_PATTERN_RE = re.compile(r'^([\w\-\.]+):([\w\-\.]+):([\w\-\.]+):([0-9]+)\.([0-9]+)\.([0-9]+)$')
    __FILE_PATTERN_RE = re.compile(r'^([\w\-\.]+).([0-9]+)\.([0-9]+)\.([0-9]+)$')
    WILDCARD = '*'
    CARDINALITY_MANY = WILDCARD
    SURROGATE_KEY = '(surrogate-key:.+|'
    ANY_NUMBER_PATTERN = '^[0-9]+$'
    ANY_RECORD_ID_PATTERN = ':'.join([SRN_NAMESPACE_PREFIX_P, ANY_ENTITY_PATTERN, ANY_PATTERN, ANY_VERSION_OR_NONE])
    ANY_RECORD_ID_COMPILED = re.compile(ANY_RECORD_ID_PATTERN)
    GROUP_TYPE_LABEL = 'GroupType'
    ENTITY_TYPE_LABEL = 'EntityType'
    SIDE_CAR_TO_REF = 'SideCarToPropertyName'
    DOLLAR_ID = 'https://schema.osdu.opengroup.org/json/{}/{}.{}.json'
    COMMUNITY_RESOURCES = 'https://community.opengroup.org/osdu/data/data-definitions/-/tree' \
                          '/master/SchemaRegistrationResources/shared-schemas/osdu/'
    COMMUNITY_RESOURCES_RELATIVE = '../../SchemaRegistrationResources/shared-schemas/osdu/'
    SCHEMA_FILE_NAME = '{}.{}.json'
    JSON_SCHEMA_VERSION = "http://json-schema.org/draft-07/schema#"
    DUMMY_DATA_BLOCK = {TYPE: OBJECT,
                        DESCRIPTION: "The data block containing the kind-specific payload. The actual schema "
                                     "is defined by the 'kind', resolvable via the Schema Service."}
    DEPRECATED = 'DEPRECATED'
    SUPERSEDING = 'SupersedingKind'
    AUTHORITY_VARIABLE = '{{schema-authority}}'
    # Manifest constants
    LEGAL_TAGS = ['{{LEGAL_TAG}}']
    OTHER_RELEVANT_COUNTRIES = [
        '{{ISO_3166_ALPHA_2_CODE}}']  # same as in reference-values repository (ManifestGenerator.py)
    MANIFEST_NAMESPACE = 'osdu'  # Namespace or authority
    WKS = 'wks'
    OSDU_WKS = f'{MANIFEST_NAMESPACE}:{WKS}:'
    MANIFEST_SRN_NAMESPACE = '{{NAMESPACE}}'  # same as in reference-values repository (ManifestGenerator.py)
    DEFAULT_AUTHORITY = ['OSDU']
    DEFAULT_SRN_NAMESPACE = 'namespace'
    DEFAULT_KIND_AUTHORITY = 'osdu'
    SYSTEM_PROPERTIES_KIND = 'schema-namespace:source-context:entity-type:0.0.0'  # exception, acting as a pseudo kind
    SYSTEM_PROPERTIES_KIND_SCHEMA = 'osdu:wks:AbstractSystemProperties:1.0.0'  # schema kind for the above
    DATA_COLLECTION_KIND = '{}:{}:DataCollection'.format(DEFAULT_KIND_AUTHORITY, WKS)
    MANIFEST_KIND = '{}:{}:Manifest'.format(DEFAULT_KIND_AUTHORITY, WKS)
    DATA_OWNERS_GROUP = '{{DATA_OWNERS_GROUP}}'
    DATA_VIEWERS_GROUP = '{{DATA_VIEWERS_GROUP}}'
    # JSON extension tags
    OSDU_FOR_TAG = 'x-osdu-frame-of-reference'
    OSDU_RELATIONSHIP = 'x-osdu-relationship'
    OSDU_DERIVED_TAG = 'x-osdu-is-derived'
    OSDU_INDEXING_TAG = 'x-osdu-indexing'
    INDEXER_DEFAULT_HINT = '{"type":"object"}'
    OSDU_REVIEW_STATUS = 'x-osdu-review-status'
    OSDU_ATTRIBUTION_AUTHORITY = 'x-osdu-attribution-authority'
    OSDU_ATTRIBUTION_PUBLICATION = 'x-osdu-attribution-publication'
    OSDU_ATTRIBUTION_REVISION = 'x-osdu-attribution-revision'
    OSDU_EXISTING_STANDARD = 'x-osdu-existing-standard'
    OSDU_VIRTUAL_PROPERTIES = 'x-osdu-virtual-properties'
    X_GOVERNANCE_MODEL = 'x-osdu-governance-model'
    X_GOVERNANCE_AUTHORITIES = 'x-osdu-governance-authorities'
    X_COMMON_RESOURCES_VERSION = 'x-osdu-common-resources-version'
    X_NATURAL_KEY = 'x-osdu-natural-key'
    X_SCHEMA_SOURCE = 'x-osdu-schema-source'
    X_INHERITING_FROM = 'x-osdu-inheriting-from-kind'
    X_SUPPORTED_FORMATS = 'x-osdu-supported-file-formats'
    X_OSDU_SUPERSEDING_KIND = 'x-osdu-superseding-kind'
    X_SIDE_CAR = 'x-osdu-side-car-type-to'
    ABSTRACT_SPATIAL_LOCATION = 'AbstractSpatialLocation'
    # ABSTRACTIONS is for schema generation; only add new abstractions (not existing ones)
    ABSTRACTIONS = {ABSTRACT_WPC_ACTIVITY: 'Activity',
                    ABSTRACT_PROJECT_ACTIVITY: 'Activity',
                    ABSTRACT_REFERENCE_DATA: 'ReferenceType',
                    ABSTRACT_WPC_GROUP_TYPE: 'WorkProductComponent',
                    ABSTRACT_PROJECT: 'Project',
                    ABSTRACT_DATASET: 'Dataset',
                    ABSTRACT_FILE: 'File',
                    ABSTRACT_FILE_COLLECTION: 'FileCollection'}  # they don't necessarily exist as type
    WORKBOOK_ARRAY_SEPARATOR = '|'
    PROPOSAL_SPECULATIVE_PROPERTY_CREATION = False  # this is not a constant, set by OsduSchemaComposer arguments
    MANIFEST_REF_DATA = 'ReferenceData'
    SCHEMA_STATUS_PUBLISHED = 'PUBLISHED'
    SCHEMA_STATUS_DEVELOPMENT = 'DEVELOPMENT'
    COL_SEP = '|'
    MASTER_DATA_FACILITY = 'master-data/Facility'
    MASTER_DATA_PROJECT = 'master-data/Project'
    MASTER_DATA_SIDE_CAR = 'master-data/SideCar'
    VIRTUAL_DEFAULT_NAME = 'data.VirtualProperties.DefaultName'
    VIRTUAL_DEFAULT_LOCATION = 'data.VirtualProperties.DefaultLocation'
    VIRTUAL_PRIORITY = 'priority'
    PATH = 'path'
    RELATIVE_PATH = 'relative_path'
    # exceptional reference-value workbook
    OSDU_CRS_CT_CATALOG_XLS = 'CRS_CT_EBCRS_list_OSDU.xlsx'
    ALL_REFERENCE_VALUES_WB = 'AllReferenceValues.xlsx'
    ALL_REFERENCE_VALUES_WB_PATH = str(os.path.join(SCHEMA_ROOT, REFERENCE_VALUES, *MANIFESTS_FOLDER,
                                                    ALL_REFERENCE_VALUES_WB))
    ALL_ENTITIES_PROPERTIES_WB = 'AllEntitiesProperties.xlsx'
    ALL_ENTITIES_PROPERTIES_WB_PATH = str(os.path.join(SCHEMA_ROOT, *ER_FOLDER, ALL_ENTITIES_PROPERTIES_WB))
    # Exception property names
    JOLT_CONFIGURATIONS = 'JoltConfigurations'
    EXPECTED = 'ExpectedResults'
    # frequently used
    README_MD = 'README.md'
    TOC_ANCHOR = '<a name="TOC"></a>'
    BACK_TO_TOC = '[Back to TOC](#TOC)'
    ARROW_LINK = '&rarr; [{}]({})'
    STRIKE = '~~'
    # OSDU Community mirror URL
    MEMBER_PROPOSALS_URL = 'https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/' \
                           'schema/-/tree/master/Proposals/'
    LOAD_PATH = ['SchemaRegistrationResources', 'shared-schemas', 'osdu']
    LOAD_RELATIVE_PATH = 'relativePath'
    LOAD_SEQUENCE = 'load_sequence.1.0.0.json'  # schema registration resource file - containing all schemas
    REPORT_COLUMNS = ['Cumulative Name', 'Parent Type', 'Value Type', 'Required?', 'Title', 'Description', 'Pattern',
                      'Format', 'Frame of Reference', 'Indexing hint', 'Derived', 'Natural key', 'Example']
    # Milestone related constants
    MILESTONE_STATE_FILE = os.path.join(SCHEMA_ROOT, '_doc', '_MilestoneSettings.json')
    MILESTONE_TYPES = ['Incremental Milestone', 'Platform Milestone']
    MILESTONE_STATE = {}
    MILESTONE_NEXT_NAME = ''
    MILESTONE_NEXT_TAG = ''
    MILESTONE_LAST_DATE = ''

    @staticmethod
    def create_virtual_property_structure(p_type: str, priority: list) -> dict:
        return {Constants.TYPE: p_type, Constants.VIRTUAL_PRIORITY: priority}

    @staticmethod
    def parse_virtual_property_dict(v_property: dict) -> Tuple[str, list]:
        if not isinstance(v_property, dict):
            return Constants.OBJECT, []
        p_type = v_property.get(Constants.TYPE, Constants.OBJECT)
        priorities = v_property.get(Constants.VIRTUAL_PRIORITY, [])
        return p_type, priorities

    @staticmethod
    def skip_this(entity: str) -> bool:
        return (entity.startswith('ProposalTest') or
                f'{entity}{Constants.JSON_EXTENSION}' in Constants.TO_SKIP_IN_GENERATED)

    @staticmethod
    def create_pattern(group_type: str, entity_type: str) -> str:
        if group_type == Constants.WILDCARD and entity_type == Constants.WILDCARD:
            type_expression = Constants.ANY_GROUP_PATTERN
        else:
            if group_type == Constants.WILDCARD:
                group_type = Constants.ANY_GROUP_PATTERN
            else:  # incoming *
                group_type = group_type.replace(Constants.WILDCARD, Constants.ANY_GROUP_ENTITY_PATTERN_PREFIX)
            if entity_type == Constants.WILDCARD:
                entity_type = Constants.ANY_ENTITY_PATTERN
            else:  # incoming *
                entity_type = entity_type.replace(Constants.WILDCARD, Constants.ANY_GROUP_ENTITY_PATTERN_PREFIX)

            type_expression = Constants.de_multiplex(group_type, entity_type)

        fmt = Constants.SRN_NAMESPACE_PREFIX_P + ':{}:' + Constants.ANY_PATTERN + ':' + Constants.ANY_VERSION_OR_NONE
        return fmt.format(type_expression)

    @staticmethod
    def unpack_pattern_to_type_list(in_pattern: Union[str, None]) -> list[str]:
        """Given a regex pattern string or None :return a list of group-type--EntityType list"""
        group_types, entity_types = Constants.unpack_pattern(in_pattern)
        result = []
        for i, gt in enumerate(group_types):
            result.append(f'{gt}{Constants.SEPARATOR_UNESCAPED}{entity_types[i]}')
        return result

    @staticmethod
    def unpack_pattern(in_pattern: Union[str, None]) -> Tuple[list, list]:
        """in_patter None or pattern
        :returns Tuple[group_types[], entity_types[]] or empty lists"""
        group_types = []
        entity_types = []
        if in_pattern is None or in_pattern in [Constants.ANY_KIND_PATTERN,
                                                Constants.ANY_REFERENCE_DATA_KIND,
                                                Constants.ANY_KIND_PATTERN_OPT_SEMVER,
                                                Constants.ANY_KIND_PATTERN_MAJ_SEMVER]:
            return group_types, entity_types
        elif in_pattern == Constants.ANY_RECORD_ID_PATTERN:
            group_types.append(Constants.ANY_GROUP)
            entity_types.append(Constants.ANY_OBJECT)
            return group_types, entity_types
        pattern = Constants.__remove_standard_elements(in_pattern)
        if pattern not in [in_pattern, Constants.ANY_KIND_PATTERN]:
            if pattern.startswith('(') and pattern.endswith(')'):
                pattern = pattern.replace('(', '').replace(')', '')
                for item in pattern.split(Constants.WORKBOOK_ARRAY_SEPARATOR):
                    group_types.append(Constants.__handle_wildcards(item, 0))
                    entity_types.append(Constants.__handle_wildcards(item, -1))
            elif Constants.WORKBOOK_ARRAY_SEPARATOR not in pattern:
                group_types.append(Constants.__handle_wildcards(pattern, 0))
                entity_types.append(Constants.__handle_wildcards(pattern, -1))
            elif Constants.SLASH_SEPARATOR in pattern:
                group_types = Constants.__split_group_or_entity_options(pattern, 0)
                entity_types = Constants.__split_group_or_entity_options(pattern, -1)
                group_types, entity_types = Constants.__force_equal_length(group_types, entity_types)
        return group_types, entity_types

    @staticmethod
    def __force_equal_length(group_types: list, entity_types: list) -> Tuple[list, list]:
        if len(group_types) < len(entity_types):
            g = group_types[0] if group_types else Constants.ANY_GROUP
            group_types.clear()
            group_types = [g] * len(entity_types)
        else:
            e = entity_types[0] if entity_types else Constants.ANY_OBJECT
            entity_types.clear()
            entity_types = [e] * len(group_types)
        return group_types, entity_types

    @staticmethod
    def __remove_standard_elements(pattern: str) -> str:
        if Constants.SURROGATE_KEY in pattern:  # SURROGATE_KEY  '(surrogate-key:.+|'
            pattern = pattern.replace(Constants.SURROGATE_KEY, '').replace(')$', '$')
        return pattern.replace(f'{Constants.SRN_NAMESPACE_PREFIX_P}:', '').replace(
            f':{Constants.ANY_PATTERN}:{Constants.ANY_VERSION_OR_NONE}', '')

    @staticmethod
    def __handle_wildcards(entity_type: str, part: int) -> str:
        any_values = [Constants.ANY_GROUP, Constants.ANY_OBJECT]
        element = entity_type.split(Constants.SLASH_SEPARATOR)[part]
        element = element.replace(f':{Constants.ANY_PATTERN}:{Constants.ANY_VERSION_OR_NONE}', '')
        element = element.replace(f':{Constants.ANY_PATTERN}:{Constants.ANY_VERSION}', '')
        element = element.replace(Constants.ANY_GROUP_ENTITY_PATTERN_PREFIX, Constants.WILDCARD)
        element = element.replace(Constants.ANY_GROUP_PATTERN, any_values[part])
        return element

    @staticmethod
    def __split_group_or_entity_options(pattern: str, part: int) -> list:
        items = []
        pattern = pattern.split(Constants.SLASH_SEPARATOR)[part]
        if pattern.startswith('(') and pattern.endswith(')'):
            pattern = pattern.replace('(', '').replace(')', '')
            items.extend(
                Constants.__handle_wildcards(item, part)
                for item in pattern.split(Constants.WORKBOOK_ARRAY_SEPARATOR)
            )

        else:
            items.append(Constants.__handle_wildcards(pattern, part))
        return items

    @staticmethod
    def de_multiplex(group_type: str, entity_type: str) -> str:
        ng = group_type.count(Constants.WORKBOOK_ARRAY_SEPARATOR)
        ne = entity_type.count(Constants.WORKBOOK_ARRAY_SEPARATOR)
        if ng <= 0 and ne <= 0:
            return group_type + Constants.SLASH_SEPARATOR + entity_type
        options = []
        n = max(ng, ne) + 1
        lg = group_type.split(Constants.WORKBOOK_ARRAY_SEPARATOR)
        le = entity_type.split(Constants.WORKBOOK_ARRAY_SEPARATOR)
        for i in range(n):
            g = lg[-1] if i >= len(lg) else lg[i]
            e = le[-1] if i >= len(le) else le[i]
            options.append(g + Constants.SLASH_SEPARATOR + e)
        return f'({Constants.WORKBOOK_ARRAY_SEPARATOR.join(options)})'

    @staticmethod
    def create_dollar_ref(group_type, entity_type):
        fmt = '../{}/{}'
        return fmt.format(group_type, entity_type)

    @staticmethod
    def create_relationship_decoration(pattern: str) -> Union[list, None]:
        decoration = None
        groups, entities = Constants.unpack_pattern(pattern)
        if len(groups) > 0 and len(entities) > 0:
            decoration = []
            for i, entity in enumerate(entities):  # the arrays have the same length
                element = {}
                group_type = groups[i]
                if group_type != Constants.ANY_GROUP:
                    element[Constants.GROUP_TYPE_LABEL] = group_type
                    if entity != Constants.ANY_OBJECT:
                        element[Constants.ENTITY_TYPE_LABEL] = entity
                elif entity != Constants.ANY_OBJECT:
                    element[Constants.ENTITY_TYPE_LABEL] = entity
                if element:
                    decoration.append(copy.deepcopy(element))
        return decoration

    @staticmethod
    def get_overview_readme_path():
        return os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, Constants.README_MD)

    @staticmethod
    def get_superseded_readme_path():
        return os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, 'SupersededREADME.md')

    @staticmethod
    def get_ppdm_lists_report_path():
        return os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, 'PPDM_Lists_Report.md')

    @staticmethod
    def get_manifest_report() -> str:
        return str(os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES, *Constants.MANIFESTS_FOLDER,
                                Constants.README_MD))

    @staticmethod
    def formatted_comma_separated_list(schema: dict) -> str:
        if Constants.X_SUPPORTED_FORMATS in schema:
            formats = [f'`{fmt}`' for fmt in schema[Constants.X_SUPPORTED_FORMATS]]
            return ', '.join(formats)
        return ''

    @staticmethod
    def is_schema_a_reference_data_type(schema: dict) -> bool:
        with contextlib.suppress(KeyError):
            for prp in schema[Constants.PROPERTIES][Constants.SYS_DATA][Constants.ALL_OF]:
                if Constants.D_REF in prp and Constants.ABSTRACT_REFERENCE_DATA in prp[Constants.D_REF]:
                    return True
        return False

    @staticmethod
    def get_group_type(schema: dict) -> str:
        with contextlib.suppress(KeyError):
            kind = schema[Constants.X_SCHEMA_SOURCE]
            if Constants.SEPARATOR_UNESCAPED in kind.split(':')[2]:
                return kind.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[0]
        return ''

    @staticmethod
    def get_entity_type(schema: dict) -> str:
        with contextlib.suppress(KeyError):
            kind = schema[Constants.X_SCHEMA_SOURCE]
            return kind.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[1] \
                if Constants.SEPARATOR_UNESCAPED in kind.split(':')[2] \
                else kind.split(':')[2]
        return ''

    @staticmethod
    def get_semantic_version(schema: dict) -> str:
        with contextlib.suppress(KeyError):
            kind = schema[Constants.X_SCHEMA_SOURCE]
            return kind.split(':')[3]
        return ''

    @staticmethod
    def get_kind(schema: dict) -> str:
        with contextlib.suppress(KeyError):
            return schema[Constants.X_SCHEMA_SOURCE]
        return ''

    @staticmethod
    def is_storage_kind(schema: dict) -> bool:
        with contextlib.suppress(KeyError):
            group = Constants.get_group_type(schema)
            if group != '':
                return group not in Constants.NO_SYSTEM_PROPERTIES_GROUP_TYPES
        return False

    @staticmethod
    def get_governance_model(schema: dict) -> str:
        if Constants.is_schema_a_reference_data_type(schema):
            with contextlib.suppress(KeyError):
                return schema.get(Constants.X_GOVERNANCE_MODEL, 'LOCAL')
        return ''

    @staticmethod
    def get_governance_authorities(schema: dict) -> list:
        with contextlib.suppress(KeyError):
            kind = Constants.get_kind(schema)
            group = Constants.get_group_type(schema)
            generic = f'{Constants.DEFAULT_KIND_AUTHORITY}:{Constants.WKS}:{group}{Constants.SEPARATOR_UNESCAPED}'

            generic += Constants.get_generic_entity_name_for_group_type(group)
            if Constants.is_storage_kind(schema) and not kind.startswith(generic):
                return schema.get(Constants.X_GOVERNANCE_AUTHORITIES, Constants.DEFAULT_AUTHORITY)
            elif kind.startswith(Constants.DATA_COLLECTION_KIND) or kind.startswith(Constants.MANIFEST_KIND):
                return Constants.DEFAULT_AUTHORITY
        return []

    @staticmethod
    def get_generic_entity_name_for_group_type(group: str) -> str:
        generic = 'Generic'
        for part in group.split('-'):
            generic += part.title()
        return generic

    @staticmethod
    def entity_name_from_entity_version(entity_version: str) -> str:
        parts = entity_version.split(Constants.SEPARATOR_UNESCAPED)[-1].split('.')
        return '.'.join(parts[:-3]) if len(parts) > 3 else entity_version

    @staticmethod
    def group_types_supporting_group_type_migration(group_type1: str, group_type2: str) -> bool:
        supported = [Constants.MASTER_DATA_GROUP_TYPE, Constants.WPC_GROUP_TYPE]
        return group_type1 in supported and group_type2 in supported

    @staticmethod
    def kind_to_entity_name(kind: str) -> str:
        if matches := Constants.__KIND_PATTERN_RE.findall(kind):
            if len(matches[0]) == 6:
                return matches[0][2].split(Constants.SEPARATOR_UNESCAPED)[-1]
        return ''

    @staticmethod
    def kind_to_entity_dependency_key(kind: str) -> str:
        if matches := Constants.__KIND_PATTERN_RE.findall(kind):
            et = matches[0][2]
            gt = '' if Constants.SEPARATOR_UNESCAPED in et else f'{Constants.ABSTRACT}{Constants.SEPARATOR_UNESCAPED}'
            rest = '.'.join(matches[0][2:])
            return f'{gt}{rest}'
        return ''

    @staticmethod
    def kind_from_entity_version(entity_version: str) -> str:
        """given a key into the EntityDependencies dictionary :return the corresponding schema kind or '' on error"""
        evp = entity_version.split(Constants.SEPARATOR_UNESCAPED, maxsplit=1)
        path = os.path.sep.join(evp)
        if not path.endswith(Constants.JSON_EXTENSION):
            path += Constants.JSON_EXTENSION
        return Constants.__entity_or_kind(path, 'kind')

    @staticmethod
    def entity_version_from_kind(kind: str) -> str:
        """given a kind, return the semantic versioned entity-name (without group-type) in file name notation
        (: replaced by .)"""
        if matches := Constants.__KIND_PATTERN_RE.findall(kind):
            if len(matches[0]) == 6:
                return '.'.join(matches[0][2:]).split(Constants.SEPARATOR_UNESCAPED)[-1]
        entity_type = kind.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[-1]
        version = kind.split(':')[3]
        return f'{entity_type}.{version}'

    @staticmethod
    def kind_to_parts(kind: str) -> Tuple[str, str, str, str, str, str]:
        """split a kind into schema-authority, schema-kind, group-type--EntityType, major, minor, patch.
        If the kind is not recognized 6 empty strings are returned"""
        if matches := Constants.__KIND_PATTERN_RE.findall(kind):
            if len(matches[0]) == 6:
                return matches[0][0], matches[0][1], matches[0][2], matches[0][3], matches[0][4], matches[0][5]
        return '', '', '', '', '', ''

    @staticmethod
    def path_to_kind(path: str) -> str:
        """kind means 'osdu:wks:group-type--EntityType:SemVersion';
         path must have a file extension and at least have the next directory included in the path.
         On error, an empty string is returned"""
        return Constants.__entity_or_kind(path, 'kind')

    @staticmethod
    def path_to_entity_dependency_key(path: str) -> str:
        """entity_dependency_key means 'group-type--EntityType.SemVersion';
         path must have a file extension and at least have the next directory included in the path.
         On error, an empty string is returned"""
        return Constants.__entity_or_kind(path, 'entity')

    @staticmethod
    def __entity_or_kind(path: str, what: str) -> str:
        sep = ':' if what == 'kind' else '.'
        pfx = f'{Constants.OSDU_WKS}' if what == 'kind' else ''
        base_name = os.path.splitext(os.path.basename(path))[0]
        if matches := Constants.__FILE_PATTERN_RE.findall(base_name):
            if len(matches[0]) == 4:
                en = matches[0][0]
                sv = '.'.join(matches[0][1:])
                gt = os.path.basename(os.path.dirname(path))
                if gt in [*Constants.GROUP_TYPES, Constants.ABSTRACT, Constants.MANIFEST]:
                    et = en if gt == Constants.ABSTRACT and what == 'kind' \
                        else f'{gt}{Constants.SEPARATOR_UNESCAPED}{en}'
                    return f'{pfx}{et}{sep}{sv}'
        return ''

    @staticmethod
    def major_version_from_kind(kind: str) -> str:
        if kind == Constants.SYSTEM_PROPERTIES_KIND:
            return '1'
        return kind.split(':')[-1].split('.')[0]

    @staticmethod
    def doc_abstractions() -> dict:
        abstractions = copy.deepcopy(Constants.ABSTRACTIONS)
        abstractions[Constants.ABSTRACT_MASTER] = 'MasterData'
        abstractions[Constants.ABSTRACT_WORK_PRODUCT_COMPONENT] = 'WorkProductComponent'
        abstractions[Constants.ABSTRACT_COMMON_RESOURCES] = 'CommonResources'
        return abstractions

    @staticmethod
    def make_generic_group_type_entity_name(group_type: str) -> str:
        name = ''.join(part.title() for part in group_type.split('-'))
        return Constants.GENERIC + name

    @staticmethod
    def generic_group_type_entity_names() -> list[str]:
        return [Constants.make_generic_group_type_entity_name(gt) for gt in [Constants.MASTER_DATA_GROUP_TYPE,
                                                                             Constants.DATASET_DATA_GROUP_TYPE,
                                                                             Constants.REFERENCE_DATA_GROUP_TYPE,
                                                                             Constants.WP_GROUP_TYPE,
                                                                             Constants.WPC_GROUP_TYPE]]

    @staticmethod
    def is_generic_entity_type(kind_or_entity_name: str) -> bool:
        if ':' in kind_or_entity_name:
            entity_name = Constants.kind_to_entity_name(kind_or_entity_name)
        else:
            entity_name = Constants.entity_name_from_entity_version(kind_or_entity_name)
        return entity_name in Constants.generic_group_type_entity_names()

    @staticmethod
    def get_proposal_path(path: str) -> Union[str, None]:
        if path.endswith(Constants.EXCEL_EXTENSION):
            return path  # we are done
        base_name = os.path.splitext(os.path.basename(path))[0]
        group_type = os.path.basename(os.path.dirname(path))
        xls_path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.PROPOSALS_FOLDER, group_type,
                                    f'{base_name}{Constants.EXCEL_EXTENSION}'))
        return xls_path if os.path.isfile(xls_path) else None

    @staticmethod
    def get_generated_path(path: str) -> str:
        fn = os.path.basename(os.path.splitext(path)[0])
        gt = os.path.basename(os.path.dirname(path))
        if gt == Constants.REFERENCE_DATA_GROUP_TYPE and fn.startswith(Constants.REF_DATA_SCHEMA_WORKBOOK_PREFIX):
            fn = fn[len(Constants.REF_DATA_SCHEMA_WORKBOOK_PREFIX):]
        return str(os.path.join(Constants.SCHEMA_ROOT, *Constants.GENERATED_FOLDER, gt, fn + Constants.JSON_EXTENSION))

    @staticmethod
    def extract_side_car_info(schema: dict) -> list:
        sc = schema.get(Constants.X_SIDE_CAR)
        if isinstance(sc, list):
            for sci in sc:
                if Constants.GROUP_TYPE_LABEL not in sci:
                    sci[Constants.GROUP_TYPE_LABEL] = Constants.ANY_GROUP
                if Constants.ENTITY_TYPE_LABEL not in sci:
                    sci[Constants.ENTITY_TYPE_LABEL] = Constants.ANY_OBJECT
            return sc
        elif isinstance(sc, str) and sc.count(':') >= 3:
            side_car_type = sc.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[-1]
            side_car_gty = sc.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[0]
            element = {Constants.GROUP_TYPE_LABEL: side_car_gty}
            if side_car_type != Constants.ANY_OBJECT:
                element[Constants.ENTITY_TYPE_LABEL] = side_car_type
            return [element]

    @staticmethod
    def camel_case_split_title(text: str) -> str:
        words = re.sub(r'((?<=[a-z])[A-Z]|(?<!\A)[A-Z](?=[a-z]))', r' \1', text)
        return words.title()

    # ADDING ACTIVITY TEMPLATE CONSTANTS
    @staticmethod
    def get_activity_template_proposal_path(template_name: str) -> str:
        """Proposal path (new kebab-case folder)."""
        filename = f"ActivityTemplate_Proposal_{template_name}.xlsx"
        return os.path.join(
            Constants.SCHEMA_ROOT,
            'Proposals',
            'activity-templates',  # NEW: kebab-case for proposals
            filename
        )

    @staticmethod
    def get_activity_template_record_path(domain_l1: str, domain_l2: str, template_name: str) -> str:
        """Record path (keep existing for dependencies)."""
        domain_folder = f"{domain_l1}.{domain_l2}"
        filename = f"{template_name}.1.json"
        return os.path.join(
            Constants.SCHEMA_ROOT,
            'OsduStandardRecords',
            'activity-templates',  # KEEP: existing for dependencies
            domain_folder,
            filename
        )