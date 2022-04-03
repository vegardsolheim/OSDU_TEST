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
    def dependency_file():
        return EntityDependencies.ENTITY_DEPENDENCIES_PATH

    @staticmethod
    def __find_orphaned_types() -> dict:
        prefix = f'^{Constants.DEFAULT_KIND_AUTHORITY}:{Constants.WKS}:'
        has_semver = re.compile('^.+\\.[0-9]+\\.[0-9]+\\.[0-9]+$')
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
                matches = match.search(kind)
                if matches:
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
        group = dependencies.get('group')
        kind = dependencies.get(Constants.SYS_KIND)
        entity_name = dependencies.get('entity_name')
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
                gt = dep.get('group', '-')
                path = os.path.join(Constants.SCHEMA_ROOT, *Constants.GENERATED_FOLDER, gt,
                                    entity + Constants.JSON_EXTENSION)
                if os.path.isfile(path):
                    js = Utility.load_json(path)
                    status = js.get(Constants.OSDU_REVIEW_STATUS, accepted)  # json only means accepted
                    if status != accepted:
                        issues.append(f'Review status warning: {status} for {gt}/{entity}')
                    msg = EntityDependencies.__check_description(js, descriptions)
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
    def __check_description(js: dict, descriptions: list) -> Union[str, None]:
        missing = 'entirely missing'
        dummy = 'a meaningful description for'
        description = js.get(Constants.DESCRIPTION, missing)
        if description == missing or description.strip() == '':
            return missing
        if dummy in description:
            return description
        return None


if __name__ == '__main__':
    EntityDependencies.report_orphans()
    EntityDependencies.report_non_approved_schemas()
