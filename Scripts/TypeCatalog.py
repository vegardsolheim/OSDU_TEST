import os
import re
from typing import Tuple

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.SemanticVersionComparison import SemanticVersionComparison


class TypeCatalog(object):
    TYPE = 'type'
    FILE_MANIFEST = 'Type.1.0.0.Manifests'
    __MANIFEST_2_KIND = {}
    __SCHEMA_KIND = 'SchemaKind'
    __XLSX_OR_JSON_MAJOR_MATCH = [
        re.compile(r'([\w\-\.]+)(:|\.)(\d+)\.(\d+)\.(\d+)\.json$'),
        re.compile(r'([\w\-\.]+)(:|\.)(\d+)\.json$'),
        re.compile(r'([\w\-\.]+)(:|\.)(\d+)\.(\d+)\.(\d+)\.([\w\-\.]+)\.json$'),
        re.compile(r'([\w\-\.]+)(:|\.)(\d+)\.([\w\-\.]+)\.json$'),
        re.compile(r'([\w\-\.]+)(:|\.)(\d+)\.(\d+)\.(\d+)\.xlsx$'),
        re.compile(r'([\w\-\.]+)(:|\.)(\d+)\.xlsx$'),
        re.compile(r'([\w\-\.]+)(:|\.)(\d+)\.(\d+)\.(\d+)\.([\w\-\.]+)\.xlsx$'),
        re.compile(r'([\w\-\.]+)(:|\.)(\d+)\.([\w\-\.]+)\.xlsx$')
    ]
    __REF_KIND_MATCH = re.compile(Constants.ANY_REFERENCE_DATA_KIND)

    def __init__(self):
        path = os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES, *Constants.MANIFESTS_FOLDER,
                            self.TYPE, self.FILE_MANIFEST + Constants.JSON_EXTENSION)
        types = Utility.load_json(str(path))
        self.__types, TypeCatalog.__MANIFEST_2_KIND = self.__read(types.get(Constants.MANIFEST_REF_DATA, []))

    @staticmethod
    def reset():
        TypeCatalog.__MANIFEST_2_KIND = {}

    @classmethod
    def __check_loaded(cls):
        if not TypeCatalog.__MANIFEST_2_KIND:
            cls()

    @staticmethod
    def __read(types: list) -> Tuple[dict, dict]:
        result = {}
        manifest_2_kind = {}
        for t in types:
            data = t.get(Constants.SYS_DATA)
            if data and data.get('IsReferenceValueType', False) and TypeCatalog.__SCHEMA_KIND in data:
                kind = data[TypeCatalog.__SCHEMA_KIND]
                kind_stripped = ':'.join(kind.split(':')[2:])  # strip osdu:wks
                result[kind_stripped] = {Constants.SYS_KIND: kind_stripped,
                                         'GovernanceModel': data.get('GovernanceModel', 'Missing'),
                                         'EntityDescription': data.get('Description', '')}
                un_versioned_kind = ':'.join(kind_stripped.split(':')[:-1])
                if matches := SemanticVersionComparison.PATTERN_RE.findall(kind_stripped):
                    if len(matches[0]) > 2:
                        manifest_id = f'{matches[0][0]}.{matches[0][2]}'.split(Constants.SEPARATOR_UNESCAPED)[-1]
                        manifest_2_kind[manifest_id] = kind
                result[un_versioned_kind] = result[kind_stripped]
        return result, manifest_2_kind

    @staticmethod
    def extract_name(name_version: str) -> str:
        """Given a file name with version or semantic version, extract the name without version number;
        Note that any group-type-- prefix is preserved."""
        name_version = TypeCatalog.__force_extension(name_version)
        for re_pattern in TypeCatalog.__XLSX_OR_JSON_MAJOR_MATCH:
            if matching := re_pattern.findall(name_version):
                matches = list(matching[0])
                return matches[0]
        return os.path.basename(os.path.splitext(name_version)[0])

    @staticmethod
    def file_to_kind(path: str) -> str:
        """Given a file path, e.g. a manifest or a schema path, return the kind; note that this is the latest semantic
        version of the kind as it would be used by the manifest."""
        TypeCatalog.__check_loaded()
        for re_pattern in TypeCatalog.__XLSX_OR_JSON_MAJOR_MATCH:
            if matching := re_pattern.findall(path):
                if len(matching[0]) > 2:
                    key = f'{matching[0][0]}.{matching[0][2]}'
                    if kind := TypeCatalog.__MANIFEST_2_KIND.get(key):
                        return kind
        return ''

    @property
    def reference_types(self) -> list[str]:
        """return all latest semantic versions for reference values."""
        result = []
        for k in self.__types.keys():
            kind = f'{Constants.OSDU_WKS}{k}'
            if TypeCatalog.__REF_KIND_MATCH.match(kind):
                result.append(kind)
        return result

    @property
    def reference_type_names(self) -> list[str]:
        """return all reference value entity names."""
        result = []
        for k in self.__types.keys():
            name = k.split(':')[0].split(Constants.SEPARATOR_UNESCAPED)[-1]
            if name not in result:
                result.append(name)
        return result

    def governance_model(self, kind: str) -> str:
        """Given a reference-data kind, return the governance model, FIXED, OPEN, LOCAL or Missing (error)."""
        if Constants.OSDU_CRS_CT_CATALOG_XLS.replace('.xlsx', '') in kind:  # workaround for OSDU CRS catalog source
            lut = f'{Constants.REFERENCE_DATA_GROUP_TYPE}{Constants.SEPARATOR_UNESCAPED}CoordinateReferenceSystem'
            t = self.__types.get(lut)
        else:
            t = self.__types.get(kind.replace(Constants.OSDU_WKS, ''))  # strip osdu:wks:
        if t:
            return t.get('GovernanceModel', 'Missing')
        un_versioned_kind = ':'.join(kind.split(':')[:-1])
        t = self.__types.get(un_versioned_kind)
        return 'Missing' if t is None else t.get('GovernanceModel', 'Missing')

    @staticmethod
    def kind_for_manifest(manifest_file: str) -> str:
        """given a manifest file name, return the (latest) kind"""
        TypeCatalog.__check_loaded()
        manifest = manifest_file.replace(Constants.JSON_EXTENSION, '')
        if manifest in TypeCatalog.__MANIFEST_2_KIND:
            return TypeCatalog.__MANIFEST_2_KIND.get(manifest)
        return TypeCatalog.file_to_kind(manifest_file)

    @staticmethod
    def entity_major(manifest_file: str) -> str:
        """Given a manifest file path, return the entity name with major version"""
        mf = TypeCatalog.__force_extension(manifest_file)
        kind = TypeCatalog.file_to_kind(mf)
        if matches := SemanticVersionComparison.PATTERN_RE.findall(kind):
            if len(matches[0]) > 2:
                en = matches[0][0].split(Constants.SEPARATOR_UNESCAPED)[-1]
                return f'{en}.{matches[0][2]}'
        return os.path.basename(manifest_file)

    @staticmethod
    def __force_extension(manifest_file):
        extension = os.path.splitext(manifest_file)[-1]
        if extension not in [Constants.EXCEL_EXTENSION, Constants.JSON_EXTENSION]:
            manifest_file = manifest_file + Constants.JSON_EXTENSION
        return manifest_file

    @staticmethod
    def manifest_key(path: str) -> str:
        """build a manifest key from the path; if not using major or sem-version in the path return the base-name"""
        path = TypeCatalog.__force_extension(path)
        manifest_file = TypeCatalog.__force_extension(path).split(Constants.SEPARATOR_UNESCAPED)[-1]
        for i, re_pattern in enumerate(TypeCatalog.__XLSX_OR_JSON_MAJOR_MATCH):
            if matching := re_pattern.findall(manifest_file):
                if i in [2, 6]:
                    return f'{matching[0][0]}.{matching[0][2]}.{matching[0][5]}'
                elif i in [3, 7]:
                    return f'{matching[0][0]}.{matching[0][2]}.{matching[0][3]}'
                else:
                    return f'{matching[0][0]}.{matching[0][2]}'
        if manifest_file.endswith(Constants.JSON_EXTENSION):  # for merged manifests, strip extension
            manifest_file = manifest_file[:-5]
        return os.path.basename(manifest_file)

    def reference_entity_description(self, kind: str) -> str:
        """Given a kind, return the kind's description (latest version only)"""
        return self.__extract_type_property(kind, 'EntityDescription', '')

    def __extract_type_property(self, kind: str, what: str, missing='Missing') -> str:
        authority = f'{Constants.DEFAULT_KIND_AUTHORITY}:{Constants.WKS}:'
        kind = kind[len(authority):] if kind.startswith(authority) else kind
        if t := self.__types.get(kind):
            return t.get(what, missing)
        un_versioned_kind = ':'.join(kind.split(':')[:-1])
        t = self.__types.get(un_versioned_kind)
        return missing if t is None else t.get(what, missing)

    @staticmethod
    def manifest_major_for_kind(kind: str) -> str:
        if not TypeCatalog.__MANIFEST_2_KIND:
            TypeCatalog()
        osdu, wks, gt_et, major, _, _ = Constants.kind_to_parts(kind)
        m_kind = f'{osdu}:{wks}:{gt_et}:{major}'
        for manifest_key, r_kind in TypeCatalog.__MANIFEST_2_KIND.items():
            if r_kind.startswith(m_kind):
                return manifest_key
        return ''
