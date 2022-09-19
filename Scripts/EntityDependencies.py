import json
import os
import re
from typing import Union
from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import FatalOsduComposerException
from Scripts.Logger import Logger


class EntityDependencies(object):
    ENTITY_DEPENDENCIES = None
    ENTITY_DEPENDENCIES_PATH = None
    ENTITY_NAME = 'entity_name'
    ENTITY_GROUP = Constants.GROUP

    def __init__(self):
        if EntityDependencies.ENTITY_DEPENDENCIES is None:
            path = os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, Constants.DEPENDENCIES)
            if not os.path.exists(path):
                raise FatalOsduComposerException(
                    f'Error dependency and relationship resource not found: {path}'
                )

            self.ENTITY_DEPENDENCIES_PATH = path
            raw = Utility.load_json(path)
            EntityDependencies.ENTITY_DEPENDENCIES = dict(sorted(raw.items()))  # order by schema names, alphabetically

    @staticmethod
    def reset():
        EntityDependencies.ENTITY_DEPENDENCIES = None

    @staticmethod
    def group_type_for_entity_name(entity_name: str) -> Union[str, None]:
        if not EntityDependencies.ENTITY_DEPENDENCIES:
            EntityDependencies.ENTITY_DEPENDENCIES = EntityDependencies()
        return next(
            (
                value.get(EntityDependencies.ENTITY_GROUP)
                for value in EntityDependencies.ENTITY_DEPENDENCIES.values()
                if value.get(EntityDependencies.ENTITY_NAME, '') == entity_name
            ),
            None,
        )

    @staticmethod
    def dependency_file():
        return EntityDependencies.ENTITY_DEPENDENCIES_PATH

    @staticmethod
    def __find_orphaned_types() -> dict:
        prefix = f'^{Constants.DEFAULT_KIND_AUTHORITY}:{Constants.WKS}:'
        has_semver = re.compile('^.+\\.\\d+\\.\\d+\\.\\d+$')  # in the schema we use [0-9] but this is same as \d
        wild_card_sem_ver = ':[0-9]+.[0-9]+.[0-9]+$'
        e_dep = EntityDependencies()
        used_by = {}
        for key, value in e_dep.ENTITY_DEPENDENCIES.items():
            if '*' not in key:
                kind = value.get(Constants.SYS_KIND, 'ErrorKind')
                for relation in value.get('relations', []):
                    tg = relation.get('targetGroup')
                    te = relation.get('targetEntity')
                    if tg is not None and te is not None:
                        if has_semver.search(te):
                            te = '.'.join(te.split('.')[:-3])
                        if tg == Constants.ABSTRACT:
                            tk = f'{prefix}{te}{wild_card_sem_ver}'
                        else:
                            tk = f'{prefix}{tg}{Constants.SEPARATOR_UNESCAPED}{te}{wild_card_sem_ver}'
                        used = used_by.get(tk, [])
                        used.append(kind)
                        used_by[tk] = used
        return used_by

    @staticmethod
    def report_orphans():
        to_skip = [
            Constants.DATASET_DATA_GROUP_TYPE + Constants.SEPARATOR_UNESCAPED,
            Constants.MANIFEST_KIND,
            Constants.TYPE + Constants.SEPARATOR_UNESCAPED,
            'OSDUJsonExtensions',
            'LegalStatus',
            'LicenseState',
            f'{Constants.SEPARATOR_UNESCAPED}Generic',
            Constants.DATA_COLLECTION_KIND,
            'AbstractPersistableReference',
            'schema-namespace:source-context:entity-type',
        ]
        EntityDependencies.reset()
        EntityDependencies()
        kinds_not_orphaned = []
        kinds_to_test = []
        for values in EntityDependencies.ENTITY_DEPENDENCIES.values():
            kind = values.get(Constants.SYS_KIND)
            if kind is not None:
                skip = any(try_this in kind for try_this in to_skip)
                if not skip:
                    skip = EntityDependencies.__is_deprecated(values)
                if not skip:
                    kinds_to_test.append(kind)
        used_by = EntityDependencies.__find_orphaned_types()
        to_match = used_by.keys()
        for kind in kinds_to_test:
            for pattern in to_match:
                match = re.compile(pattern)
                if _ := match.search(kind):
                    kinds_not_orphaned.append(kind)
                    break
        hot_candidates = []
        candidates = []

        for kind in kinds_to_test:
            if kind not in kinds_not_orphaned:
                if ':work-product' in kind or ':master-data' in kind:
                    candidates.append(kind)
                else:
                    hot_candidates.append(kind)
        for one in sorted(candidates):
            EntityDependencies.__report(f'Unreferenced type: {one}')
        for one in sorted(hot_candidates):
            EntityDependencies.__report(f'Orphaned type? {one}')
        Logger.report(report_spelling=False)

    @staticmethod
    def __is_deprecated(dependencies: dict) -> bool:
        group = dependencies.get(EntityDependencies.ENTITY_GROUP)
        kind = dependencies.get(Constants.SYS_KIND)
        entity_name = dependencies.get(EntityDependencies.ENTITY_NAME)
        if group and kind and entity_name:
            fn = f'{entity_name}.{kind.split(":")[-1]}{Constants.JSON_EXTENSION}'
            path = os.path.join(Constants.SCHEMA_ROOT, *Constants.GENERATED_FOLDER, group, fn)
            if os.path.exists(path):
                schema = Utility.load_json(path)
                return bool(schema.get(Constants.DESCRIPTION, '').startswith(Constants.DEPRECATED))
        return True

    @staticmethod
    def __report(message: str):
        if Logger.WIDGET is not None:
            Logger.log_error_or_warning(message)
        else:
            print(message)

    @staticmethod
    def report_non_approved_schemas(incrementer=None):
        accepted = 'Accepted'
        EntityDependencies()
        issues = []
        descriptions = []
        for entity, dep in EntityDependencies.ENTITY_DEPENDENCIES.items():
            if '*' not in entity:
                gt = dep.get(EntityDependencies.ENTITY_GROUP, '-')
                path = os.path.join(Constants.SCHEMA_ROOT, *Constants.GENERATED_FOLDER, gt,
                                    entity + Constants.JSON_EXTENSION)
                if os.path.isfile(path):
                    js = Utility.load_json(path)
                    experimental = EntityDependencies.__is_experimental(js)
                    status = js.get(Constants.OSDU_REVIEW_STATUS, accepted)  # json only means accepted
                    if status != accepted and not experimental:
                        issues.append(f'Review status warning: {status} for {gt}/{entity}')
                    msg = EntityDependencies.__check_description(js)
                    if msg is not None:
                        descriptions.append(
                            f'Main description for {gt}/{entity} missing or still containing dummy text ({msg}).'
                        )
                if incrementer is not None:
                    incrementer()
        if descriptions:
            Logger.log_error_or_warning('\nReport of all entities with suspicious description texts:\n')
            Logger.log_error_or_warning('\n'.join(sorted(descriptions)))
        if issues:
            Logger.log_error_or_warning('\nReport of all entities with Review Status issues:\n')
            Logger.log_error_or_warning('\n'.join(sorted(issues)))

    @staticmethod
    def __is_experimental(schema: dict) -> bool:
        if kind := schema.get(Constants.X_SCHEMA_SOURCE):
            major = kind.split(':')[-1].split('.')[0]
            return major == '0'
        return False

    @staticmethod
    def __check_description(js: dict) -> Union[str, None]:
        missing = 'entirely missing'
        dummy = 'a meaningful description for'
        description = js.get(Constants.DESCRIPTION, missing)
        if description == missing or description.strip() == '':
            return missing
        if dummy in description:
            return description
        return None

    @staticmethod
    def multi_target_relationships():
        EntityDependencies()
        report = {}
        for entity, dep in EntityDependencies.ENTITY_DEPENDENCIES.items():
            relations = {}
            kind = dep.get(Constants.SYS_KIND)
            for rel in dep.get('relations', []):
                prp = rel.get('name')
                if rel.get(Constants.TYPE, '') == 'relation':
                    groups = relations.get(prp, [])
                    groups.append(rel.get('targetGroup'))
                    relations[prp] = groups
            r_single = []
            r_multi = []
            for rel_name, groups in relations.items():
                if len(groups) > 1:
                    g1 = groups[0]
                    sgl = True
                    for grp in groups[1:]:
                        sgl = sgl and grp == g1
                    if sgl:
                        r_single.append(rel_name)
                    else:
                        r_multi.append(rel_name)
            result = {}
            if r_single:
                result['SingleGroup'] = r_single
            if r_multi:
                result['MultiGroup'] = r_multi
            if result:
                report[kind] = result
        print(json.dumps(report, indent=2))

    @staticmethod
    def domain_association():
        EntityDependencies()
        types = ['master-data', 'work-product-component']
        masters = []
        wpc = []
        for entity, dep in EntityDependencies.ENTITY_DEPENDENCIES.items():
            en = dep.get(EntityDependencies.ENTITY_NAME)
            gr = dep.get(EntityDependencies.ENTITY_GROUP)
            if gr in types:
                lst = masters if gr == types[0] else wpc
                if en not in lst:
                    lst.append(en)
        result = {}
        dtd = 'domain to be defined'
        for en in sorted(masters, key=str.casefold):
            key = f'master-data--{en}'
            result[key] = dtd
        for en in sorted(wpc, key=str.casefold):
            key = f'work-product-component--{en}'
            result[key] = dtd
        print(json.dumps(result, indent=2))

    @staticmethod
    def __find_latest_version_for_name(entity_name: str) -> Union[str, None]:
        if not EntityDependencies.ENTITY_DEPENDENCIES:
            EntityDependencies()
        candidates = []
        for name_version in EntityDependencies.ENTITY_DEPENDENCIES.keys():
            if name_version.startswith(entity_name):
                candidates.append(name_version)
        for candidate in candidates:
            if Constants.SUPERSEDED_BY_LATEST in EntityDependencies.ENTITY_DEPENDENCIES[candidate]:
                superseded = EntityDependencies.ENTITY_DEPENDENCIES[candidate][Constants.SUPERSEDED_BY_LATEST]
                return EntityDependencies.ENTITY_DEPENDENCIES[superseded].get(Constants.SYS_KIND)
            else:
                return EntityDependencies.ENTITY_DEPENDENCIES[candidate].get(Constants.SYS_KIND)
        return None

    @staticmethod
    def determine_kind_from_json_record(record: dict) -> Union[str, None]:
        if kind := record.get(Constants.SYS_KIND):
            return kind
        if r_type := record.get(Constants.TYPE):
            if r_type == 'FeatureCollection':
                return EntityDependencies.__find_latest_version_for_name(Constants.GEO_JSON_OSDU_PROPERTIES)
            elif r_type == 'AnyCrsFeatureCollection':
                return EntityDependencies.__find_latest_version_for_name(Constants.ANY_CRS_GEO_JSON_OSDU_PROPERTIES)
        return None


if __name__ == '__main__':
    EntityDependencies.domain_association()
    # test EntityDependencies.multi_target_relationships()
    # test EntityDependencies.report_orphans()
    # test EntityDependencies.report_non_approved_schemas()
