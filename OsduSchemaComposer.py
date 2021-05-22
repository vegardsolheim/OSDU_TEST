import json
import os
import copy
import fnmatch
import argparse
import uuid
import sys
import subprocess
import re
import pathlib
import openpyxl
import datetime
from git import Repo, IndexFile, Remote
from typing import Union, Tuple, Any
# noinspection PyPackageRequirements
from spellchecker import SpellChecker  # this is weird but the package is called pyspellchecker in requirements.txt


class Constants(object):
    # JSON schema keywords
    PATTERN = 'pattern'
    D_REF = '$ref'
    D_ID = '$id'
    D_SCHEMA = '$schema'
    ITEMS = 'items'
    CONST = 'const'
    STRING = 'string'
    ALL_OF = 'allOf'
    ONE_OF = 'oneOf'
    TYPE = 'type'
    OBJECT = 'object'
    ARRAY = 'array'
    FORMAT = 'format'
    EXAMPLE = 'example'
    PROPERTIES = 'properties'
    REQUIRED = 'required'
    TITLE = 'title'
    DESCRIPTION = 'description'
    ENUM = 'enum'
    #
    JSON_EXTENSION = '.json'
    EXCEL_EXTENSION = '.xlsx'
    UTF8 = 'utf-8'
    SCHEMA_ROOT = os.path.abspath(os.path.dirname(__file__))
    TEMPLATE = 'Template.json'
    TEMPLATES_FOLDER = ['Templates']
    SCRIPTS_TEMPLATES_FOLDER = ['Templates', '_TemplatesUsedByScripts']
    GENERATED_FOLDER = ['Generated']
    AUTHORING_FOLDER = ['Authoring']
    PROPOSALS_FOLDER = ['Proposals']
    MANIFESTS_FOLDER = ['Manifests']
    EXAMPLES_FOLDER = ['Examples']
    WORKED_EXAMPLES_FOLDER = ['Examples', 'WorkedExamples']
    REFERENCE_VALUES_REPO = os.getenv('REFERENCE_VALUES_REPO')
    PROPOSAL_TEMPLATE = 'Proposals_Template.xlsx'
    ER_FOLDER = ['E-R']
    DIAGRAMS_FOLDER = '_diagrams'
    RESOURCES = 'AbstractSystemProperties.1.0.0.json'
    COMMON_RESOURCES = {D_REF: '../abstract/AbstractCommonResources.1.0.0.json'}
    LICENSE_TEXT = 'License.txt'
    SLIM_MASTER_TYPES = ['ReferencePoint', 'ChainedReferencePoint']
    LICENSE_KEY = 'x-osdu-license'
    SYS_ID = 'id'
    SYS_KIND = 'kind'
    SYS_DATA = 'data'
    SYS_LEGAL = 'legal'
    SYS_ACL = 'acl'
    GROUP_TYPES = [
        'master-data',
        'work-product',
        'work-product-component',
        'reference-data',
        'data-collection',
        'dataset',
        'type',
        'nested',
        'nested-allOf'
    ]
    SIDE_CAR = 'SideCar'
    NO_SYSTEM_PROPERTIES_GROUP_TYPES = ['abstract', 'manifest', 'data-collection']  # they are NOT group-types!
    GENERIC = 'Generic'
    REFERENCE_DATA_GROUP_TYPE = GROUP_TYPES[3]  # watch that reference-data stays
    TYPE_GROUP_TYPE = GROUP_TYPES[6]
    NESTED = GROUP_TYPES[7]  # watch that nested stays
    NESTED_ALL_OF = GROUP_TYPES[8]  # watch that nested stays
    NESTED_OPTIONS = [NESTED, NESTED_ALL_OF]
    ANY_OBJECT = 'AnyObject'
    ANY_GROUP = 'any-group-type'
    EMPTY_OBJECT = {'type': 'object'}
    DEPENDENCIES = 'DependenciesAndRelationships.json'
    TYPE_MANIFESTS = '{}.Manifests.json'
    REFERENCE_VALUES_FOLDER = ['Generated', 'reference-values']
    DICTIONARY_EXT = '.dictionary'
    DICTIONARY = 'osdu-spelling' + DICTIONARY_EXT
    DICTIONARY_NEW_WORDS_EXT = '.new' + DICTIONARY_EXT
    SPELLING_ERROR_REPORT = 'osdu-spelling-error-report.txt'
    STRING_FORMATS = ['date-time', 'date', 'time', 'email', 'idn-email', 'hostname', 'idn-hostname', 'ipv4', 'ipv6',
                      'uri', 'uri-reference', 'iri', 'iri-reference', 'uri-template', 'json-pointer',
                      'relative-json-pointer', 'regex']
    HASH_DEFINITIONS = '#/definitions/'
    # special group-type
    ABSTRACT = 'abstract'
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
    WILDCARD = '*'
    CARDINALITY_MANY = WILDCARD
    SURROGATE_KEY = '(surrogate-key:.+|'
    ANY_NUMBER_PATTERN = '^[0-9]+$'
    ANY_RECORD_ID_PATTERN = ':'.join([SRN_NAMESPACE_PREFIX_P, ANY_ENTITY_PATTERN, ANY_PATTERN, ANY_VERSION_OR_NONE])
    GROUP_TYPE_LABEL = 'GroupType'
    ENTITY_TYPE_LABEL = 'EntityType'
    DOLLAR_ID = 'https://schema.osdu.opengroup.org/json/{}/{}.{}.json'
    SCHEMA_FILE_NAME = '{}.{}.json'
    JSON_SCHEMA_VERSION = "http://json-schema.org/draft-07/schema#"
    DUMMY_DATA_BLOCK = {TYPE: OBJECT,
                        DESCRIPTION: "The data block containing the kind-specific payload. The actual schema "
                                     "is defined by the 'kind', resolvable via the Schema Service."}
    # Manifest constants
    LEGAL_TAGS = ['{{LEGAL_TAG}}']
    OTHER_RELEVANT_COUNTRIES = [
        '{{ISO_3166_ALPHA_2_CODE}}']  # same as in reference-values repository (ManifestGenerator.py)
    MANIFEST_NAMESPACE = 'osdu'  # Namespace or authority
    WKS = 'wks'
    MANIFEST_SRN_NAMESPACE = '{{NAMESPACE}}'  # same as in reference-values repository (ManifestGenerator.py)
    DEFAULT_AUTHORITY = ['OSDU']
    DEFAULT_SRN_NAMESPACE = 'namespace'
    DEFAULT_KIND_AUTHORITY = 'osdu'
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
    X_GOVERNANCE_MODEL = 'x-osdu-governance-model'
    X_GOVERNANCE_AUTHORITIES = 'x-osdu-governance-authorities'
    X_NATURAL_KEY = 'x-osdu-natural-key'
    X_SCHEMA_SOURCE = 'x-osdu-schema-source'
    X_INHERITING_FROM = 'x-osdu-inheriting-from-kind'
    X_SUPPORTED_FORMATS = 'x-osdu-supported-file-formats'
    X_SIDE_CAR = 'x-osdu-side-car-type-to'
    ABSTRACTIONS = {'AbstractReferenceType': 'ReferenceType',
                    'AbstractWPCGroupType': 'WorkProductComponent',
                    'AbstractProject': 'Project',
                    'AbstractSurvey': 'Survey',
                    'AbstractDataset': 'Dataset',
                    'AbstractFile': 'File',
                    'AbstractFileCollection': 'FileCollection'}  # they don't necessarily exist as type
    WORKBOOK_ARRAY_SEPARATOR = '|'
    PROPOSAL_SPECULATIVE_PROPERTY_CREATION = False  # this is not a constant, set by OsduSchemaComposer arguments
    MANIFEST_REF_DATA = 'ReferenceData'
    SCHEMA_STATUS_PUBLISHED = 'PUBLISHED'
    SCHEMA_STATUS_DEVELOPMENT = 'DEVELOPMENT'

    @staticmethod
    def skip_this(entity: str) -> bool:
        if entity.startswith('ProposalTest') or entity == 'SchemaStatus':
            return True
        return False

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
    def unpack_pattern(in_pattern: str) -> Tuple[list, list]:
        group_types = list()
        entity_types = list()
        if in_pattern is None or in_pattern == Constants.ANY_KIND_PATTERN:
            return group_types, entity_types
        elif in_pattern == Constants.ANY_RECORD_ID_PATTERN:
            group_types.append(Constants.ANY_GROUP)
            entity_types.append(Constants.ANY_OBJECT)
            return group_types, entity_types
        pattern = Constants.__remove_standard_elements(in_pattern)
        if pattern != in_pattern and pattern != Constants.ANY_KIND_PATTERN:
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
            if len(group_types) == 0:
                g = Constants.ANY_GROUP
            else:
                g = group_types[0]
            group_types.clear()
            group_types = [g] * len(entity_types)
        else:
            if len(entity_types) == 0:
                e = Constants.ANY_OBJECT
            else:
                e = entity_types[0]
            entity_types.clear()
            entity_types = [e] * len(group_types)
        return group_types, entity_types

    @staticmethod
    def __remove_standard_elements(pattern: str) -> str:
        if Constants.SURROGATE_KEY in pattern:  # SURROGATE_KEY  '(surrogate-key:.+|'
            pattern = pattern.replace(Constants.SURROGATE_KEY, '').replace(')$', '$')
        pattern = pattern.replace(Constants.SRN_NAMESPACE_PREFIX_P + ':', '').replace(
            ':' + Constants.ANY_PATTERN + ':' + Constants.ANY_VERSION_OR_NONE, '')
        return pattern

    @staticmethod
    def __handle_wildcards(entity_type: str, part: int) -> str:
        any_values = [Constants.ANY_GROUP, Constants.ANY_OBJECT]
        element = entity_type.split(Constants.SLASH_SEPARATOR)[part]
        element = element.replace(':' + Constants.ANY_PATTERN + ':' + Constants.ANY_VERSION_OR_NONE, '')
        element = element.replace(':' + Constants.ANY_PATTERN + ':' + Constants.ANY_VERSION, '')
        element = element.replace(Constants.ANY_GROUP_ENTITY_PATTERN_PREFIX, Constants.WILDCARD)
        element = element.replace(Constants.ANY_GROUP_PATTERN, any_values[part])
        return element

    @staticmethod
    def __split_group_or_entity_options(pattern: str, part: int) -> list:
        items = list()
        pattern = pattern.split(Constants.SLASH_SEPARATOR)[part]
        if pattern.startswith('(') and pattern.endswith(')'):
            pattern = pattern.replace('(', '').replace(')', '')
            for item in pattern.split(Constants.WORKBOOK_ARRAY_SEPARATOR):
                items.append(Constants.__handle_wildcards(item, part))
        else:
            items.append(Constants.__handle_wildcards(pattern, part))
        return items

    @staticmethod
    def de_multiplex(group_type: str, entity_type: str) -> str:
        ng = group_type.count(Constants.WORKBOOK_ARRAY_SEPARATOR)
        ne = entity_type.count(Constants.WORKBOOK_ARRAY_SEPARATOR)
        if ng > 0 or ne > 0:
            options = list()
            n = max(ng, ne) + 1
            lg = group_type.split(Constants.WORKBOOK_ARRAY_SEPARATOR)
            le = entity_type.split(Constants.WORKBOOK_ARRAY_SEPARATOR)
            for i in range(0, n):
                if i >= len(lg):
                    g = lg[-1]
                else:
                    g = lg[i]
                if i >= len(le):
                    e = le[-1]
                else:
                    e = le[i]
                options.append(g + Constants.SLASH_SEPARATOR + e)
            result = '({})'.format(Constants.WORKBOOK_ARRAY_SEPARATOR.join(options))
        else:
            result = group_type + Constants.SLASH_SEPARATOR + entity_type
        return result

    @staticmethod
    def create_dollar_ref(group_type, entity_type):
        fmt = '../{}/{}'
        return fmt.format(group_type, entity_type)


class Utility(object):
    """Utility methods find, load and write JSON files."""

    @staticmethod
    def find_file(file_name, directory_parts=None, root=os.path.abspath(__file__)):
        """Find a file with a given name in optional sub-path components and root"""
        if directory_parts is None:
            directory_parts = []
        path = Utility.__get_root_path(root)
        for part in directory_parts:
            path = os.path.join(path, part)
        for root, dirs, files in os.walk(path):
            for one_file in fnmatch.filter(files, file_name):
                return os.path.join(root, one_file)
        return None

    @staticmethod
    def find_files(directory_parts=None, root=os.path.abspath(__file__), search_expression='*.json'):
        """Find all JSON files in optional sub-path components and root"""
        found = list()
        if directory_parts is None:
            directory_parts = []
        path = Utility.__get_root_path(root)
        for part in directory_parts:
            path = os.path.join(path, part)
        for root, dirs, files in os.walk(path):
            for one_file in fnmatch.filter(files, search_expression):
                found.append(os.path.join(root, one_file))
        return found

    @staticmethod
    def __get_root_path(root):
        if os.path.isfile(root):
            path = os.path.abspath(os.path.dirname(root))
        else:
            path = root
        return path

    @staticmethod
    def load_json(path):
        """Load a JSON file given as path"""
        try:
            with open(path, "r", encoding=Constants.UTF8) as text_file:
                j_obj = json.load(text_file)
            return j_obj
        except json.decoder.JSONDecodeError as err:
            Logger.error_abort('Error loading JSON {}: {}.'.format(path, str(err)))

    @staticmethod
    def save_json(schema, path, sort_keys=False):
        """Save a JSON schema to a file given as path"""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding=Constants.UTF8) as text_file:
            json.dump(schema, text_file, sort_keys=sort_keys, indent=2)

    @staticmethod
    def get_relative_path(path, base_path=Constants.SCHEMA_ROOT):
        """Given a base_path, obtain a relative path"""
        return os.path.relpath(path, base_path)

    @staticmethod
    def get_target_path(path, top_path, sub_folder=None):
        rel_path = Utility.get_relative_path(path)
        parts = rel_path.split(os.sep)
        parts[0] = os.path.abspath(top_path)
        if sub_folder is not None:
            parts[0] = os.path.join(parts[0], sub_folder)
        target = os.path.join(*parts)
        return target

    @staticmethod
    def get_authoring_path(name: str, exit_on_error=True) -> Union[str, None]:
        return Utility.__get_path_given_a_folder(name, Constants.AUTHORING_FOLDER, exit_on_error)

    @staticmethod
    def get_generated_path(name, exit_on_error=True) -> Union[str, None]:
        return Utility.__get_path_given_a_folder(name, Constants.GENERATED_FOLDER, exit_on_error)

    @staticmethod
    def __get_path_given_a_folder(name: str, folder_path: list, exit_on_error) -> Union[str, None]:
        if name is None:
            return None
        name = Utility.make_json_extension(name)
        path = Utility.find_file(name, folder_path, Constants.SCHEMA_ROOT)
        if path is None and exit_on_error:
            Logger.error_abort('Error no file for entity with name {} found.'.format(name))
        return path

    @staticmethod
    def make_json_extension(name: str):
        if name.endswith('[]'):
            name = name.replace('[]', '')
        name = name.replace(Constants.ANY_GROUP_ENTITY_PATTERN_PREFIX, Constants.WILDCARD)  # set back to *
        if not name.endswith(Constants.JSON_EXTENSION):
            if name.count('.') >= 3:
                name += Constants.JSON_EXTENSION
            else:
                name += '.*' + Constants.JSON_EXTENSION
        return name

    @staticmethod
    def get_template_path(name, script=False, ignore_extension=False):
        if not name.endswith(Constants.JSON_EXTENSION) and not ignore_extension:
            name += Constants.JSON_EXTENSION
        if script:
            dir_parts = Constants.SCRIPTS_TEMPLATES_FOLDER
        else:
            dir_parts = Constants.TEMPLATES_FOLDER
        path = Utility.find_file(name, directory_parts=dir_parts, root=Constants.SCHEMA_ROOT)
        if path is None:
            Logger.error_abort('Error no file for template {} found.'.format(name))
        return path

    @staticmethod
    def assert_semantic_version_number(version):
        if isinstance(version, str):
            parts = version.split('.')
            if len(parts) == 3:
                try:
                    for part in parts:
                        int(part)
                    return True
                except ValueError:
                    pass
        return False


