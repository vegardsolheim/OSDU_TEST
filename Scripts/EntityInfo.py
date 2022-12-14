import os
from Scripts.Constants import Constants
from Scripts.Logger import Logger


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

    @classmethod
    def from_kind(cls, kind: str):
        context = f'kind {kind}'
        ei = cls()
        parts = kind.split(':')
        if len(parts) != 4:
            Logger.error_abort(f'Error: Invalid parts separated by ":" in {context}. Expected 4, found {len(parts)}')
        etp = parts[2].split(Constants.SEPARATOR_UNESCAPED)
        gt = etp[0] if len(etp) > 1 else 'abstract'
        ei.entity_type = etp[-1]
        ei.group_type = gt
        ei.group_type_folder = gt
        ei._set_sem_version(parts[3], context)
        ei.title = ei.entity_type
        ei.description = f'Dummy description for {ei.title}'
        return ei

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

    def entity_version(self) -> str:
        # allow the same entity names in index/content pseudo-group-types by prefixing pseudo-group-type
        et = self.kind_entity_type() if self.group_type in Constants.EXCEPTIONAL_GROUP_TYPES else self.entity_type
        return f'{et}.{self.version()}'

    def kind_entity_type(self) -> str:
        parts = []
        if self.group_type not in Constants.NO_SYSTEM_PROPERTIES_GROUP_TYPES or \
                self.group_type in Constants.EXCEPTIONAL_GROUP_TYPES:
            parts.append(self.group_type)
        parts.append(self.entity_type)
        return Constants.SEPARATOR_UNESCAPED.join(parts)

    def kind(self) -> str:
        return f'{Constants.DEFAULT_KIND_AUTHORITY}:{Constants.WKS}:{self.kind_entity_type()}:{self.version()}'

    def __str__(self) -> str:
        return self.kind()

    def is_ok(self) -> bool:
        return \
                self.group_type is not None and \
                self.group_type_folder is not None and \
                self.entity_type is not None and \
                self.major_version is not None and \
                self.minor_version is not None and \
                self.patch_version is not None and \
                self.description is not None and \
                self.title is not None
