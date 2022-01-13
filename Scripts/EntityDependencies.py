import os
import re

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import FatalOsduComposerException


class EntityDependencies(object):
    ENTITY_DEPENDENCIES = None
    ENTITY_DEPENDENCIES_PATH = None

    def __init__(self):
        if self.ENTITY_DEPENDENCIES is None:
            path = os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, Constants.DEPENDENCIES)
            if not os.path.exists(path):
                raise FatalOsduComposerException('Error dependency and relationship resource not found: {}'.format(path))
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