class Logger(object):
    SPELLING = list()
    ERRORS = list()

    def __init__(self):
        """Static class, no init required"""
        pass

    @staticmethod
    def log_spelling(text: str):
        Logger.SPELLING.append(text)

    @staticmethod
    def log_error_or_warning(text: str):
        print(text)
        Logger.ERRORS.append(text)

    @staticmethod
    def report(report_spelling=True):
        print('\n')
        if len(Logger.SPELLING) > 0:
            print('\nSpelling mistakes?')
            print('\n'.join(Logger.SPELLING))
            path = os.path.join(Constants.SCHEMA_ROOT, Constants.SPELLING_ERROR_REPORT)
            with open(path, "w", encoding=Constants.UTF8) as text_file:
                text_file.write('\n'.join(Logger.SPELLING))
        elif report_spelling:
            print('No spelling errors found.')
        if len(Logger.ERRORS) > 0:
            print('\nErrors and warnings (summary):')
            print('\n'.join(Logger.ERRORS))
        else:
            print('Success: No Errors or Warnings.')

    @staticmethod
    def error_abort(error_message: str):
        Logger.log_error_or_warning(error_message)
        Logger.report(False)
        exit(-1)


class EntityTypeToMarkdown(object):
    def __init__(self):
        self.entity_md = dict()
        for md_file in Utility.find_files(Constants.ER_FOLDER, Constants.SCHEMA_ROOT, '*.md'):
            name = os.path.basename(md_file).split('.')[0]
            entity_version = os.path.basename(os.path.splitext(md_file)[0])
            self.entity_md[entity_version] = md_file
            if self.entity_md.get(name, md_file) >= md_file:
                self.entity_md[name] = md_file

    def find_markdown_for_entity(self, entity: str) -> Union[str, None]:
        return self.entity_md.get(entity)

    def find_markdown_for_kind(self, kind: str) -> Union[str, None]:
        if isinstance(kind, str) and len(kind.split(':')) == 4:
            entity_version = kind.split(':')[-2] + '.' + kind.split(':')[-1]
            entity_version = entity_version.split(Constants.SEPARATOR_UNESCAPED)[-1]
            return self.entity_md.get(entity_version)
        return None


class EntityInfo(object):
    def __init__(self):
        self.group_type_folder = None
        self.group_type = None
        self.entity_type = None
        self.major_version = None
        self.minor_version = None
        self.patch_version = None
        self.description = None
        self.title = None

    def version(self):
        return '{}.{}.{}'.format(self.major_version, self.minor_version, self.patch_version)

    def entity_version(self) -> str:
        return '{}.{}'.format(self.entity_type, self.version())

    def kind_entity_type(self) -> str:
        return '{}{}{}'.format(self.group_type, Constants.SEPARATOR_UNESCAPED, self.entity_type)

    def is_ok(self):
        return self.group_type is not None and \
               self.group_type_folder is not None and \
               self.entity_type is not None and \
               self.major_version is not None and \
               self.minor_version is not None and \
               self.patch_version is not None and \
               self.description is not None and \
               self.title is not None


class LocalRepo(object):
    def __init__(self):
        self.repo = Repo()
        self.branch_name = self.repo.active_branch.name
        for remote in self.repo.remotes:
            for url in remote.urls:
                self.remote_url = url.replace('.git', '')

    def find_files_to_update(self, extension: str) -> list:
        result = list()
        for item in self.repo.untracked_files:  # new files
            if item.endswith(extension):
                result.append(item)
        for item in self.repo.index.diff(None):  # inplace changes, normal edits
            if item.b_path.endswith(extension):
                result.append(item.b_path)
        for item in self.repo.index.diff('HEAD'):  # renames
            if item.b_path.endswith(extension):
                result.append(item.b_path)
        return result


class CommunityRepo(object):
    def __init__(self):
        self.ok = False
        path = os.getenv('COMMUNITY_SCHEMA_REPO')
        if path is not None:
            self.community_repo = Repo(path)
            self.master = self.community_repo.heads.master
            self.index = IndexFile(self.community_repo)
            self.master.checkout(force=True)
            self.remote = Remote(self.community_repo, 'origin')
            print('Pull from community schema repo')
            self.remote.pull()
            self.commit = self.master.object
            for item in self.remote.urls:
                self.url = item.replace('.git', '')
                break
            self.ok = True

    def report(self) -> list:
        lines = list()
        if self.ok:
            upd = '_To be updated manually when publishing to the community repository._'
            fmt = '|{}|{}|{}|'
            link = '[{}]({})'
            lines.append('\n')
            dd_url = LocalRepo().remote_url
            community = 'url: {}'.format(link.format(self.url, self.url))
            local = 'Data Definitions : {}</br>url: {}'.format(LocalRepo().branch_name, link.format(dd_url, dd_url))
            lines.append(fmt.format('Reference Information', 'Community Repository', 'Branch'))
            lines.append(fmt.format('----', '----', '----'))
            lines.append(fmt.format('Repository', community, local))
            lines.append(fmt.format('Last updated', str(self.commit.committed_datetime), upd))
            lines.append(fmt.format('Last changed by', self.commit.author.name, upd))
            lines.append(fmt.format('Commit SHA', self.commit.hexsha, upd))
            lines.append('\n')
        return lines

    def last_update_date(self) -> str:
        last_upd = self.commit.committed_datetime
        return last_upd.date().isoformat()


class ChangeReport(object):
    COMMUNITY = ''
    LOAD_PATH = ['SchemaRegistrationResources', 'shared-schemas', 'osdu']
    LOAD_SEQUENCE = 'load_sequence.1.0.0.json'
    AUTHORITY_VARIABLE = '{{schema-authority}}'
    SCHEMA_STATUS_PATH = [Constants.GENERATED_FOLDER[0], 'SchemaStatus.json']
    TBL_HEADERS = ['Kind', 'Status', 'Status Local', 'Status Community']
    TBL_SEP = ['----', '----', '----', '----']
    TBL_FMT = '|{}|{}|{}|{}|'
    JSON_KEYS = ['description', 'title', 'pattern', 'example']
    SKIP = ['schema-namespace:source-context:entity-type:0.0.0', 'osdu:wks:Proposals--Proposals_Template:1.0.0']
    FIXED = '`{}`'

    @staticmethod
    def get_change_report_path() -> str:
        path_parts = [Constants.ER_FOLDER[0], 'ChangeReport.md']
        return os.path.join(Constants.SCHEMA_ROOT, *path_parts)

    def __get_change_report_path_with_date(self):
        path_parts = [Constants.ER_FOLDER[0], '_ChangeReports', 'ChangeReport-{}.md'.format(self.last_upd)]
        return os.path.join(Constants.SCHEMA_ROOT, *path_parts)

    def __init__(self, dependencies: dict):
        self.last_upd = ''
        self.dependencies = dependencies
        self.COMMUNITY = os.getenv('COMMUNITY_SCHEMA_REPO')
        self.report_dir = os.path.dirname(self.get_change_report_path())
        self.__count = 0
        self.__parent_key = ''
        self.baseline_schemas = dict()
        self.schema_status = self.__load_schema_status()
        self.local_schemas = dict()
        self.lines = ['[[_TOC_]]', '', '# Change Report']
        if self.COMMUNITY is not None:
            print('\nPreparing Change Report...')
            community_repo = CommunityRepo()
            if community_repo.ok:
                self.lines.extend(community_repo.report())
                self.last_upd = community_repo.last_update_date()
            self.__load_reference_schema_paths()
            self.__load_local_schema_paths()
            self.__save_report()
            self.__save_schema_status()

    def __load_reference_schema_paths(self):
        path = os.path.join(self.COMMUNITY, *self.LOAD_PATH, self.LOAD_SEQUENCE)
        load_seq = Utility.load_json(path)
        for item in load_seq:
            kind = item.get(Constants.SYS_KIND).replace(self.AUTHORITY_VARIABLE, Constants.DEFAULT_KIND_AUTHORITY)
            path = os.path.join(self.COMMUNITY, self.LOAD_PATH[0], item.get('relativePath'))
            if os.path.isfile(path):
                self.baseline_schemas[kind] = path

    def __load_local_schema_paths(self):
        all_files = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT)
        e_to_md = EntityTypeToMarkdown()
        last_gty = ''
        older = ''
        summary_new = list()
        summary_chg = list()
        for file in sorted(all_files):
            if os.path.basename(os.path.dirname(file)) == Constants.GENERATED_FOLDER[0]:
                continue
            schema = Utility.load_json(file)
            kind = schema.get(Constants.X_SCHEMA_SOURCE)
            if kind in self.SKIP:
                continue
            if kind is not None and kind not in self.schema_status:
                self.schema_status[kind] = Constants.SCHEMA_STATUS_DEVELOPMENT  # default; status is set manually
            status_loc = self.schema_status.get(kind, Constants.SCHEMA_STATUS_DEVELOPMENT)
            sem_version_report = self.__check_semantic_version(older, file)
            older = file
            gty = os.path.basename(os.path.dirname(file))
            if gty != last_gty:
                self.lines.extend(['', '# `{}` Schemas'.format(gty), '',
                                   self.TBL_FMT.format(*self.TBL_HEADERS), self.TBL_FMT.format(*self.TBL_SEP)])
                last_gty = gty
            fixed_kind = self.__hyperlinked_kind(e_to_md, kind)
            if kind in self.baseline_schemas:
                status_cty = self.__get_community_status(kind)
                analysis = self.__analyse(kind, schema) + sem_version_report
                chg_schema = self.TBL_FMT.format(fixed_kind, analysis, status_loc, status_cty)
                if analysis.startswith('Changes: '):
                    summary_chg.append(chg_schema)
                self.lines.append(chg_schema)
            else:
                status_cty = '-'
                new_schema = self.TBL_FMT.format(fixed_kind, '**New schema**' + sem_version_report,
                                                 status_loc, status_cty)
                self.lines.append(new_schema)
                summary_new.append(new_schema)
        self.__add_summary_changed_and_new(summary_new, summary_chg)

    def __add_summary_changed_and_new(self, summary_new:list, summary_chg:list):
        if len(summary_chg) > 0:
            self.lines.extend([' ',
                               '# Summary of Changed Schemas',
                               '**Number of changed Schemas: {}**'.format(len(summary_chg)), ' ',
                               self.TBL_FMT.format(*self.TBL_HEADERS), self.TBL_FMT.format(*self.TBL_SEP)])
            self.lines.extend(summary_chg)
        if len(summary_new) > 0:
            self.lines.extend([' ',
                               '# Summary of New Schemas',
                               '**Number of new Schemas: {}**'.format(len(summary_new)), ' ',
                               self.TBL_FMT.format(*self.TBL_HEADERS), self.TBL_FMT.format(*self.TBL_SEP)])
            self.lines.extend(summary_new)

    def __hyperlinked_kind(self, e_to_md: EntityTypeToMarkdown, kind: str) -> str:
        fixed_kind = self.FIXED.format(kind)
        md = e_to_md.find_markdown_for_kind(kind)
        if md is not None:
            relative_md = pathlib.Path(os.path.relpath(md, self.report_dir)).as_posix()
            fixed_kind = '&rarr; [{}]({})'.format(fixed_kind, relative_md)
        return fixed_kind

    def __get_community_status(self, kind: str) -> str:
        status = 'Error'
        if kind in self.baseline_schemas:
            bls = Utility.load_json(self.baseline_schemas[kind])
            if isinstance(bls, dict):
                status = bls.get('schemaInfo', dict()).get('status', status)
        return status

    @staticmethod
    def __check_semantic_version(older: str, younger: str) -> str:
        result = ''
        comparer = SemanticVersionComparison(older, younger)
        if older != '' and comparer.is_versioned():
            print('Checking {}'.format(comparer.report_context()))
            errors = BreakingChangeDetection.execute_comparison(older, younger)
            if len(errors) > 0:
                result = 'Error: breaking change: {}'.format(comparer.report_context())
                Logger.log_error_or_warning(result)
                all_errors = '\n'.join(errors)
                Logger.log_error_or_warning(all_errors)
                result = '; {}<br />{}'.format(result.replace('->', '&rarr;'), all_errors.replace('\n', '<br />'))
            else:
                result = '; Conformal with semantic versioning'
        return result

    def __save_report(self):
        path = self.__get_change_report_path_with_date()
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding='utf-8') as text_file:
            text_file.writelines('\n'.join(self.lines))
        path = self.get_change_report_path()
        with open(path) as f:
            content = f.readlines()
        search_hdr = '# Snapshot {}'.format(self.last_upd)
        search_lnk = 'Detailed report [{}](./_ChangeReports/ChangeReport-{}.md).'.format(self.last_upd, self.last_upd)

        for i, line in enumerate (content):
            if line.startswith( search_hdr) and i+1 < len(content) and content[i+1].startswith(search_lnk):
                return  # we found a header already
        content.extend(['\n', search_hdr + '\n', search_lnk + '\n'])  # add a header and link to the new change report
        with open(path, "w", encoding='utf-8') as text_file:
            text_file.writelines(''.join(content))

    def __load_schema_status(self) -> dict:
        path = os.path.join(Constants.SCHEMA_ROOT, *self.SCHEMA_STATUS_PATH)
        if os.path.exists(path):
            return Utility.load_json(path)
        else:
            return dict()

    def __save_schema_status(self):
        path = os.path.join(Constants.SCHEMA_ROOT, *self.SCHEMA_STATUS_PATH)
        Utility.save_json(self.schema_status, path, sort_keys=True)

    def __analyse(self, kind: str, schema: dict) -> str:
        b_schema = Utility.load_json(self.baseline_schemas[kind])
        self.__swap_file_with_kind_reference(schema)
        a_as_str = json.dumps(schema)
        b_as_str = json.dumps(b_schema)
        b_as_str = b_as_str.replace(self.AUTHORITY_VARIABLE, Constants.DEFAULT_KIND_AUTHORITY)
        b_schema = json.loads(b_as_str).get('schema')
        b_as_str = json.dumps(b_schema)
        str_equal = a_as_str == b_as_str
        report = list()
        self.__count = 0
        self.__recursively_compare(schema, b_schema, report)
        if len(report) > 0 or not str_equal:
            prefix = 'Changes: '
            if not str_equal:
                prefix += 'Differences: '
            result = prefix + '; <br />'.join(report)
        else:
            result = 'No Changes'
        return result

    def __swap_file_with_kind_reference(self, schema):
        if isinstance(schema, dict):
            for key, val in schema.items():
                if key == Constants.D_REF:
                    dep = self.dependencies.get(val.split('/')[-1].replace(Constants.JSON_EXTENSION, ''))
                    if dep is not None:
                        schema[key] = dep[Constants.SYS_KIND]
                elif isinstance(val, list) or isinstance(val, dict):
                    self.__swap_file_with_kind_reference(val)
        elif isinstance(schema, list):
            for item in schema:
                self.__swap_file_with_kind_reference(item)

    def __recursively_compare(self, c_schema: Union[dict, list], b_schema: Union[dict, list], report: list):
        if isinstance(b_schema, dict):
            keys = self.__merge_keys(c_schema, b_schema)
            for key in keys:
                if key not in c_schema or key not in b_schema:
                    if not key.startswith('x-osdu'):
                        if key not in c_schema:
                            which = 'current'
                            what = 'removed from'
                        else:
                            which = 'baseline'
                            what = 'added to'
                        if key in self.JSON_KEYS:
                            report.append(
                                '{} {} {} schema'.format(self.__key_in_context(self.__parent_key, key), what, which))
                        else:
                            report.append('{} {} {} schema'.format(key, what, which))
                else:
                    c = c_schema[key]
                    b = b_schema[key]
                    if isinstance(b, dict) or isinstance(b, list):
                        self.__parent_key = key
                        self.__recursively_compare(c, b, report)
                        self.__parent_key = ''  # reset
                    elif c != b:
                        report.append(
                            'Different values for {}'.format(self.__key_in_context(self.__parent_key, key)))
                    else:
                        self.__count += 1
        elif isinstance(b_schema, list):
            l_b = len(b_schema)
            l_c = len(c_schema)
            if l_c != l_b:
                report.append('Different array length; current schema {}, baseline {}'.format(l_c, l_b))
            for i in range(0, min(l_c, l_b)):
                c = c_schema[i]
                b = b_schema[i]
                if isinstance(c, dict) or isinstance(c, list):
                    self.__recursively_compare(c, b, report)
                elif c != b:
                    report.append('Different values for index {}: current "{}" versus baseline "{}"'.format(i, c, b))
                else:
                    self.__count += 1

    @staticmethod
    def __key_in_context(parent_key: str, key: str) -> str:
        parts = list()
        if len(parent_key) > 0:
            parts.append(parent_key)
        parts.append(key)
        return '.'.join(parts)

    @staticmethod
    def __merge_keys(c_schema: dict, b_schema: dict) -> list:
        keys = list(c_schema.keys())
        for key in b_schema.keys():
            if key not in keys:
                keys.append(key)
        return keys


