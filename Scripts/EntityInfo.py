import os
import re

from Scripts.Constants import Constants
from Scripts.Logger import Logger
from typing import Tuple


class EntityInfo(object):
    __GENERIC_ENTITIES = Constants.generic_group_type_entity_names()
    __ENTITY_NAME_RE = re.compile(f'^{Constants.ANY_ENTITY_PATTERN}$')

    def __init__(self):
        self.group_type_folder = None
        self.group_type = None
        self.entity_type = None
        self.major_version = None
        self.minor_version = None
        self.patch_version = None
        self.description = None
        self.title = None

    @classmethod
    def from_kind(cls, kind: str):
        context = f'kind {kind}'
        ei = cls()
        parts = kind.split(':')
        if len(parts) != 4:
            Logger.error_abort(f'Error: Invalid parts separated by ":" in {context}. Expected 4, found {len(parts)}')
        etp = parts[2].split(Constants.SEPARATOR_UNESCAPED)
        ei.entity_type = etp[-1]
        gt = EntityInfo.__guess_group_type(etp)
        ei.group_type = gt
        ei.group_type_folder = gt
        ei._set_sem_version(parts[3], context)
        ei.title = ei.entity_type
        ei.description = f'Dummy description for {ei.title}'
        return ei

    @staticmethod
    def __guess_group_type(etp: list[str]) -> str:
        if len(etp) > 1:
            return Constants.MANIFEST if etp[1] in EntityInfo.__GENERIC_ENTITIES else etp[0]
        elif etp[0].startswith(Constants.MANIFEST.title()):
            return Constants.MANIFEST
        elif etp[0].startswith('DataCollection'):
            return Constants.DATA_COLLECTION
        elif etp[0].startswith(Constants.TYPE.title()):
            return Constants.TYPE
        elif etp[0].startswith(Constants.ABSTRACT.title()):
            return Constants.ABSTRACT
        else:
            return 'unknown group-type'

    @classmethod
    def from_path(cls, path: str):
        context = f'path {path}'
        gt = os.path.basename(os.path.dirname(path))
        ev = os.path.basename(os.path.splitext(path)[0])
        sem_ver = '.'.join(ev.split('.')[-3:])
        ei = cls()
        ei.entity_type = '.'.join(ev.split('.')[:-3])
        ei.group_type = gt
        ei.group_type_folder = gt
        ei._set_sem_version(sem_ver, context)
        # title and descriptions must be added by caller if is_ok is to return True
        return ei

    def _set_sem_version(self, sem_ver: str, context: str):
        versions = sem_ver.split('.')
        if len(versions) != 3:
            Logger.error_abort(f'Error: Invalid version format in {context}, should be "1.2.3".')
        try:
            self.major_version = int(versions[-3])
            self.minor_version = int(versions[-2])
            self.patch_version = int(versions[-1])
        except ValueError as err:
            Logger.error_abort(f'Error: Invalid version in {context}. {str(err)}')

    def version(self) -> str:
        return f'{self.major_version}.{self.minor_version}.{self.patch_version}'

    def entity_type_major(self) -> str:
        """return the EntityTypeName.MajorVersion"""
        en = self.entity_type if self.entity_type else ''
        mj = self.major_version if self.major_version else ''
        return f'{en}.{mj}' if en and mj else ''

    def entity_version(self) -> str:
        # allow the same entity names in different group-type folders
        return f'{self.kind_entity_type()}.{self.version()}'

    def kind_entity_type(self) -> str:
        return Constants.SEPARATOR_UNESCAPED.join([self.group_type, self.entity_type])

    def kind(self) -> str:
        strip_gt = self.group_type in Constants.NO_SYSTEM_PROPERTIES_GROUP_TYPES and \
                   self.group_type not in Constants.EXCEPTIONAL_GROUP_TYPES
        et = self.entity_type if strip_gt else self.kind_entity_type()
        return f'{Constants.DEFAULT_KIND_AUTHORITY}:{Constants.WKS}:{et}:{self.version()}'

    def name_with_version(self) -> str:
        return f'{self.entity_type}.{self.version()}'

    def __str__(self) -> str:
        return self.kind()

    def is_ok(self) -> bool:
        valid_entity = self.entity_type is not None and EntityInfo.__ENTITY_NAME_RE.search(self.entity_type)
        return \
                self.group_type is not None and \
                self.group_type_folder is not None and \
                valid_entity and \
                self.major_version is not None and \
                self.minor_version is not None and \
                self.patch_version is not None and \
                self.description is not None and \
                self.title is not None

    @staticmethod
    def complete_entity_type_given_name(entity_name: str) -> str:
        name = entity_name.split('.')[0]
        if name in Constants.generic_group_type_entity_names():
            return f'{Constants.MANIFEST}{Constants.SEPARATOR_UNESCAPED}{entity_name}'
        return entity_name

    def __gt__(self, other):
        if isinstance(other, EntityInfo):
            return (self.major_version > other.major_version) or \
                (self.major_version == other.major_version and self.minor_version > other.minor_version) or \
                (self.major_version == other.major_version and self.minor_version == other.minor_version and
                 self.patch_version > other.patch_version)
        return False
