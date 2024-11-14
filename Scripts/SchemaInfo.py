import copy
import os
from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.ProposalSheet import ProposalSheet


class SchemaInfo(object):
    DEVELOPMENT = 'DEVELOPMENT'
    PUBLISHED = 'PUBLISHED'
    OBSOLETE = 'OBSOLETE'
    __SCHEMA_AUTHORITY = 'osdu'
    __INTERNAL_AUTHORITY = 'osdu'
    __STATUS_DICT = {}
    __REVIEW_LUT = {ProposalSheet.ACCEPTED: PUBLISHED, ProposalSheet.PENDING: DEVELOPMENT}
    __REMOTE_PATH = ''
    __COMMUNITY_SCHEMA_STATUS = {}
    __GENERICS = Constants.generic_group_type_entity_names()

    def __init__(self, kind: str):
        if not SchemaInfo.__STATUS_DICT:
            SchemaInfo.__STATUS_DICT = self.__load_schema_status_settings()
        self.kind = kind
        parts = kind.split(':')
        self.authority = parts[0]
        self.source = parts[1]
        self.entity = parts[2]
        versions = parts[3].split('.')
        self.major = int(versions[0])
        self.minor = int(versions[1])
        self.patch = int(versions[2])

    @staticmethod
    def set_schema_authority(authority: str):
        SchemaInfo.__SCHEMA_AUTHORITY = authority or SchemaInfo.__INTERNAL_AUTHORITY

    @staticmethod
    def reset():
        SchemaInfo.__STATUS_DICT = {}
        SchemaInfo.__load_schema_status_settings()

    @staticmethod
    def set_schema_status(kind: str, review_status: str):
        if kind and review_status:
            major = kind.split(':')[-1].split('.')[0]
            if major == "0":
                status = SchemaInfo.DEVELOPMENT
            else:
                status = SchemaInfo.__REVIEW_LUT.get(review_status, SchemaInfo.DEVELOPMENT)
            SchemaInfo.__STATUS_DICT[kind] = status

    @staticmethod
    def get_schema_status(kind: str) -> str:
        SchemaInfo.load_schema_status_dictionary()
        return SchemaInfo.__STATUS_DICT.get(kind, SchemaInfo.DEVELOPMENT)

    @staticmethod
    def get_remote_schema_status(kind: str) -> str:
        return SchemaInfo.__COMMUNITY_SCHEMA_STATUS.get(kind, '')

    @staticmethod
    def load_schema_status_dictionary():
        if not SchemaInfo.__STATUS_DICT:
            SchemaInfo.__STATUS_DICT = SchemaInfo.__load_schema_status_settings()

    @staticmethod
    def save_schema_status_dictionary():
        settings = os.path.join(Constants.SCHEMA_ROOT, *Constants.GENERATED_FOLDER,
                                Constants.SCHEMA_STATUS_SETTINGS)
        Utility.save_json(SchemaInfo.__STATUS_DICT, settings, sort_keys=True)

    @staticmethod
    def __load_schema_status_settings() -> dict:
        settings = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.GENERATED_FOLDER,
                                    Constants.SCHEMA_STATUS_SETTINGS))
        return Utility.load_json(settings)

    def get_info(self) -> dict:
        key = self.kind.replace(f'{SchemaInfo.__SCHEMA_AUTHORITY}:', f'{SchemaInfo.__INTERNAL_AUTHORITY}:')
        status = SchemaInfo.__STATUS_DICT.get(key, SchemaInfo.DEVELOPMENT)
        return {
            "schemaIdentity": {
                "authority": self.authority,
                "source": self.source,
                "entityType": self.entity,
                "schemaVersionMajor": self.major,
                "schemaVersionMinor": self.minor,
                "schemaVersionPatch": self.patch,
                "id": self.kind
            },
            "createdBy": "OSDU Data Definition Group",
            "scope": "SHARED",
            "status": status
        }

    @staticmethod
    def remove_kinds_without_schema(baseline_schemas: dict):
        orphans = []
        for kind in SchemaInfo.__STATUS_DICT.keys():
            if kind not in baseline_schemas and kind != Constants.SYSTEM_PROPERTIES_KIND_SCHEMA:
                orphans.append(kind)
        if orphans:
            cleaned = copy.deepcopy(SchemaInfo.__STATUS_DICT)
            for orphan in orphans:
                del cleaned[orphan]
            SchemaInfo.__STATUS_DICT = cleaned

    @staticmethod
    def is_in_remote(kind: str) -> bool:
        if not kind:
            return False
        en = kind.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[-1]
        if en in SchemaInfo.__GENERICS:
            return True
        return kind == Constants.SYSTEM_PROPERTIES_KIND_SCHEMA or \
            kind in SchemaInfo.__COMMUNITY_SCHEMA_STATUS or en in SchemaInfo.__GENERICS

    @staticmethod
    def load_remote_schema_status(remote_path: str):
        SchemaInfo.__COMMUNITY_SCHEMA_STATUS = {}
        SchemaInfo.__REMOTE_PATH = remote_path
        if not remote_path:
            return
        path = str(os.path.join(remote_path, *Constants.GENERATED_FOLDER,
                                Constants.SCHEMA_STATUS_SETTINGS))
        if os.path.isfile(path):
            SchemaInfo.__COMMUNITY_SCHEMA_STATUS = Utility.load_json(path)

    @staticmethod
    def get_remote_generated_schema_path(local_path: str) -> str:
        if os.path.isfile(local_path) and SchemaInfo.__REMOTE_PATH:
            fn = os.path.basename(local_path)
            gt = os.path.basename(os.path.dirname(local_path))
            return str(os.path.join(SchemaInfo.__REMOTE_PATH, *Constants.GENERATED_FOLDER, gt, fn))
        return ''