class OsduSpellChecker(object):
    SYMBOLS = [',', '.', ';', '[', ']', '{', '}', '(', ')', '-', '_', '°', '&', '@', '#', '/', '|', '\\', '!', '+', '$',
               "'", '"', '=', '<', '>', '?', ':', '%', '*', '“', '”', '…', '0', '1', '2', '3', '4', '5', '6', '7', '8',
               '9']

    def __init__(self):
        self.context = ''
        self.spell = SpellChecker(language='en', case_sensitive=False)
        self.word_list = set()
        self.curated_word_list = set()
        self.dictionary_path = os.path.join(Constants.SCHEMA_ROOT, *Constants.PROPOSALS_FOLDER, Constants.DICTIONARY)
        self.rx = '[' + re.escape(''.join(self.SYMBOLS)) + ']'
        if os.path.exists(self.dictionary_path):
            with open(self.dictionary_path, "r", encoding=Constants.UTF8) as text_file:
                temp = text_file.read().splitlines()
                self.word_list = set(temp)
                self.curated_word_list = sorted(list(self.word_list))
                self.spell.word_frequency.load_words(self.word_list)
            with open(self.dictionary_path, "w", encoding=Constants.UTF8) as text_file:
                text_file.write('\n'.join(self.curated_word_list))

    def check_text(self, text):
        errors = set()
        if isinstance(text, str):
            text = self.__remove_symbols(text)
            words = text.split()
            split_words = list()
            for word in words:
                split_words.extend(OsduSpellChecker.__camel_case_split(word))
            errors = self.spell.unknown(split_words)
            self.word_list.update(errors)
        return errors

    def __remove_symbols(self, text):
        return re.sub(self.rx, ' ', text)

    def export(self):
        new_words = set()
        for word in self.word_list:
            if word not in self.curated_word_list:
                new_words.add(word)
        new_words = sorted(new_words)
        new_path = self.dictionary_path.replace(Constants.DICTIONARY_EXT, Constants.DICTIONARY_NEW_WORDS_EXT)
        with open(new_path, "w", encoding=Constants.UTF8) as text_file:
            text_file.write('\n'.join(new_words))

    @staticmethod
    def __camel_case_split(text):
        words = re.sub(r'((?<=[a-z])[A-Z]|(?<!\A)[A-Z](?=[a-z]))', r' \1', text)
        return words.split()


class ExcelProposalParser(object):
    HDR_OBJ_ROW = 1
    HDR_PRP_ROW = 4
    HDR_OBJ = ['Version', 'Object Name', 'Title', 'Description', 'Group Type',
               'Governance Model', 'Governance Authorities', 'Supported File Formats']
    HDR_VERSION = 0
    HDR_ENTITY_TYPE = 1
    HDR_TITLE = 2
    HDR_DESCRIPTION = 3
    HDR_GROUP_TYPE = 4
    HDR_GOV_MODEL = 5
    HDR_GOV_AUTHORITIES = 6
    HDR_SUPPORTED_FORMATS = 7
    HDR_PRP = ['Name', 'Title', 'Description', 'Type', 'Format', 'Constant', 'Example', 'Referenced Object',
               'RO Version', 'RO Group Type', 'Is Required?', 'Is Derived?', 'Is Indexed?', 'State', 'Action',
               'Frame of Reference', 'Authority', 'Publication', 'Revision', 'Existing Standard']
    HDR_PRP_NAM = 0
    HDR_PRP_TIT = 1
    HDR_PRP_DSC = 2
    HDR_PRP_TYP = 3
    HDR_PRP_FMT = 4
    HDR_PRP_CON = 5
    HDR_PRP_EXP = 6
    HDR_PRP_RFO = 7
    HDR_PRP_ROV = 8
    HDR_PRP_GRP = 9
    HDR_PRP_REQ = 10
    HDR_PRP_DRV = 11
    HDR_PRP_IDX = 12
    HDR_PRP_STS = 13
    HDR_PRP_ACT = 14
    HDR_PRP_FOR = 15
    HDR_PRP_ATA = 16
    HDR_PRP_ATP = 17
    HDR_PRP_ATR = 18
    HDR_PRP_EST = 19
    STATE = HDR_PRP[HDR_PRP_STS]
    ACTION = HDR_PRP[HDR_PRP_ACT]
    PRIMITIVES = ['object', 'string', 'number', 'integer', 'boolean', 'const']
    VALIDATION_SHEET = 'Validation'
    PROPOSAL_TEMPLATE = Constants.PROPOSAL_TEMPLATE

    def __init__(self, spell_checker: OsduSpellChecker, parse_all=False, proposal_template=False):
        self.do_template = proposal_template
        self.spell = spell_checker
        self.parse_all = parse_all
        self.current_workbook = ''
        self.schema = dict()
        self.array_prp = None
        self.rework = dict()
        self.is_side_car = False
        self.context = ''
        self.properties = None
        self.pps = None  # proposed property sheet, parsed
        if self.parse_all:
            all_files = Utility.find_files(Constants.PROPOSALS_FOLDER, Constants.SCHEMA_ROOT,
                                           search_expression='*.xlsx')
        else:
            repo = LocalRepo()
            all_files = repo.find_files_to_update('.xlsx')
        for file in all_files:
            if self.__parse_this_workbook(file):
                self.__parse_one_proposal_file(file)
        self.__fix_un_versioned_references()
        self.spell.export()

    def __parse_this_workbook(self, file: str) -> bool:
        parse_it = not os.path.basename(file).startswith('~') and self.PROPOSAL_TEMPLATE not in file
        return parse_it

    def __parse_one_proposal_file(self, file: str):
        if not os.path.isfile(file):  # moved file
            return
        self.current_workbook = os.path.basename(file)
        self.is_side_car = False  # reset
        print('Working with {}'.format(self.current_workbook))
        self.group_type = os.path.basename(os.path.dirname(file))
        wb = openpyxl.load_workbook(filename=file, data_only=True)
        main_entities = list()
        self.named_objects = dict()
        sheets = self.__get_sheets_to_process(wb)
        for sheet in sheets:
            pps = ProposalSheet(wb[sheet], sheet, self.group_type)
            if pps.sem_version == ProposalSheet.NO_VERSION:
                self.named_objects[pps.entity_type] = pps
            else:
                main_entities.append(pps)
        for pps in main_entities:
            if pps.approval_state == ProposalSheet.REJECTED:
                continue
            self.pps = pps
            self.spell.context = self.current_workbook
            self.__create_main_entity()
        wb.close()

    def __get_sheets_to_process(self, wb):
        sheets = copy.deepcopy(wb.sheetnames)
        if self.VALIDATION_SHEET in sheets:
            sheets.remove(self.VALIDATION_SHEET)  # we don't process the hidden sheet
        else:
            Logger.log_error_or_warning(
                'Warning: the workbook {} does not contain the (hidden) {} sheet.'.format(self.current_workbook,
                                                                                          self.VALIDATION_SHEET))
        return sheets

    def __create_main_entity(self):
        self.properties = list()
        self.array_prp = list()
        versions = self.pps.sem_version.split('.')
        self.sem_version = self.pps.sem_version
        self.major = versions[0]
        self.minor = versions[1]
        self.patch = versions[2]
        self.context = 'workbook {}; sheet {}'.format(self.current_workbook, self.pps.sheet.title)
        if self.__create_schema():
            Utility.save_json(self.schema, self.pps.authoring)
        else:
            Logger.log_error_or_warning(
                'Error: workbook {} has not been saved with computed cells.'.format(self.current_workbook))

    def __fix_un_versioned_references(self):
        latest_version = dict()
        for file in Utility.find_files(Constants.AUTHORING_FOLDER, Constants.SCHEMA_ROOT):
            entity_version = os.path.basename(file)
            entity = entity_version.split('.')[0]
            other = latest_version.get(entity, None)
            if other is None:
                other = entity_version
            if entity_version >= other:
                latest_version[entity] = entity_version
        for file, d_ref in self.rework.items():
            schema = Utility.load_json(file)
            self.__traverse_and_look_for_d_ref(schema, latest_version)
            Utility.save_json(schema, file)

    def __traverse_and_look_for_d_ref(self, schema, latest_version):
        if isinstance(schema, dict):
            for key, value in schema.items():
                if key == Constants.D_REF:
                    entity = value.split(Constants.SEPARATOR_UNESCAPED)[-1]
                    self.__fix_d_ref(entity, key, latest_version, schema, value)
                else:
                    self.__traverse_and_look_for_d_ref(value, latest_version)
        elif isinstance(schema, list):
            for item in schema:
                self.__traverse_and_look_for_d_ref(item, latest_version)

    @staticmethod
    def __fix_d_ref(entity, key, latest_version, schema, value):
        if entity in latest_version:
            if value.startswith('../'):
                group_type = value.split(Constants.SEPARATOR_UNESCAPED)[1]
            else:
                group_type = Constants.ABSTRACT
            schema[key] = Constants.create_dollar_ref(group_type, latest_version[entity])

    def __create_schema(self) -> bool:
        self.__create_entity_schema_header()
        sheet_group_type = self.pps.header_obj_values.get(self.HDR_OBJ[self.HDR_GROUP_TYPE], 'None')
        if isinstance(sheet_group_type, str):
            container = self.__find_one_of()
            if container is not None:
                self.schema[Constants.ONE_OF] = container
                return True
            container, obj_prp = self.__create_group_type_common_schema(sheet_group_type)
            required = self.__add_properties(obj_prp)
            if len(required) > 0:
                container[Constants.REQUIRED] = required
            self.__check_side_car()
            ok = True
        else:
            ok = False
        return ok

    def __check_side_car(self):
        sc = None
        if self.is_side_car:
            for p in self.pps.properties:
                rfo = p.get(self.HDR_PRP[self.HDR_PRP_RFO])
                grp = p.get(self.HDR_PRP[self.HDR_PRP_GRP])
                found = rfo is not None and grp is not None
                if found:
                    sc = self.__side_car_from_gty_rfo(grp, rfo)
                    break
        if sc is not None:
            self.schema[Constants.X_SIDE_CAR] = sc

    @staticmethod
    def __side_car_from_gty_rfo(group_type: str, entity_type: str) -> Union[list, None]:
        pattern = Constants.create_pattern(group_type, entity_type)
        result = OsduSchemaComposer.create_relationship_decoration(pattern)
        return result

    def __add_properties(self, prp):
        required = list()
        for p in self.pps.properties:
            proposal = ProposalRecord(p, self.__validate_inclusion, self.spell, self.context)
            if proposal.is_valid() and p.get('State', 'n/a') != ProposalSheet.REJECTED:
                schema = dict()
                required.extend(proposal.set_record(self, schema))
                prp[proposal.name] = schema
        return required

    def import_from_sheet(self, prp_dict: dict, rfo: str, is_all_of: bool):
        if rfo in self.named_objects:
            self.context = 'workbook {}; sheet {}'.format(self.current_workbook, rfo)
            pps = self.named_objects[rfo]
            title = pps.header_obj_values.get(self.HDR_OBJ[self.HDR_TITLE])
            if title and len(title) > 0 and Constants.TITLE not in prp_dict:
                prp_dict[Constants.TITLE] = title
            description = pps.header_obj_values.get(self.HDR_OBJ[self.HDR_DESCRIPTION])
            if description and len(description) > 0 and Constants.DESCRIPTION not in prp_dict:
                prp_dict[Constants.DESCRIPTION] = description
            if is_all_of:
                self.__import_all_of_from_sheet(prp_dict, pps)
            elif len(pps.properties) > 0:
                for p in pps.properties:
                    self.__add_nested_member(p, prp_dict)
            else:
                Logger.log_error_or_warning(
                    'Error: workbook {}; forgot to set review State in sheet {}?'.format(self.current_workbook, rfo))
        else:
            Logger.log_error_or_warning(
                'Error: {}:{} is not in the list of worksheets: {}'.format(self.current_workbook, rfo,
                                                                           ', '.join(self.named_objects.keys())))

    def __import_all_of_from_sheet(self, prp_dict, pps):
        d = {Constants.TYPE: Constants.OBJECT}
        if Constants.ALL_OF not in prp_dict:
            prp_dict[Constants.ALL_OF] = list()
        prp_dict[Constants.ALL_OF].append(d)
        for p in pps.properties:
            all_of = False
            if p[self.HDR_PRP[self.HDR_PRP_NAM]] == Constants.ALL_OF:
                all_of = True
                d = {Constants.TYPE: Constants.OBJECT}
            self.__add_nested_member(p, d)
            if all_of:
                fragment = d.get(Constants.PROPERTIES, dict()).get(Constants.ALL_OF)
                if len(fragment) > 0:
                    prp_dict[Constants.ALL_OF].append(fragment)

    def __add_nested_member(self, p, prp_dict):
        self.spell.context = self.current_workbook
        proposal = ProposalRecord(p, self.__validate_inclusion, self.spell, self.context)
        properties = prp_dict.get(Constants.PROPERTIES, dict())
        if proposal.is_valid() and proposal.name:
            self.__create_nested_member(properties, proposal, prp_dict)

    def __create_nested_member(self, properties: dict, proposal, prp_dict: dict):
        prp_dict[Constants.PROPERTIES] = properties
        required = prp_dict.get(Constants.REQUIRED, list())
        prp_dict[Constants.PROPERTIES][proposal.name] = dict()
        required.extend(proposal.set_record(self, prp_dict[Constants.PROPERTIES][proposal.name]))
        if len(required) > 0:
            prp_dict[Constants.REQUIRED] = required

    def __validate_inclusion(self, name, entity_type):
        if '.' not in entity_type:
            Logger.log_error_or_warning(
                'Warning {}: no schema version defined for {}'.format(self.current_workbook, entity_type))
            if entity_type.endswith(Constants.JSON_EXTENSION):
                entity_type = entity_type.replace(Constants.JSON_EXTENSION, '')
            to_rework = self.rework.get(self.pps.authoring, dict())
            to_rework[name] = entity_type
            self.rework[self.pps.authoring] = to_rework
        else:
            # do we have a version number?
            parts = entity_type.split('.')
            if len(parts) >= 3:
                if not entity_type.endswith(Constants.JSON_EXTENSION):
                    entity_type += Constants.JSON_EXTENSION
            else:
                Logger.log_error_or_warning(
                    'Warning {}: this schema version is unexpected: {}'.format(self.current_workbook, entity_type))
                entity_type = entity_type.split('.')[0]
                to_rework = self.rework.get(self.pps.authoring, dict())
                to_rework[name] = entity_type
                self.rework[self.pps.authoring] = to_rework
        return entity_type

    def __create_entity_schema_header(self):
        gov_model = self.pps.header_obj_values.get(self.HDR_OBJ[self.HDR_GOV_MODEL])
        gov_authorities = self.pps.header_obj_values.get(self.HDR_OBJ[self.HDR_GOV_AUTHORITIES])
        supported_formats = self.pps.header_obj_values.get(self.HDR_OBJ[self.HDR_SUPPORTED_FORMATS])
        self.schema = {Constants.OSDU_REVIEW_STATUS: self.pps.approval_state,
                       Constants.X_SUPPORTED_FORMATS: [],
                       Constants.X_GOVERNANCE_MODEL: gov_model,
                       Constants.X_GOVERNANCE_AUTHORITIES: gov_model,
                       Constants.D_ID: Constants.DOLLAR_ID.format(self.group_type, self.pps.entity_type,
                                                                  self.sem_version),
                       Constants.D_SCHEMA: Constants.JSON_SCHEMA_VERSION,
                       Constants.TITLE: self.pps.header_obj_values.get(self.HDR_OBJ[self.HDR_TITLE],
                                                                       self.pps.entity_type),
                       Constants.DESCRIPTION: self.pps.header_obj_values.get(self.HDR_OBJ[self.HDR_DESCRIPTION],
                                                                             'Missing description for {}'.format(
                                                                                 self.pps.entity_type)),
                       Constants.TYPE: Constants.OBJECT
                       }
        self.__set_governance(gov_model, gov_authorities, supported_formats)

    def __set_governance(self, gov_model, gov_authorities, supported_formats):
        if gov_model is None:
            self.schema = self.__delete_schema_key(self.schema, Constants.X_GOVERNANCE_MODEL)
        elif isinstance(gov_model, str):
            self.schema[Constants.X_GOVERNANCE_MODEL] = gov_model.upper()
        if gov_authorities is None or not isinstance(gov_authorities, str):
            self.schema = self.__delete_schema_key(self.schema, Constants.X_GOVERNANCE_AUTHORITIES)
        else:
            org_codes = gov_authorities.split(Constants.WORKBOOK_ARRAY_SEPARATOR)
            self.schema[Constants.X_GOVERNANCE_AUTHORITIES] = org_codes
        if supported_formats is None or not isinstance(supported_formats, str):
            self.schema = self.__delete_schema_key(self.schema, Constants.X_SUPPORTED_FORMATS)
        else:
            formats = supported_formats.split(Constants.WORKBOOK_ARRAY_SEPARATOR)
            self.schema[Constants.X_SUPPORTED_FORMATS] = formats

    @staticmethod
    def __delete_schema_key(schema: dict, key: str) -> dict:
        scratch = schema
        del scratch[key]
        return scratch

    def __create_group_type_common_schema(self, sheet_group_type: str):
        all_of = self.__default_all_of(sheet_group_type)
        extra_all_of = self.__find_all_of()
        for extra in extra_all_of:
            if extra not in all_of:
                all_of.append(extra)
        # append the main property container
        if len(all_of) == 0:  # skip the 'allOf'
            self.schema[Constants.PROPERTIES] = dict()
            return self.schema, self.schema[Constants.PROPERTIES]
        else:
            all_of.append({
                Constants.TYPE: Constants.OBJECT,
                Constants.PROPERTIES: {}})
            self.schema[Constants.ALL_OF] = all_of
            return self.schema[Constants.ALL_OF][-1], self.schema[Constants.ALL_OF][-1][Constants.PROPERTIES]

    def __default_all_of(self, sheet_group_type: str):
        group_type = sheet_group_type.split('/')[0]
        sub_type = sheet_group_type.split('/')[-1]
        self.is_side_car = sub_type == Constants.SIDE_CAR
        all_of = list()
        if group_type == 'master-data':
            if self.__must_add_abstract_master(self.current_workbook, sub_type):
                all_of.append({Constants.D_REF: '../abstract/AbstractMaster.1.0.0.json'})
            if sub_type == 'Facility':
                all_of.append({Constants.D_REF: '../abstract/AbstractFacility.1.0.0.json'})
            elif sub_type == 'Project':
                all_of.append({Constants.D_REF: '../abstract/AbstractProject.1.0.0.json'})
        elif group_type == 'reference-data':
            all_of.append({Constants.D_REF: '../abstract/AbstractReferenceType.1.0.0.json'})
        elif group_type == 'work-product-component':
            all_of.append({Constants.D_REF: '../abstract/AbstractWPCGroupType.1.0.0.json'})
            all_of.append({Constants.D_REF: '../abstract/AbstractWorkProductComponent.1.0.0.json'})
        elif group_type == 'dataset':
            all_of.append({Constants.D_REF: '../abstract/AbstractDataset.1.0.0.json'})
            if sub_type == 'File':
                all_of.append({Constants.D_REF: '../abstract/AbstractFile.1.0.0.json'})
            elif sub_type == 'FileCollection':
                all_of.append({Constants.D_REF: '../abstract/AbstractFileCollection.1.0.0.json'})

        return all_of

    @staticmethod
    def __must_add_abstract_master(entity_name: str, sub_type: str) -> bool:
        if sub_type == Constants.SIDE_CAR:
            return False
        for slim in Constants.SLIM_MASTER_TYPES:
            if entity_name.startswith(slim):
                return False
        return True

    def __find_all_of(self):
        all_of = list()
        to_delete = list()
        for idx, value in enumerate(self.pps.properties):
            target = value.get(self.HDR_PRP[self.HDR_PRP_RFO], None)
            g_type = value.get(self.HDR_PRP[self.HDR_PRP_GRP], None)
            is_set, version = ProposalRecord.is_defined(value, self.HDR_PRP_ROV)
            if value.get(self.HDR_PRP[self.HDR_PRP_NAM], '') == Constants.ALL_OF and target and version:
                one = {Constants.D_REF: '../abstract/{}.{}{}'.format(target, version, Constants.JSON_EXTENSION)}
                all_of.append(one)
                to_delete.append(value)
            elif value.get(self.HDR_PRP[self.HDR_PRP_NAM], '').startswith(Constants.ALL_OF) and \
                    g_type == Constants.NESTED:
                one = dict()
                self.import_from_sheet(one, target, False)
                all_of.append(one)
                to_delete.append(value)
        for record in to_delete:
            self.pps.properties.remove(record)
        return all_of

    def __find_one_of(self) -> Union[list, None]:
        one_of = list()
        to_delete = list()
        for idx, value in enumerate(self.pps.properties):
            target = value.get(self.HDR_PRP[self.HDR_PRP_RFO], None)
            g_type = value.get(self.HDR_PRP[self.HDR_PRP_GRP], None)
            is_set, version = ProposalRecord.is_defined(value, self.HDR_PRP_ROV)
            if value.get(self.HDR_PRP[self.HDR_PRP_NAM], '').startswith(Constants.ONE_OF) and \
                    target == Constants.ABSTRACT and version:
                one = {Constants.D_REF: '../abstract/{}.{}{}'.format(target, version, Constants.JSON_EXTENSION)}
                one_of.append(one)
                to_delete.append(value)
            elif value.get(self.HDR_PRP[self.HDR_PRP_NAM], '').startswith(Constants.ONE_OF) and \
                    g_type == Constants.NESTED:
                one = dict()
                self.import_from_sheet(one, target, False)
                one_of.append(one)
                to_delete.append(value)
        for record in to_delete:
            self.pps.properties.remove(record)
        if len(one_of) == 0:
            return None
        if len(self.pps.properties) != 0:
            Logger.log_error_or_warning(
                'Error: {} additional properties in a "oneOf" schema fragment are not permitted.'.format(
                    self.current_workbook))
        return one_of


