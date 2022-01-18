import os
import re

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import FatalOsduComposerException
from Scripts.Logger import Logger


class EntityDependencies(object):
    ENTITY_DEPENDENCIES = None
    ENTITY_DEPENDENCIES_PATH = None

    def __init__(self):
        if self.ENTITY_DEPENDENCIES is None:
            path = os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, Constants.DEPENDENCIES)
            if not os.path.exists(path):
                raise FatalOsduComposerException(
                    'Error dependency and relationship resource not found: {}'.format(path))
            self.ENTITY_DEPENDENCIES_PATH = path
            raw = Utility.load_json(path)
            self.ENTITY_DEPENDENCIES = dict(sorted(raw.items()))  # order by schema names, alphabetically
            EntityDependencies.ENTITY_DEPENDENCIES = self.ENTITY_DEPENDENCIES

    @staticmethod
    def dependency_file():
        return EntityDependencies.ENTITY_DEPENDENCIES_PATH

    @staticmethod
    def find_orphaned_types() -> dict:
        prefix = '^{}:{}:'.format(Constants.DEFAULT_KIND_AUTHORITY, Constants.WKS)
        has_semver = re.compile('^.+\\.[0-9]+\\.[0-9]+\\.[0-9]+$')
        wild_card_sem_ver = ':[0-9]+.[0-9]+.[0-9]+$'
        if EntityDependencies.ENTITY_DEPENDENCIES is None:
            EntityDependencies.ENTITY_DEPENDENCIES = EntityDependencies().ENTITY_DEPENDENCIES
        used_by = {}
        for key, value in EntityDependencies.ENTITY_DEPENDENCIES.items():
            if '*' not in key:
                kind = value.get(Constants.SYS_KIND, 'ErrorKind')
                for relation in value.get('relations', []):
                    tg = relation.get('targetGroup')
                    te = relation.get('targetEntity')
                    if tg is not None and te is not None:
                        if has_semver.search(te):
                            te = '.'.join(te.split('.')[:-3])
                        if tg == Constants.ABSTRACT:
                            tk = '{}{}{}'.format(prefix, te, wild_card_sem_ver)
                        else:
                            tk = '{}{}{}{}{}'.format(prefix, tg, Constants.SEPARATOR_UNESCAPED, te, wild_card_sem_ver)
                        used = used_by.get(tk, [])
                        used.append(kind)
                        used_by[tk] = used
        return used_by

    @staticmethod
    def report_orphans():
        to_skip = [Constants.DATASET_DATA_GROUP_TYPE + Constants.SEPARATOR_UNESCAPED,  # no explicitly usage
                   Constants.MANIFEST_KIND,  # not used by schemas
                   Constants.TYPE + Constants.SEPARATOR_UNESCAPED,  # type--Type
                   'OSDUJsonExtensions',  # declaration of custom OSDU JSON schema tags
                   'LegalStatus', 'LicenseState',  # enumerations hard-coded in Storage
                   Constants.SEPARATOR_UNESCAPED + 'Generic',  # all Generic (not real schemas)
                   Constants.DATA_COLLECTION_KIND,
                   'AbstractPersistableReference',  # this is the schema for the serialized JSON in persistableReference
                   'schema-namespace:source-context:entity-type']
        EntityDependencies.ENTITY_DEPENDENCIES = None
        dependencies = EntityDependencies()
        kinds_not_orphaned = []
        kinds_to_test = []
        for values in dependencies.ENTITY_DEPENDENCIES.values():
            kind = values.get(Constants.SYS_KIND)
            if kind is not None:
                skip = any(try_this in kind for try_this in to_skip)
                if not skip:
                    kinds_to_test.append(kind)
        used_by = dependencies.find_orphaned_types()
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
            EntityDependencies.__report('Unreferenced type: {}'.format(one))
        for one in sorted(hot_candidates):
            EntityDependencies.__report('Orphaned type? {}'.format(one))
        Logger.report(report_spelling=False)

    @staticmethod
    def __report(message: str):
        if Logger.WIDGET is not None:
            Logger.log_error_or_warning(message)
        else:
            print(message)


if __name__ == '__main__':
    EntityDependencies.report_orphans()