class ProposalSheet(object):
    NO_STATE = 'NOT APPROVED!'
    NO_VERSION = 'NoVersion'
    IGNORE_PROPERTY = [NO_STATE, 'Rejected', 'Deferred', 'Move', 'Remove']
    REJECTED = IGNORE_PROPERTY[1]

    def __init__(self, sheet, sheet_name, group_type):
        self.sheet = sheet
        self.approval_state = self.NO_STATE
        if Utility.assert_semantic_version_number(sheet_name):
            self.sem_version = sheet_name
        else:
            self.sem_version = self.NO_VERSION
        self.entity_type = ''
        self.group_type = group_type
        self.headers_obj = dict()
        self.header_obj_values = dict()
        self.headers_prp = dict()
        self.properties = list()
        self.__read_sheet_header_and_properties()

    def __read_sheet_header_and_properties(self):
        self.__read_obj_headers()
        self.__read_prp_headers()
        self.__assert_headers()
        self.__read_entity_properties()

    def __read_obj_headers(self):
        for row in self.sheet.iter_rows():
            row_no = row[0].row
            if row_no == ExcelProposalParser.HDR_OBJ_ROW:
                for cell in row:
                    if cell.value in ExcelProposalParser.HDR_OBJ:
                        self.headers_obj[cell.value] = cell.column
            elif row_no == ExcelProposalParser.HDR_OBJ_ROW + 1:
                self.__get_obj_properties(row_no)
            else:
                return

    def __get_obj_properties(self, row_no):
        for name, column in self.headers_obj.items():
            value = self.__get_cell_value_cleaned(column, row_no)
            self.__check_and_set_value(name, self.header_obj_values, value)

    def __read_prp_headers(self):
        for row in self.sheet.iter_rows():
            row_no = row[0].row
            if row_no == ExcelProposalParser.HDR_PRP_ROW:
                for cell in row:
                    if cell.value in ExcelProposalParser.HDR_PRP:
                        self.headers_prp[cell.value] = cell.column
            elif row_no > ExcelProposalParser.HDR_PRP_ROW:
                self.approval_state = self.sheet.cell(ExcelProposalParser.HDR_OBJ_ROW + 1, self.headers_prp[
                    ExcelProposalParser.HDR_PRP[ExcelProposalParser.HDR_PRP_STS]]).value
                if not self.approval_state:
                    self.approval_state = self.NO_STATE
                return

    def __read_entity_properties(self):
        for row in self.sheet.iter_rows():
            row_no = row[0].row
            if row_no > ExcelProposalParser.HDR_PRP_ROW:
                prp = dict()
                for name, column in self.headers_prp.items():
                    value = self.__get_cell_value_cleaned(column, row_no)
                    self.__check_and_set_value(name, prp, value)
                if len(prp) > 0 and ExcelProposalParser.HDR_PRP[0] in prp:
                    self.__assert_ro_group_type_set(prp)
                    if self.__add_this_property(prp):
                        self.properties.append(prp)

    def __add_this_property(self, prp):
        add = Constants.PROPOSAL_SPECULATIVE_PROPERTY_CREATION or \
              prp.get(ExcelProposalParser.STATE, self.NO_STATE) not in self.IGNORE_PROPERTY
        if add:  # change was approved, now see whether it was removed/moved, then don't add
            add = prp.get(ExcelProposalParser.ACTION, self.NO_STATE) not in self.IGNORE_PROPERTY
        return add

    def __get_cell_value_cleaned(self, column, row_no):
        cell = self.sheet.cell(row_no, column)
        value = cell.value
        # This only works for entire cell font settings: if cell.font.strike:
        #     value = 'strike: {}'.format(value)  # nobody reacts on this either
        return value

    @staticmethod
    def __check_and_set_value(name, prp, value):
        if isinstance(value, str) and len(value) > 0:
            prp[name] = value.strip()
        elif isinstance(value, int) or isinstance(value, float):
            prp[name] = value

    @staticmethod
    def __assert_ro_group_type_set(prp):
        if ExcelProposalParser.HDR_PRP[ExcelProposalParser.HDR_PRP_GRP] not in prp:
            prp[ExcelProposalParser.HDR_PRP[ExcelProposalParser.HDR_PRP_GRP]] = 'n/a'

    def __assert_headers(self):
        message = list()
        group_type = self.header_obj_values.get(ExcelProposalParser.HDR_OBJ[ExcelProposalParser.HDR_GROUP_TYPE], 'None')
        if group_type != Constants.NESTED and not self.__all_required_headers_present():
            message.append(
                'Not all entity type headers found. Expected: {}'.format(', '.join(ExcelProposalParser.HDR_OBJ)))
        if len(ExcelProposalParser.HDR_PRP) != len(self.headers_prp):
            message.append(
                'Not all property headers found. Expected: {}'.format(', '.join(ExcelProposalParser.HDR_PRP)))
        if len(message) == 0:
            message = self.__assert_header_consistency(message)
            abort = False
        else:
            abort = True
        if len(message) > 0:
            if abort:
                Logger.error_abort('\n'.join(message))
            else:
                Logger.log_error_or_warning('\n'.join(message))

    def __all_required_headers_present(self) -> bool:
        ok = True
        required = ExcelProposalParser.HDR_OBJ[:-1]
        headers = self.headers_obj.keys()
        for r in required:
            ok = ok and r in headers
        return ok

    def __assert_header_consistency(self, message):
        self.entity_type = self.header_obj_values.get(ExcelProposalParser.HDR_OBJ[ExcelProposalParser.HDR_ENTITY_TYPE],
                                                      None)
        if self.entity_type is None:
            et = 'Missing EntityName'
            message.append(et)
        elif not isinstance(self.entity_type, str):
            sheet = self.sheet.title
            message.append('Error extracting fundamental entity properties from sheet "{}" -'
                           ' please open the workbook and save it to make computed values available.'.format(sheet))
            return message
        else:
            et = self.entity_type
            self.authoring = os.path.join(Constants.SCHEMA_ROOT, *Constants.AUTHORING_FOLDER, self.group_type,
                                          Constants.SCHEMA_FILE_NAME.format(self.entity_type, self.sem_version))
        if self.sem_version != self.NO_VERSION:
            if self.header_obj_values.get(ExcelProposalParser.HDR_OBJ[ExcelProposalParser.HDR_VERSION],
                                          '-') != self.sem_version:
                message.append('Inconsistent version in Sheet name and Version property')
            sheet_group_type = self.header_obj_values.get(
                ExcelProposalParser.HDR_OBJ[ExcelProposalParser.HDR_GROUP_TYPE], 'None')
            if not isinstance(sheet_group_type, str) or sheet_group_type.split('/')[0] != self.group_type:
                message.append('Inconsistent group-type in file path and Group Type cell: '
                               '{}'.format(str(sheet_group_type)))
        elif self.header_obj_values.get(ExcelProposalParser.HDR_OBJ[ExcelProposalParser.HDR_GROUP_TYPE],
                                        'None') not in Constants.NESTED_OPTIONS:
            message.append(
                'Unexpected group-type "{}", expected "nested" '
                'because the sheet name does not contain a semantic version number.'.format(et))
        return message


class ProposalRecord(object):
    def __init__(self, prp: dict, inclusion_validator, spell: OsduSpellChecker, context: str):
        self.spell = spell
        self.inclusion_validator = inclusion_validator
        self.prp = prp
        self.title = self.__set_string(ExcelProposalParser.HDR_PRP_TIT)
        self.name = self.__set_string(ExcelProposalParser.HDR_PRP_NAM)
        if self.name is None or not isinstance(self.name, str):
            if self.name == 0:
                Logger.error_abort('Error: workbook with unevaluated formulas: open in Excel and save the file.')
            else:
                Logger.error_abort('Error: empty property name.')
        self.type = self.__set_string(ExcelProposalParser.HDR_PRP_TYP, 'none').lower()
        if self.type == 'none':
            Logger.log_error_or_warning('Error: {} missing type for property {}'.format(context, self.name))
        self.description = self.__set_string(ExcelProposalParser.HDR_PRP_DSC)
        self.example = self.__set_string(ExcelProposalParser.HDR_PRP_EXP)
        self.pattern = None
        self.__decode_example()
        self.group_type = self.__set_string(ExcelProposalParser.HDR_PRP_GRP)
        if self.group_type:
            self.group_type = self.group_type.lower()
        self.referenced_obj = self.__set_string(ExcelProposalParser.HDR_PRP_RFO)
        self.referenced_obj_version = self.__set_version_number(ExcelProposalParser.HDR_PRP_ROV)
        self.referenced_obj_group_type = self.__set_string(ExcelProposalParser.HDR_PRP_GRP)
        self.constant = self.__set_string(ExcelProposalParser.HDR_PRP_CON)
        self.is_derived = self.__set_string(ExcelProposalParser.HDR_PRP_DRV)
        self.format = self.__set_string(ExcelProposalParser.HDR_PRP_FMT)
        self.indexer_hint = self.__set_string(ExcelProposalParser.HDR_PRP_IDX, Constants.INDEXER_DEFAULT_HINT)
        self.frame_of_reference = self.__set_string(ExcelProposalParser.HDR_PRP_FOR)
        self.attribution_authority = self.__set_string(ExcelProposalParser.HDR_PRP_ATA)
        self.attribution_publication = self.__set_string(ExcelProposalParser.HDR_PRP_ATP)
        self.attribution_revision = self.__set_string(ExcelProposalParser.HDR_PRP_ATR)
        self.existing_standard = self.__set_string(ExcelProposalParser.HDR_PRP_EST)
        if self.__set_boolean(ExcelProposalParser.HDR_PRP_REQ):
            self.required = [self.name]
        else:
            self.required = []
        self.__check_spelling()

    def is_valid(self):
        end = 'End'
        return self.name != end and self.description != end and self.type != end

    def __decode_example(self):
        if self.example is not None and isinstance(self.example, str):
            try:
                js = json.loads(self.example)
                if isinstance(js, dict):
                    self.pattern = js.get(Constants.PATTERN)
                    if self.pattern is not None:  # only then change example
                        self.example = js.get(Constants.EXAMPLE)
                    else:
                        self.example = js
            except json.JSONDecodeError:
                pass
            except Exception:
                pass

    def __check_spelling(self):
        errors = self.spell.check_text(self.name)
        errors.update(self.spell.check_text(self.description))
        errors.update(self.spell.check_text(self.title))
        if len(errors) > 0:
            Logger.log_spelling(
                'Proposal {} Spelling [{}]: {}'.format(self.spell.context, self.name, ', '.join(errors)))

    def __set_boolean(self, idx, default=False):
        is_set, value = self.is_defined(self.prp, idx)
        if is_set:
            return value.strip().lower() == 'y'
        else:
            return default

    def __set_string(self, idx, default=None):
        is_set, value = self.is_defined(self.prp, idx)
        if is_set:
            return value
        else:
            return default

    def __set_version_number(self, idx, default=None):
        is_set, value = self.is_defined(self.prp, idx)
        if is_set and Utility.assert_semantic_version_number(value):
            return value
        return default

    def set_record(self, excel_proposal_parser: ExcelProposalParser, prp_dict: dict):
        if isinstance(prp_dict, dict):
            self.__set_record_json_schema_properties(prp_dict)
            if self.referenced_obj_group_type == Constants.NESTED:
                self.__add_nested_structure(excel_proposal_parser, prp_dict)
            elif self.referenced_obj_group_type == Constants.NESTED_ALL_OF:
                self.__add_nested_structure(excel_proposal_parser, prp_dict, True)
            else:
                if self.type == Constants.ARRAY:
                    self.__add_array_items(prp_dict)
                else:
                    self.create_pattern_or_dollar_ref(schema=prp_dict)
            return self.required

    def __add_array_items(self, prp_dict: dict):
        if self.referenced_obj in ExcelProposalParser.PRIMITIVES:
            prp_dict[Constants.ITEMS] = {Constants.TYPE: self.referenced_obj}
        else:
            prp_dict[Constants.ITEMS] = {}
            self.create_pattern_or_dollar_ref(schema=prp_dict[Constants.ITEMS])
            if len(prp_dict[Constants.ITEMS]) == 0:
                prp_dict[Constants.ITEMS] = {Constants.TYPE: self.format}

    def __add_nested_structure(self, excel_proposal_parser: ExcelProposalParser, prp_dict: dict, is_all_of=False):
        target = prp_dict
        if self.type == Constants.ARRAY:
            prp_dict[Constants.TYPE] = self.type
            if is_all_of:
                prp_dict[Constants.ITEMS] = {Constants.ALL_OF: []}
            else:
                prp_dict[Constants.ITEMS] = {Constants.TYPE: Constants.OBJECT}
            target = prp_dict[Constants.ITEMS]
        excel_proposal_parser.import_from_sheet(target, self.referenced_obj, is_all_of)

    def __is_dollar_ref(self) -> bool:
        return self.referenced_obj_group_type == Constants.ABSTRACT

    def __is_array(self) -> bool:
        return self.type == Constants.ARRAY

    def __set_record_json_schema_properties(self, prp_dict: dict):
        if self.constant:
            prp_dict[Constants.CONST] = self.constant
        elif not self.__is_array() and self.__is_dollar_ref():
            self.create_pattern_or_dollar_ref(schema=prp_dict)
        else:
            prp_dict[Constants.TYPE] = self.type

        if self.title:
            prp_dict[Constants.TITLE] = self.title
        if self.description:
            prp_dict[Constants.DESCRIPTION] = self.description
        self.set_record_decorations(prp_dict)

    def set_record_decorations(self, prp_dict: dict):
        if self.format in Constants.STRING_FORMATS or \
                (isinstance(self.format, str) and self.format.startswith('int')):  # not pure JSON
            prp_dict[Constants.FORMAT] = self.format
            if self.format.startswith('int'):
                prp_dict[Constants.PATTERN] = Constants.ANY_NUMBER_PATTERN
        if self.example is not None:
            self.__example_or_enum(prp_dict)
        if self.pattern is not None:
            prp_dict[Constants.PATTERN] = self.pattern
        derived = self.__is_derived_value_for_schema_definition()
        if derived is not None:
            prp_dict[Constants.OSDU_DERIVED_TAG] = derived
        if self.indexer_hint != Constants.INDEXER_DEFAULT_HINT:
            try:
                js = json.loads(self.indexer_hint)
                prp_dict[Constants.OSDU_INDEXING_TAG] = js
            except Exception:
                pass
        if self.frame_of_reference:
            prp_dict[Constants.OSDU_FOR_TAG] = self.frame_of_reference
        if self.attribution_authority:
            prp_dict[Constants.OSDU_ATTRIBUTION_AUTHORITY] = self.attribution_authority
        if self.attribution_publication:
            prp_dict[Constants.OSDU_ATTRIBUTION_PUBLICATION] = self.attribution_publication
        if self.attribution_revision:
            prp_dict[Constants.OSDU_ATTRIBUTION_REVISION] = self.attribution_revision
        if self.existing_standard:
            prp_dict[Constants.OSDU_EXISTING_STANDARD] = self.existing_standard

    def __is_derived_value_for_schema_definition(self) -> Union[dict, None]:
        value = None
        if self.is_derived is not None and self.is_derived.startswith('Y'):
            value = DerivedPropertiesAndRelationships.proposal_cell_to_json_schema(self.is_derived)
        return value

    def __example_or_enum(self, prp_dict: dict):
        example = self.example
        typ = prp_dict.get(Constants.TYPE, 'string')
        if isinstance(example, str):
            if example.startswith(Constants.ENUM + ':'):  # exception for enum
                ens = example[5:].split('|')
                prp_dict[Constants.ENUM] = ens
                return
            elif typ != Constants.STRING:  # PersistableReference strings must stay string!
                try:
                    example = json.loads(self.example, encoding=Constants.UTF8)
                except Exception:
                    example = self.example  # keep unchanged
        prp_dict[Constants.EXAMPLE] = example

    def create_pattern_or_dollar_ref(self, n=None, p=None, prp=None, schema=None):
        if schema is None:
            return
        if n is None:
            n = self.name
        if p is None:
            p = self.prp
        is_rfo_set, ref_obj = self.is_defined(p, ExcelProposalParser.HDR_PRP_RFO)
        is_gty_set, ref_gty = self.is_defined(p, ExcelProposalParser.HDR_PRP_GRP)
        is_rov_set, ref_ver = self.is_defined(p, ExcelProposalParser.HDR_PRP_ROV)
        if is_rfo_set and is_gty_set:
            if ref_gty.lower() == Constants.ABSTRACT:
                if is_rfo_set:
                    ref_obj = '{}.{}'.format(ref_obj, ref_ver)
                ref_obj = self.inclusion_validator(n, ref_obj)
                schema[Constants.D_REF] = Constants.create_dollar_ref(ref_gty.lower(), ref_obj)
            else:
                self.__set_item_type_if_unset(schema)
                schema[Constants.PATTERN] = Constants.create_pattern(ref_gty, ref_obj)
        if prp is not None:
            prp[self.name] = schema

    @staticmethod
    def __set_item_type_if_unset(schema: dict):
        is_not_const = schema.get(Constants.CONST, '') == ''
        if is_not_const and Constants.TYPE not in schema:  # declare type as string
            schema[Constants.TYPE] = Constants.STRING

    @staticmethod
    def is_defined(prp, idx):
        value = prp.get(ExcelProposalParser.HDR_PRP[idx], None)
        if value is not None and str(value).lower() != 'n/a':
            return True, value
        return False, None


class SemanticVersionComparison(object):

    def __init__(self, older_file: str, young_file: str):
        self.older_entity, self.older_versions, self.older_versions_s = self.__splitter(os.path.basename(older_file))
        self.young_entity, self.young_versions, self.young_versions_s = self.__splitter(os.path.basename(young_file))

    def is_versioned(self):
        return self.older_entity == self.young_entity

    def report_context(self) -> str:
        return '{}.{} -> {}'.format(self.older_entity, '.'.join(self.older_versions_s), '.'.join(self.young_versions_s))

    @staticmethod
    def __splitter(file_name: str) -> Tuple[str, list, list]:
        parts = file_name.split('.')
        if len(parts) < 5:
            return '', [0, 0, 0], ['0', '0', '0']
        versions = list()
        versions_s = list()
        for i in range(-4, -1):
            versions_s.append(parts[i])
            versions.append(int(parts[i]))
        entity_name = '.'.join(parts[0:-4])
        return entity_name, versions, versions_s


class BreakingChangeDetection(object):

    def __init__(self):
        self.files = sorted(Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT))
        self.__check_all()

    def __check_all(self):
        print('\nScanning for breaking changes...')
        older = ''
        for file in self.files:
            comparer = SemanticVersionComparison(older, file)
            if older != '' and comparer.is_versioned():
                print('Checking {}'.format(comparer.report_context()))
                errors = self.execute_comparison(older, file)
                if len(errors) > 0:
                    Logger.log_error_or_warning('Error: breaking change: {}'.format(comparer.report_context()))
                    Logger.log_error_or_warning('\n'.join(errors))
            older = file

    @staticmethod
    def execute_comparison(older: str, young: str) -> list:
        j_path = os.path.join('_jar', 'schema-validator.jar')
        command = 'java -jar {} -p "{}" -c "{}"'.format(j_path, older, young)
        # print('Checking breaking changes {}'.format(command))
        result = []
        process = subprocess.Popen(command,
                                   shell=True,
                                   stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE)
        for line in process.stderr:
            sys.stdout.write(line.decode('utf-8'))
            print('Something went seriously wrong')
            exit(-1)
        sys.stdout.flush()
        for line in process.stdout:
            response = line.decode('utf-8')
            if not response.startswith('Success'):
                sys.stdout.write(line.decode('utf-8'))
                result.append(line.decode('utf-8'))
        sys.stdout.flush()
        return result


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


class OsduSchemaComposer(object):
    """Scan proposals, transform them to Authoring schemas then compose them to Generated,
    complete OSDU compliant production schema."""

    def __init__(self):
        parser = argparse.ArgumentParser(
            description="Compose a complete OSDU compliant production schema(s).")
        parser.add_argument('-e', type=str,
                            help='The entity name to compose (must match a file name with the same name); '
                                 'no argument: generate all schemas',
                            default=None)
        parser.add_argument('-speculative', action='store_true',
                            help='Create speculative schema definitions from proposals, independent of review status.',
                            default=False)
        parser.add_argument('-force', action='store_true',
                            help='Force the re-parsing of all proposal workbooks, independent of timestamps.',
                            default=False)
        parser.add_argument('-proposal_template', action='store_true',
                            help='Force the creation of a dummy schema from the Template_Proposal.xlsx. '
                                 '(Internal use only!)',
                            default=False)
        arguments = parser.parse_args()
        # create schema properties independent of review state?
        Constants.PROPOSAL_SPECULATIVE_PROPERTY_CREATION = arguments.speculative
        self.spell = OsduSpellChecker()
        ExcelProposalParser(self.spell, arguments.force, arguments.proposal_template)
        self.assert_file_name_uniqueness()
        self.entity_dependencies = dict()
        self.example_matches = self.__get_fixed_example_matches()
        self.license_text = 'Error: License text not loaded'
        # load template and abstract resources
        self.side_car_targets = None
        self.side_car_type = ''
        self.side_car_gty = ''
        self.schema = dict()
        self.type_repo = dict()
        self.type_manifests = list()
        self.template_schema = Utility.load_json(Utility.get_template_path(Constants.TEMPLATE, True))
        self.resources = Utility.load_json(Utility.get_authoring_path(Constants.RESOURCES, True))
        self.__set_license_text()
        self.__create_authoring_manifest_records()
        self.do_one = arguments.e is not None
        if self.do_one:
            all_files = list()
            for item in arguments.e.split(','):
                all_files.append(Utility.get_authoring_path(item))
        else:
            all_files = Utility.find_files(Constants.AUTHORING_FOLDER, Constants.SCHEMA_ROOT)
        self.__add_super_classes()
        for path in all_files:
            self.inherited_from = list()
            self.raw_schema = Utility.load_json(path)
            self.schema = copy.deepcopy(self.template_schema)
            self.entity_info = self.__get_entity_info(self.raw_schema, path)
            target = Utility.get_target_path(path, Constants.GENERATED_FOLDER[0])
            print('Processing {}'.format(Utility.get_relative_path(target)))
            if not self.entity_info.is_ok():
                Logger.error_abort('Essential properties are missing in the schema: {}'.format(path))
            if self.__chase_dependencies():
                if self.__must_treat_as_abstract():
                    self.__customize_abstract()
                else:
                    self.__customize()
                    self.__add_resources()
                    self.__merge_data()
                self.__test_patterns()
                self.__test_uom_hints()
                self.__test_derived_properties()
                self.__check_spelling()
                self.__decorate_relationships(self.schema)
                os.makedirs(os.path.dirname(target), exist_ok=True)
                inherited = self.schema.get(Constants.X_INHERITING_FROM, list())
                inherited.extend(self.inherited_from)
                self.schema[Constants.X_INHERITING_FROM] = inherited
                status = 'Generated'
                Utility.save_json(self.schema, target)
                dep_entry = self.entity_dependencies.get(self.entity_info.entity_version(), dict())
                register = len(dep_entry) > 0
                sc = self.schema.get(Constants.X_SIDE_CAR)
                if sc is not None:
                    dep_entry[Constants.X_SIDE_CAR] = sc
                dep_entry[Constants.SYS_KIND] = self.schema[
                    Constants.X_SCHEMA_SOURCE]
                if register:
                    self.__register_type(target)
            else:
                status = 'Failed:  '
                Logger.log_error_or_warning('{} {}'.format(status, Utility.get_relative_path(target)))
            print('{} {}'.format(status, Utility.get_relative_path(target)))
        self.__save_dependencies()
        self.__save_type_repo()
        ChangeReport(self.entity_dependencies)
        Logger.report()
        self.spell.export()

    def __must_treat_as_abstract(self) -> bool:
        if self.entity_info.group_type in Constants.NO_SYSTEM_PROPERTIES_GROUP_TYPES:
            return True
        else:
            generic = self.__make_generic_name(self.entity_info.group_type)
            return generic == self.entity_info.entity_type

    def __customize_abstract(self):
        self.schema = {Constants.LICENSE_KEY: self.license_text}
        for k, v in self.raw_schema.items():  # leave it untouched
            self.schema[k] = v
            if k == Constants.D_SCHEMA:
                kind = self.__kind_from_entity_info(self.entity_info)
                self.schema[Constants.X_SCHEMA_SOURCE] = kind

    def __set_license_text(self):
        license_txt = Utility.get_template_path(Constants.LICENSE_TEXT, True, ignore_extension=True)
        with open(license_txt, "r", encoding=Constants.UTF8) as text_file:
            license_text = text_file.readlines()
        year = str(datetime.date.today().year)
        self.license_text = license_text[0].replace('YYYY', year)
        self.template_schema[Constants.LICENSE_KEY] = self.license_text

    def __register_type(self, target):
        if self.entity_info.group_type != Constants.ABSTRACT:
            entity = self.entity_info.entity_type
            ref_target = self.type_repo.get(entity, target)
            if target >= ref_target:
                self.type_repo[entity] = target

    def __save_type_repo(self):
        if Constants.REFERENCE_VALUES_REPO is None or self.do_one:
            return
        grp_type_constant = 'GroupType'
        type_version = pathlib.Path(self.type_repo.get('Type', '')).as_posix().split('/')[-1].replace(
            Constants.JSON_EXTENSION, '')
        record_kind = '{}:{}:type.{}'.format(Constants.DEFAULT_KIND_AUTHORITY, Constants.WKS,
                                             type_version.replace('.', ':', 1))
        print('\nGenerating {}'.format(Constants.TYPE_MANIFESTS.format(type_version)))
        if len(type_version) == 0:
            Logger.error_abort('Error: no Type schema found.')
        for entity, path in self.type_repo.items():
            if Constants.skip_this(entity):
                continue
            schema = Utility.load_json(path)
            description = schema.get('description', 'No description provided.')
            group_type, schema_kind = self.__kind_from_entity_file_name(entity, path)
            if schema_kind is None:
                Logger.log_error_or_warning('Error: unexpected file name {}'.format(path))
                continue
            schema_id = schema.get(Constants.D_ID, 'Not specified')
            schema_version = schema.get(Constants.D_SCHEMA, 'http://json-schema.org/draft-07/schema#')
            governance_model = schema.get(Constants.X_GOVERNANCE_MODEL, 'LOCAL')
            governance_authorities = schema.get(Constants.X_GOVERNANCE_AUTHORITIES, Constants.DEFAULT_AUTHORITY)
            data_record = {
                'Name': entity,
                'Description': description,
                'Schema': schema_version,
                'SchemaID': schema_id,
                'SchemaKind': schema_kind,
                'GroupType': group_type,
                'IsReferenceValueType': self.__is_schema_a_type(schema),
                'GovernanceAuthorities': governance_authorities
            }
            self.__customize_type_record(schema, data_record, governance_model, governance_authorities)
            manifest = self.__make_manifest(data_record, record_kind)
            self.type_manifests.append(manifest)
        path = os.path.join(Constants.REFERENCE_VALUES_REPO, *Constants.MANIFESTS_FOLDER, Constants.TYPE_GROUP_TYPE,
                            Constants.TYPE_MANIFESTS.format(type_version))
        # provide a decent sorting in the array by group-type and name
        self.type_manifests = sorted(self.type_manifests,
                                     key=lambda x: x[Constants.SYS_DATA][grp_type_constant] + x[Constants.SYS_DATA][
                                         'Name'])
        manifest = {Constants.SYS_KIND: 'osdu:wks:Manifest:1.0.0', Constants.MANIFEST_REF_DATA: self.type_manifests}
        Utility.save_json(manifest, path)
        print('Generated {}'.format(path))

    def __customize_type_record(self, schema: dict, data_record: dict,
                                governance_model: str, governance_authorities: list):
        natural_keys_dict = dict()
        natural_keys = list()
        self.__extract_natural_keys(schema, natural_keys_dict)
        if len(natural_keys_dict) > 0:
            for key in sorted(natural_keys_dict.keys()):
                natural_keys.append(natural_keys_dict[key])
        self.__customize_governance_authorities(governance_authorities)
        if len(natural_keys) > 0:
            data_record['NaturalKeys'] = natural_keys
        if self.__is_schema_a_type(schema) or governance_model != 'LOCAL':
            data_record['GovernanceModel'] = governance_model

    @staticmethod
    def __kind_from_entity_info(entity_info: EntityInfo):
        parts = list()
        if entity_info.group_type_folder not in Constants.NO_SYSTEM_PROPERTIES_GROUP_TYPES:
            parts.append(entity_info.group_type)
        parts.append(entity_info.entity_type)
        entity_type = Constants.SEPARATOR_UNESCAPED.join(parts)

        schema_kind = '{}:{}:{}:{}.{}.{}'.format(Constants.DEFAULT_KIND_AUTHORITY, Constants.WKS,
                                                 entity_type, entity_info.major_version, entity_info.minor_version,
                                                 entity_info.patch_version)
        return schema_kind

    @staticmethod
    def __kind_from_entity_file_name(entity: str, path: str):
        fnp = path.split(os.sep)[-1].split('.')
        if len(fnp) < 5:
            return None, None
        entity_type_parts = list()
        folder = OsduSchemaComposer.__get_group_from_entity(path)
        if folder not in Constants.NO_SYSTEM_PROPERTIES_GROUP_TYPES:
            entity_type_parts.append(folder)
            group_type = folder
        else:
            group_type = 'None'
        entity_type_parts.append(entity)
        entity_type = Constants.SEPARATOR_UNESCAPED.join(entity_type_parts)
        schema_kind = '{}:{}:{}:{}.{}.{}'.format(Constants.DEFAULT_KIND_AUTHORITY, Constants.WKS,
                                                 entity_type, fnp[-4], fnp[-3], fnp[-2])
        return group_type, schema_kind

    @staticmethod
    def __customize_governance_authorities(governance_authorities):
        for i, aut in enumerate(governance_authorities):
            governance_authorities[i] = aut.replace(Constants.DEFAULT_SRN_NAMESPACE,
                                                    Constants.MANIFEST_SRN_NAMESPACE).replace(
                Constants.SRN_NAMESPACE_PREFIX, Constants.MANIFEST_SRN_NAMESPACE)

    def __extract_natural_keys(self, schema: Union[dict, list, str], natural_keys: dict, nested_path=None):
        if nested_path is None:
            nested_path = list()
        if isinstance(schema, dict):
            self.__iterate_dict_and_extract(natural_keys, nested_path, schema)
        elif isinstance(schema, list):
            for item in schema:
                self.__extract_natural_keys(item, natural_keys, nested_path)

    def __iterate_dict_and_extract(self, natural_keys: dict, nested_path: list, schema: dict):
        if Constants.X_NATURAL_KEY in schema:
            priority = schema[Constants.X_NATURAL_KEY]
            natural_keys[priority] = '.'.join(nested_path)
        else:
            for key, value in schema.items():
                if key == '$ref':
                    self.__load_schema_and_iterate(natural_keys, nested_path, value)
                else:
                    self.__iterate_to_extract(key, natural_keys, nested_path, value)

    def __iterate_to_extract(self, key: str, natural_keys: dict, nested_path: list, schema: Union[dict, list, str]):
        real_key = key not in ['properties', 'allOf', 'oneOf']
        if real_key:
            nested_path.append(key)
        self.__extract_natural_keys(schema, natural_keys, nested_path)
        if real_key:
            nested_path.pop()

    def __load_schema_and_iterate(self, natural_keys: dict, nested_path: list, schema_id: str):
        if schema_id.startswith(Constants.HASH_DEFINITIONS):
            fragment = schema_id.split('/')[-1]
            n_schema = self.schema.get('definitions', dict()).get(fragment, dict())
        else:
            path = Utility.find_file(schema_id.split('/')[-1], Constants.GENERATED_FOLDER,
                                     root=Constants.SCHEMA_ROOT)
            if path is not None:
                n_schema = Utility.load_json(path)
            else:
                Logger.log_error_or_warning('Error: could not resolve schema reference {}'.format(schema_id))
                return
        self.__extract_natural_keys(n_schema, natural_keys, nested_path)

    @staticmethod
    def __make_manifest(record, record_kind):
        type_id = '{}:type{}Type:{}'.format(Constants.MANIFEST_SRN_NAMESPACE, Constants.SEPARATOR_UNESCAPED,
                                            record['Name'])
        manifest = {
            Constants.SYS_ID: type_id,
            Constants.SYS_KIND: record_kind,
            Constants.SYS_ACL: {'owners': [Constants.DATA_OWNERS_GROUP], 'viewers': [Constants.DATA_VIEWERS_GROUP]},
            Constants.SYS_LEGAL: {'legaltags': Constants.LEGAL_TAGS,
                                  'otherRelevantDataCountries': Constants.OTHER_RELEVANT_COUNTRIES
                                  },
            Constants.SYS_DATA: record
        }
        return manifest

    @staticmethod
    def __is_schema_a_type(schema):
        try:
            for prp in schema[Constants.PROPERTIES][Constants.SYS_DATA][Constants.ALL_OF]:
                if Constants.D_REF in prp and 'AbstractReferenceType' in prp[Constants.D_REF]:
                    return True
            return False
        except KeyError:
            return False

    def __save_dependencies(self):
        path = os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, Constants.DEPENDENCIES)
        if self.do_one and os.path.exists(path):  # file exists, merge
            dependencies = self.entity_dependencies  # park
            self.entity_dependencies = Utility.load_json(path)  # load all
            for key, value in dependencies.items():
                self.entity_dependencies[key] = value  # merge freshly processed
        Utility.save_json(self.entity_dependencies, path, sort_keys=True)  # save

    @staticmethod
    def __get_group_from_entity(entity: str):
        if os.path.isfile(entity):
            return os.path.basename(os.path.dirname(entity))
        elif not entity.endswith(Constants.JSON_EXTENSION):
            entity = Utility.make_json_extension(entity)
        path = Utility.find_file(entity, Constants.AUTHORING_FOLDER, Constants.SCHEMA_ROOT)
        if path is not None:
            return os.path.basename(os.path.dirname(path))
        return None

    def __add_super_classes(self):
        for value in Constants.ABSTRACTIONS.values():
            key = Constants.WILDCARD + value + Constants.WILDCARD
            self.entity_dependencies[key] = {'dependencies': [],
                                             'inherited_from': [],
                                             'relations': [],
                                             'entity_name': value,
                                             'group': Constants.ABSTRACT}

    def __chase_dependencies(self) -> bool:
        if Constants.skip_this(self.entity_info.entity_version()) or \
                self.entity_info.entity_type.startswith(Constants.PROPOSAL_TEMPLATE.split('.')[0]):
            return True
        my_dependencies = list()
        my_relations = list()
        self.__extract_side_car_info()
        self.__process(self.raw_schema, my_dependencies, my_relations, self.entity_info.entity_type)
        self.entity_dependencies[self.entity_info.entity_version()] = {'dependencies': my_dependencies,
                                                                       'inherited_from': self.inherited_from,
                                                                       'relations': my_relations,
                                                                       'entity_name': self.entity_info.entity_type,
                                                                       'group': self.entity_info.group_type}
        for dep in my_dependencies:
            path = Utility.get_authoring_path(dep)
            if not os.path.isfile(path):
                Logger.log_error_or_warning('Error: referencing a non existing schema fragment: {}'.format(dep))
                return False
        return True

    def __extract_side_car_info(self):
        self.side_car_gty = ''
        self.side_car_type = ''
        self.side_car_targets = None
        sc = self.raw_schema.get(Constants.X_SIDE_CAR)
        if isinstance(sc, list):
            self.side_car_targets = sc
            for sci in self.side_car_targets:
                if Constants.GROUP_TYPE_LABEL not in sci:
                    sci[Constants.GROUP_TYPE_LABEL] = Constants.ANY_GROUP
                if Constants.ENTITY_TYPE_LABEL not in sci:
                    sci[Constants.ENTITY_TYPE_LABEL] = Constants.ANY_OBJECT
        elif isinstance(sc, str) and sc.count(':') >= 3:
            side_car_type = sc.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[-1]
            side_car_gty = sc.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[0]
            element = dict()
            element[Constants.GROUP_TYPE_LABEL] = side_car_gty
            if side_car_type != Constants.ANY_OBJECT:
                element[Constants.ENTITY_TYPE_LABEL] = side_car_type
            self.side_car_targets = [element]

    def __process(self, raw, my_dependencies, my_relations, root='root', array=False):
        cardinality = '1'
        if array:
            cardinality = Constants.CARDINALITY_MANY
        if isinstance(raw, dict):
            if Constants.D_REF in raw:
                self.__process_d_ref(cardinality, my_dependencies, my_relations, raw, root)
            elif self.__is_relationship_pattern(raw) and root != Constants.SYS_ID:
                # This reports relationships without ID or IDs
                # if not (root.endswith('ID') or root.endswith('IDs')):
                #     Logger.log_error_or_warning(
                #         'Warning: Non OSDU standard, property should end with ID: {}'.format(root))
                self.__process_pattern(cardinality, my_relations, raw, root)
            else:
                self.__process_items_and_properties(array, my_dependencies, my_relations, raw, root)
        elif isinstance(raw, list):
            for item in raw:
                self.__process(item, my_dependencies, my_relations, root, array=array and root == 'oneOf')

    @staticmethod
    def __is_relationship_pattern(raw):
        is_relationship = False
        if isinstance(raw, dict):
            pattern = raw.get(Constants.PATTERN, 'None')
            if pattern != Constants.ANY_KIND_PATTERN and pattern.startswith(Constants.SRN_NAMESPACE_PREFIX_P):
                is_relationship = True
        return is_relationship

    def __process_items_and_properties(self, array, my_dependencies, my_relations, raw, root):
        for key, value in raw.items():
            if array:
                if key in [Constants.ITEMS,
                           Constants.PROPERTIES]:  # not interesting sub-structure (JSON schema artefact)
                    k = root
                elif key == 'oneOf':
                    k = key
                else:
                    k = '{}.{}'.format(root, key)  # keep the context
            else:
                k = key
            self.__process(value, my_dependencies, my_relations, k,
                           array or self.__is_array(value) or key == Constants.ITEMS)

    def __process_pattern(self, cardinality, my_relations, raw, root):
        typ = raw.get(Constants.TYPE)
        if typ is None or typ != Constants.STRING:
            Logger.log_error_or_warning('Error: missing or non-string type for entity {}, relation property {}.'.format(
                self.entity_info.entity_type, root))
        groups, entities = Constants.unpack_pattern(raw[Constants.PATTERN])
        if len(groups) == 0 and len(entities) == 0:
            Logger.log_error_or_warning(
                'Error: relationship pattern for {} does not resolve: {}'.format(root, raw[Constants.PATTERN]))
        for i in range(0, len(entities)):
            entity = entities[i]
            group = groups[i]
            path_check = Utility.get_authoring_path(entity, False)
            if path_check is None and (entity != Constants.ANY_OBJECT and Constants.ANY_PATTERN not in entity and
                                       Constants.ANY_ENTITY_PATTERN not in entity):
                Logger.log_error_or_warning(
                    'Error on entity {}, property {}: target entity {} is not defined as schema.'.format(
                        self.entity_info.entity_type, root, entity))
            r = {'name': root, 'targetGroup': group, 'targetEntity': entity, Constants.TYPE: 'relation',
                 'cardinality': cardinality}
            self.__set_side_car_relation_flag(entity, group, r)
            my_relations.append(r)

    def __set_side_car_relation_flag(self, entity: str, group_type: str, r: dict):
        if isinstance(self.side_car_targets, list):
            for sc in self.side_car_targets:
                if sc.get(Constants.GROUP_TYPE_LABEL, '') == group_type and \
                        sc.get(Constants.ENTITY_TYPE_LABEL, '') == entity:
                    r[Constants.X_SIDE_CAR] = True

    def __process_d_ref(self, cardinality, my_dependencies, my_relations, raw, root):
        value = raw[Constants.D_REF]
        if not value.startswith('#/definitions/'):  # ignore internal references
            parts = value.split('/')
            entity = parts[-1].replace(Constants.JSON_EXTENSION, '')
            group = self.__get_group_from_entity(parts[-1])
            if group is not None:
                if entity not in my_dependencies:
                    my_dependencies.append(entity)
                    self.__update_inherited_from(entity)
                name = root
                my_relations.append(
                    {'name': name, 'targetGroup': group, 'targetEntity': entity, Constants.TYPE: 'composition',
                     'cardinality': cardinality})
            else:
                Logger.error_abort('Error: incorrect schema inclusion reference format: {}.'.format(value))

    def __update_inherited_from(self, entity: str):
        et = entity.split('.')[0]
        version = entity.replace(et + '.', '')
        inherited = Constants.ABSTRACTIONS.get(et)
        if inherited and inherited not in self.inherited_from:
            kind = '{}:{}:{}:{}'.format(Constants.DEFAULT_KIND_AUTHORITY, Constants.WKS, et, version)
            self.inherited_from.append({'name': inherited, 'kind': kind})

    @staticmethod
    def __is_array(value):
        if isinstance(value, dict):
            return Constants.TYPE in value and value[Constants.TYPE] == Constants.ARRAY
        return False

    def __customize(self):
        kind = self.__kind_from_entity_info(self.entity_info)
        self.schema[Constants.X_SCHEMA_SOURCE] = kind
        schema_as_string = json.dumps(self.schema)
        schema_as_string = schema_as_string.replace('$$group-type-folder$$', self.entity_info.group_type_folder)
        schema_as_string = schema_as_string.replace('$$EntityType$$', self.entity_info.entity_type)
        schema_as_string = schema_as_string.replace('$$version$$', str(self.entity_info.version()))
        self.schema = json.loads(schema_as_string, encoding=Constants.UTF8)
        self.schema[Constants.DESCRIPTION] = self.entity_info.description
        if self.raw_schema and Constants.OSDU_REVIEW_STATUS in self.raw_schema:
            self.schema[Constants.OSDU_REVIEW_STATUS] = self.raw_schema[Constants.OSDU_REVIEW_STATUS]

    def __add_resources(self):
        data = self.schema[Constants.PROPERTIES].get(Constants.SYS_DATA)
        if data is None:
            data = Constants.DUMMY_DATA_BLOCK
        else:
            self.schema[Constants.PROPERTIES].pop(Constants.SYS_DATA)

        for key, resource in self.resources[Constants.PROPERTIES].items():
            self.schema[Constants.PROPERTIES][key] = resource
        # take care of the required properties
        for required_item in self.resources[Constants.REQUIRED]:
            if required_item not in self.schema[Constants.REQUIRED]:
                self.schema[Constants.REQUIRED].append(required_item)
        # adjust group type and fix it
        self.schema[Constants.PROPERTIES][Constants.SYS_ID][Constants.PATTERN] = self.__set_id_pattern()
        self.schema[Constants.PROPERTIES][Constants.SYS_ID][Constants.EXAMPLE] = self.__set_id_example()
        self.schema[Constants.PROPERTIES][Constants.SYS_KIND][Constants.EXAMPLE] = self.__set_kind_example()
        self.schema[Constants.PROPERTIES][Constants.SYS_DATA] = data

    def __merge_data(self):
        try:
            self.schema[Constants.PROPERTIES][Constants.SYS_DATA][Constants.ALL_OF].append(Constants.COMMON_RESOURCES)
            if Constants.ALL_OF in self.raw_schema:  # simple, just copy
                self.schema[Constants.PROPERTIES][Constants.SYS_DATA][Constants.ALL_OF].extend(self.raw_schema[
                                                                                                   Constants.ALL_OF])
            else:  # flattened structure - to enable ExtensionProperties, we need to inject an "allOf"
                individuals = {Constants.TYPE: Constants.OBJECT,
                               Constants.PROPERTIES: self.raw_schema[Constants.PROPERTIES]}
                if Constants.REQUIRED in self.raw_schema:
                    individuals[Constants.REQUIRED] = self.raw_schema[Constants.REQUIRED]
                self.schema[Constants.PROPERTIES][Constants.SYS_DATA][Constants.ALL_OF].append(individuals)
            extensions = {Constants.TYPE: Constants.OBJECT,
                          Constants.PROPERTIES: {'ExtensionProperties': Constants.EMPTY_OBJECT}}
            self.schema[Constants.PROPERTIES][Constants.SYS_DATA][Constants.ALL_OF].append(extensions)
            self.__copy_definitions()
            # copy x-osdu tags
            for tag, prp in self.raw_schema.items():
                if tag.startswith('x-osdu-'):
                    self.schema[tag] = prp
        except KeyError as err:
            Logger.error_abort('Unexpected schema error: {}.'.format(str(err)))

    def __copy_definitions(self):
        source = self.raw_schema.get('definitions')
        if source:
            definitions = self.schema.get('definitions', dict())
            for key, value in source.items():
                definitions[key] = value
            self.schema['definitions'] = definitions

    def __set_id_pattern(self):
        if self.entity_info.entity_type.startswith('Abstract'):  # special case for manifest record types
            e_name = Constants.ANY_ENTITY_PATTERN
        else:
            e_name = self.entity_info.entity_type
        return '{}:{}{}{}:{}$'.format(Constants.SRN_NAMESPACE_PREFIX_P, self.entity_info.group_type,
                                      Constants.SLASH_SEPARATOR, e_name, Constants.ANY_PATTERN)

    def __set_id_example(self):
        guid = uuid.uuid5(uuid.NAMESPACE_URL, 'Unique{}{}{}'.format(self.entity_info.group_type,
                                                                    Constants.SEPARATOR_UNESCAPED,
                                                                    self.entity_info.entity_type))  # deterministic guid
        return '{}:{}{}{}:{}'.format(Constants.SRN_NAMESPACE_PREFIX, self.entity_info.group_type,
                                     Constants.SEPARATOR_UNESCAPED, self.entity_info.entity_type, guid)

    def __set_kind_example(self):
        return 'osdu:wks:{}:{}.{}.{}'.format(self.entity_info.kind_entity_type(), self.entity_info.major_version,
                                             self.entity_info.minor_version, self.entity_info.patch_version)

    def __test_patterns(self):
        patterns = dict()
        self.__find_patterns(self.schema, patterns)
        for pattern, value in patterns.items():
            f = re.compile(pattern)
            n_matches = 0
            n_mismatches = 0
            for ex in self.example_matches:
                matches = f.search(ex)
                if matches:
                    n_matches += 1
                else:
                    n_mismatches += 1
            if n_mismatches == 0 or n_matches == 0:
                Logger.log_error_or_warning('Warning: no examples matching this pattern: {}'.format(pattern))

    def __test_derived_properties(self):
        derived_properties = DerivedPropertiesAndRelationships()
        self.__find_derived_property_info(self.schema, '', derived_properties)
        for rel_name, infos in derived_properties.derived_property_info.items():
            for info in infos:
                pattern = derived_properties.name_to_pattern.get(rel_name)
                groups, entities = Constants.unpack_pattern(pattern)
                for i, entity in enumerate(entities):
                    self.__check_that_property_exists_in_target(entity, info)
                if len(entities) == 0:
                    prp = info.get(DerivedPropertiesAndRelationships.DERIVE_PROPERTY_NAME).split('.')[-1]
                    Logger.log_error_or_warning(
                        'Error in derived property for entity {} {}; target could not be found via pattern {}.'.
                            format(self.entity_info.entity_type, prp, pattern))

    def __check_that_property_exists_in_target(self, entity, info):
        search_for = '{}.*{}'.format(entity, Constants.JSON_EXTENSION)
        paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT, search_for)
        if len(paths) > 0:
            target_schema = Utility.load_json(paths[0])
            prp_list = dict()
            self.__create_property_list(target_schema, '', prp_list)
            check = '.data.{}.{}'.format(
                info.get(DerivedPropertiesAndRelationships.TARGET_PROPERTY, ''), Constants.TYPE)
            if check not in prp_list.keys():
                Logger.log_error_or_warning(
                    'Error in derived property definition: entity {}, derived property {}.'.
                        format(self.entity_info.entity_type, info.get('sourceProperty')))
            elif prp_list[check] != info[DerivedPropertiesAndRelationships.EXPECTED_TYPE]:
                Logger.log_error_or_warning(
                    'Error in derived property, mismatching value types: entity {}, derived property {}.'.
                        format(self.entity_info.entity_type, info.get('sourceProperty')))

    def __find_derived_property_info(self, schema: Any, cumulative_key: str,
                                     derived_properties: DerivedPropertiesAndRelationships):
        if isinstance(schema, dict):
            self.__find_derived_property_info_in_dict(schema, cumulative_key, derived_properties)
        elif isinstance(schema, list):
            for fragment in schema:
                self.__find_derived_property_info(fragment, cumulative_key, derived_properties)

    def __find_derived_property_info_in_dict(self, schema: dict, cumulative_key: str,
                                             derived_properties: DerivedPropertiesAndRelationships):
        for key, fragment in schema.items():
            derived = schema.get(Constants.OSDU_DERIVED_TAG)
            pattern = schema.get(Constants.PATTERN)
            p_type = schema.get(Constants.TYPE, '')
            if derived is not None and key == Constants.TYPE:
                relation = derived.get(DerivedPropertiesAndRelationships.DERIVE_PROPERTY_NAME)
                target_property = derived.get(DerivedPropertiesAndRelationships.TARGET_PROPERTY)
                derived_properties.add_derived_info(cumulative_key, relation, target_property, p_type)
            elif pattern is not None and key == Constants.TYPE:
                derived_properties.add_property_name_to_pattern_lookup(cumulative_key.split('.')[-1], pattern)
            else:
                k = self.__filter_json_artefacts(schema, cumulative_key, key)
                self.__find_derived_property_info(fragment, k, derived_properties)

    @staticmethod
    def __create_property_list(schema: Any, cumulative_key: str, prp_list: dict):
        if isinstance(schema, dict):
            p_type = schema.get(Constants.TYPE)
            for key, fragment in schema.items():
                k = OsduSchemaComposer.__filter_json_artefacts(schema, cumulative_key, key)
                if p_type is not None:
                    prp_list[k] = p_type
                OsduSchemaComposer.__create_property_list(fragment, k, prp_list)
        elif isinstance(schema, list):
            for fragment in schema:
                OsduSchemaComposer.__create_property_list(fragment, cumulative_key, prp_list)

    @staticmethod
    def __filter_json_artefacts(schema: Any, cumulative_key: str, key: str) -> str:
        if isinstance(schema, dict) and \
                schema.get(Constants.TYPE, '') == Constants.OBJECT and key == Constants.PROPERTIES or \
                key == 'allOf' or key == 'oneOf':
            result = cumulative_key
        else:
            result = cumulative_key + '.' + key
        return result

    def __test_uom_hints(self):
        uom_hints = {Constants.PROPERTIES: list(), 'unitReferences': list()}
        self.__find_uom_hints(self.schema, '', uom_hints)
        for uom_spec in uom_hints['unitReferences']:
            for prp, uom in uom_spec.items():
                found = self.__search_referenced_uom_property(prp, uom, uom_hints[Constants.PROPERTIES])
                if not found:
                    Logger.log_error_or_warning(
                        'Error: {} has "{}" with UOM_via_property, which refers to property "{}", '
                        'which is not found in the schema.'.format(self.entity_info.entity_type,
                                                                   prp.split('.')[-1], uom))

    def __search_referenced_uom_property(self, prp, uom, property_candidates):
        found = False
        for p in property_candidates:
            if p.endswith(uom):
                double_check = prp.replace(prp.split('.')[-1], uom) == p
                if not double_check:
                    Logger.log_error_or_warning(
                        'Warning: {}: UOM_via_property reference not same level for "{}" "{}". '
                        'The normalizer may not support that.'.format(self.entity_info.entity_type, prp, p))
                found = True
        return found

    def __check_spelling(self):
        self.spell.context = '{}/{}.{}.{}.{}'.format(self.entity_info.group_type, self.entity_info.entity_type,
                                                     self.entity_info.major_version, self.entity_info.minor_version,
                                                     self.entity_info.patch_version)
        self.__traverse_schema_for_spelling(self.spell, self.schema, self.entity_info.entity_type, 'Root')

    @staticmethod
    def __traverse_schema_for_spelling(spell: OsduSpellChecker, schema, entity: str, key: str):
        if isinstance(schema, dict):
            title = schema.get(Constants.TITLE, None)
            description = schema.get(Constants.DESCRIPTION, None)
            errors = spell.check_text(key)
            errors.update(spell.check_text(description))
            errors.update(spell.check_text(title))
            if len(errors) > 0:
                Logger.log_spelling(
                    'Generated {} Spelling [{} {}]: {}'.format(spell.context, entity, key, ', '.join(errors)))

            for key, value in schema.items():
                OsduSchemaComposer.__traverse_schema_for_spelling(spell, value, entity, key)
        elif isinstance(schema, list):
            for value in schema:
                OsduSchemaComposer.__traverse_schema_for_spelling(spell, value, entity, key)

    @staticmethod
    def __find_patterns(schema, patterns):
        if isinstance(schema, dict):
            if Constants.PATTERN in schema:
                pattern = schema[Constants.PATTERN]
                patterns[pattern] = {'old': pattern}
            else:
                for key, value in schema.items():
                    OsduSchemaComposer.__find_patterns(value, patterns)
        elif isinstance(schema, list):
            for item in schema:
                OsduSchemaComposer.__find_patterns(item, patterns)

    @staticmethod
    def __find_uom_hints(schema, cumulative_key: str, uom_hints):
        if isinstance(schema, dict):
            OsduSchemaComposer.__find_uom_hints_in_dict(schema, cumulative_key, uom_hints)
        elif isinstance(schema, list):
            for item in schema:
                OsduSchemaComposer.__find_uom_hints(item, cumulative_key, uom_hints)

    @staticmethod
    def __find_uom_hints_in_dict(schema: dict, cumulative_key: str, uom_hints: dict):
        if Constants.OSDU_FOR_TAG in schema:
            uom_hint = schema[Constants.OSDU_FOR_TAG]
            if uom_hint.startswith('UOM_via_property'):
                uom_hint = uom_hint.split(':')[-1]
                element = {cumulative_key: uom_hint}
                uom_hints['unitReferences'].append(element)
        else:
            for key, value in schema.items():
                k = cumulative_key + '.' + key
                if OsduSchemaComposer.__is_a_relation_candidate(value):
                    uom_hints[Constants.PROPERTIES].append(k)
                OsduSchemaComposer.__find_uom_hints(value, k, uom_hints)

    @staticmethod
    def __is_a_relation_candidate(schema) -> bool:
        if isinstance(schema, dict):
            p_type = schema.get(Constants.TYPE)
            if p_type and p_type == Constants.STRING:
                return True
        return False

    @staticmethod
    def __get_fixed_example_matches():
        examples = [
            '40dDEB359BF82F91b5d647AdBF4A8CA7',  # MD5 checksum
            'namespace:workspace' + Constants.SEPARATOR_UNESCAPED +
            'Workspace:UniqueName-7a7584f2-9a23-5109-b9cd-fa6817d00aa7:911338',
            # wildcard pattern
            'namespace:master-data' + Constants.SEPARATOR_UNESCAPED + 'SomeProject:UniqueName$%&:',
            'namespace:master-data' + Constants.SEPARATOR_UNESCAPED + 'SomeSurvey:UniqueName$%&:',
            'namespace:work-product-component' + Constants.SEPARATOR_UNESCAPED + 'SomeActivity:UniqueName$%&:',
            'authority:namespace:SomeEntity:2.7.112',  # Kind
            'authority:namespace:some-group' + Constants.SEPARATOR_UNESCAPED + 'SomeEntity:2.7.112',  # Kind
            'YES', 'NO', 'PLANNED', 'ACTUAL', 'TOPDOWN', 'BOTTOMUP', 'OPENHOLE', 'CASEDHOLE', 'CEMENTEDHOLE',
            'REGULAR', 'DISCRETE', 'SOURCE',
            'some.body@organisation.net',  # email as in acl
            'XX',  # 2-letter country code as in legal
            'compliant',  # AbstractLegaltags status
            'XXX',  # matches nothing
            '2476492310478788247734784',  # large number as string
            '24764923104787x8824773474',  # invalid large number as string
        ]
        all_files = Utility.find_files(Constants.AUTHORING_FOLDER, Constants.SCHEMA_ROOT)
        for file in all_files:
            examples.extend(OsduSchemaComposer.__create_entity_ref_examples(file))
        return examples

    @staticmethod
    def __create_entity_ref_examples(file_name):
        entity = OsduSchemaComposer.__extract_entity_name_from_path(os.path.basename(file_name))
        group = os.path.basename(os.path.dirname(file_name))
        guid = uuid.uuid5(uuid.NAMESPACE_URL, '{}/{}'.format(group, entity))  # deterministic guid
        example = '{}:{}{}{}:UniqueName-{}'.format(Constants.SRN_NAMESPACE_PREFIX,
                                                   group, Constants.SEPARATOR_UNESCAPED, entity, guid)
        return [example, example + ':123456', '_invalid_' + example, '_invalid' + example + ':123456']

    @staticmethod
    def __extract_entity_name_from_path(path: str) -> str:
        entity_path = path.split('/')[-1].replace(Constants.JSON_EXTENSION, '')
        versions = entity_path.split('.')
        try:
            sem_version = '.' + '.'.join(versions[-3:])
            result = entity_path.replace(sem_version, '')
            return result
        except (ValueError, IndexError) as err:
            Logger.error_abort(
                'Error: Invalid version {} for schema in {}. {}'.format(entity_path, path, str(err)))

    @staticmethod
    def __get_entity_info(schema, path):
        if isinstance(schema, dict) and Constants.D_ID in schema:
            path = pathlib.Path(path).as_posix()
            ei = EntityInfo()
            did = schema[Constants.D_ID].replace(Constants.JSON_EXTENSION, '')  # strip extension
            #   "$id": "https://schema.osdu.opengroup.org/json/smds/master-data/Wellbore.1.0.0.json",
            entity_id = did.split('/')[-1]
            group_id = did.split('/')[-2]
            entity_path = path.split('/')[-1].replace(Constants.JSON_EXTENSION, '')
            group_path = path.split('/')[-2]
            OsduSchemaComposer._report_inconsistencies(group_id, group_path, entity_id, entity_path)
            ei.group_type = group_path
            ei.group_type_folder = group_path
            versions = entity_path.split('.')
            try:
                ei.major_version = int(versions[-3])
                ei.minor_version = int(versions[-2])
                ei.patch_version = int(versions[-1])
                sem_version = '.' + '.'.join(versions[-3:])
                ei.entity_type = entity_path.replace(sem_version, '')
            except (ValueError, IndexError) as err:
                Logger.error_abort(
                    'Error: Invalid version {} for schema in {}. {}'.format(entity_path, path, str(err)))

            # title
            if Constants.TITLE in schema:
                ei.title = schema[Constants.TITLE]
            else:
                ei.title = ei.entity_type
                Logger.log_error_or_warning(
                    'Warning: The title property is missing in the schema: {}'.format(ei.entity_type))
            # description
            if Constants.DESCRIPTION in schema:
                ei.description = schema[Constants.DESCRIPTION]
            else:
                ei.description = 'The {} entity. TODO: improve.'.format(ei.entity_type)
                Logger.log_error_or_warning("Warning: The entity's description is missing: {}".format(ei.entity_type))
            return ei
        else:
            Logger.error_abort('Invalid entity type schema in {}.'.format(path))

    @staticmethod
    def _report_inconsistencies(group_id, group_path, entity_id, entity_path):
        if entity_id != entity_path:
            Logger.log_error_or_warning('Warning: inconsistent entity name in $id ({}) and file name ({}). '
                                        'The generated schema will use the file name derived '
                                        'entity.'.format(entity_id, entity_path))
        if group_id != group_path and not entity_id.startswith(Constants.GENERIC):
            Logger.log_error_or_warning('Warning: inconsistent group name in $id ({}) and file name({}). '
                                        'The generated schema will use the file name derived '
                                        'group.'.format(group_id, group_path))

    @staticmethod
    def assert_file_name_uniqueness():
        all_files = Utility.find_files(Constants.AUTHORING_FOLDER, Constants.SCHEMA_ROOT)
        unique_names = dict()
        for file in all_files:
            entity = os.path.basename(file).split('.')[0]
            if entity not in unique_names:
                unique_names[entity] = list()
            unique_names[entity].append(file)
        unique = True
        for key, value in unique_names.items():
            if len(value) > 1:
                unique = OsduSchemaComposer.__check_whether_files_are_in_different_group_types(key, unique, value)
        if not unique:
            Logger.error_abort('Error: entities must not exist in multiple folders.')

    @staticmethod
    def __check_whether_files_are_in_different_group_types(key, unique, value):
        # check whether the files are in different folders (=group-types)
        group_type = None
        for file in value:
            gt = file.split(os.sep)[-2]
            if group_type is None:
                group_type = gt
            unique = unique and gt == group_type
            if gt != group_type:
                Logger.log_error_or_warning('Error: {} in {}'.format(key, ', '.join(value)))
        return unique

    def __decorate_relationships(self, schema):
        if isinstance(schema, dict):
            for key, value in schema.items():
                if self.__is_relationship_candidate(key, value):
                    decoration = self.__create_relationship_decoration(value[Constants.PATTERN])
                    if decoration is not None:
                        value[Constants.OSDU_RELATIONSHIP] = decoration
                else:
                    self.__decorate_relationships(value)
        elif isinstance(schema, list):
            for fragment in schema:
                self.__decorate_relationships(fragment)

    @staticmethod
    def __is_relationship_candidate(key, value):
        return (isinstance(value, dict) and key != Constants.SYS_ID) and Constants.PATTERN in value

    @staticmethod
    def __create_relationship_decoration(pattern: str) -> Union[list, None]:
        decoration = None
        groups, entities = Constants.unpack_pattern(pattern)
        if len(groups) > 0 and len(entities) > 0:
            decoration = list()
            for i, entity in enumerate(entities):  # the arrays have the same length
                element = dict()
                group_type = groups[i]
                if group_type != Constants.ANY_GROUP:
                    element[Constants.GROUP_TYPE_LABEL] = group_type
                    if entity != Constants.ANY_OBJECT:
                        element[Constants.ENTITY_TYPE_LABEL] = entity
                if len(element) > 0:
                    decoration.append(copy.deepcopy(element))
        return decoration

    @staticmethod
    def create_relationship_decoration(pattern: str) -> Union[list, None]:
        return OsduSchemaComposer.__create_relationship_decoration(pattern)

    def __create_authoring_manifest_records(self):
        group_type_names = ['master-data', 'reference-data', 'dataset', 'work-product', 'work-product-component']
        for group_type in group_type_names:
            self.raw_schema = dict()
            self.schema = copy.deepcopy(self.resources)
            self.entity_info = self.__get_manifest_entity_info(group_type)
            self.__customize()
            self.__customize_manifest_component_headers()
            self.__add_resources()
            self.__add_common_resources()
            if group_type == 'work-product':
                self.__customize_work_product()
            elif group_type == 'work-product-component':
                self.__customize_work_product_component()
            elif group_type == 'dataset':
                self.__customize_dataset()
            self.__set_alternative_surrogate_key_pattern(self.schema)
            pattern = self.schema[Constants.PROPERTIES][Constants.SYS_ID][Constants.PATTERN]
            pattern = pattern.replace(self.entity_info.entity_type, Constants.ANY_ENTITY_PATTERN)
            self.schema[Constants.PROPERTIES][Constants.SYS_ID][Constants.PATTERN] = pattern
            target = self.__create_authoring_manifest_record_path(self.entity_info)
            os.makedirs(os.path.dirname(target), exist_ok=True)
            Utility.save_json(self.schema, target)

    def __add_common_resources(self):
        target = self.schema.get(Constants.PROPERTIES)
        if target is not None:
            target[Constants.SYS_DATA] = {Constants.ALL_OF: [Constants.COMMON_RESOURCES]}

    def __customize_dataset(self):
        wp_path = copy.deepcopy(Constants.AUTHORING_FOLDER)
        wp_path.append('abstract')
        candidate = Utility.find_file('AbstractDataset.1.0.0.json', directory_parts=wp_path)
        if candidate is not None:
            wp = Utility.load_json(candidate)
            self.__copy_properties_block(wp)

    def __customize_work_product_component(self):
        wp_path = copy.deepcopy(Constants.AUTHORING_FOLDER)
        wp_path.append('abstract')
        candidate = Utility.find_file('AbstractWPCGroupType.1.0.0.json', directory_parts=wp_path)
        if candidate is not None:
            wp = Utility.load_json(candidate)
            self.__copy_properties_block(wp)

    def __customize_work_product(self):
        wp_path = copy.deepcopy(Constants.AUTHORING_FOLDER)
        wp_path.append('work-product')
        candidates = sorted(Utility.find_files(wp_path, Constants.SCHEMA_ROOT), reverse=True)
        if len(candidates) > 0:
            wp = Utility.load_json(candidates[0])
            self.__copy_properties_block(wp)

    @staticmethod
    def __set_alternative_surrogate_key_pattern(schema):
        candidate_keys = ['id', 'Datasets', 'DatasetIDs', 'ResourceID', 'Components']
        if isinstance(schema, dict):
            for k, v in schema.items():
                if k in candidate_keys:
                    OsduSchemaComposer.__enable_surrogate_key_in_pattern(v)
                else:
                    OsduSchemaComposer.__set_alternative_surrogate_key_pattern(v)
        elif isinstance(schema, list):
            for item in schema:
                OsduSchemaComposer.__set_alternative_surrogate_key_pattern(item)

    @staticmethod
    def __enable_surrogate_key_in_pattern(s: dict):
        pattern = None
        target = None
        if Constants.PATTERN in s:
            target = s
            pattern = s.get(Constants.PATTERN)
        elif Constants.ITEMS in s:
            target = s.get(Constants.ITEMS, dict())
            pattern = target.get(Constants.PATTERN)
        if pattern is not None and target is not None:
            pattern = pattern[1:len(pattern) - 1]
            pattern = '^{}{})$'.format(Constants.SURROGATE_KEY, pattern)
            target[Constants.PATTERN] = pattern

    def __copy_properties_block(self, authoring_schema):
        target_data = self.schema.get(Constants.PROPERTIES, dict()).get(Constants.SYS_DATA)
        if isinstance(target_data, dict):
            all_of = target_data.get(Constants.ALL_OF)
            keys = [Constants.TYPE, Constants.TITLE, Constants.DESCRIPTION, Constants.PROPERTIES]
            item = dict()
            for key, value in authoring_schema.items():
                if key in keys:
                    item[key] = value
            all_of.append(item)

    @staticmethod
    def __get_manifest_entity_info(group_type: str) -> EntityInfo:
        ei = EntityInfo()
        ei.entity_type = OsduSchemaComposer.__make_generic_name(group_type)
        ei.group_type = group_type
        ei.group_type_folder = group_type
        ei.major_version = '1'
        ei.minor_version = '0'
        ei.patch_version = '0'
        ei.description = 'An auto-generated placeholder schema representing {} group-type records in ' \
                         'data loading/ingestion/creation manifests. Do not use this kind for actual ' \
                         'records.'.format(ei.group_type)
        return ei

    @staticmethod
    def __make_generic_name(group_type: str) -> str:
        name = ''
        for part in group_type.split('-'):
            name += part.title()
        generic_name = Constants.GENERIC + name
        return generic_name

    @staticmethod
    def __create_authoring_manifest_record_path(entity_info: EntityInfo) -> str:
        f_name = '{}{}'.format(entity_info.entity_version(), Constants.JSON_EXTENSION)
        path = os.path.join(Constants.SCHEMA_ROOT, *Constants.AUTHORING_FOLDER, 'manifest', f_name)
        return path

    def __customize_manifest_component_headers(self):
        self.schema[Constants.D_ID] = Constants.DOLLAR_ID.format(self.entity_info.group_type,
                                                                 self.entity_info.entity_type,
                                                                 self.entity_info.version())
        self.schema[Constants.DESCRIPTION] = self.entity_info.description
        self.schema[Constants.TITLE] = self.entity_info.entity_type
        if self.entity_info.group_type in ['master-data', 'reference-data']:
            self.schema[Constants.REQUIRED].insert(0, 'id')  # add mandatory id for master and reference data


if __name__ == '__main__':
    OsduSchemaComposer()
