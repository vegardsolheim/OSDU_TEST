import itertools
import json
import os
import pathlib
import re
import copy
from typing import Union, Tuple
from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import FatalOsduComposerException
from Scripts.Logger import Logger
from Scripts.EntityInfo import EntityInfo


class EntityDependencies(object):
    ENTITY_DEPENDENCIES = None
    ENTITY_DEPENDENCIES_PATH = os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, Constants.DEPENDENCIES)
    ED_DEPENDENCIES = 'dependencies'
    RELATIONS = 'relations'
    COMPOSITION = 'composition'
    RELATION = 'relation'
    INHERITED_FROM = 'inherited_from'
    TARGET_GROUP = 'targetGroup'
    TARGET_ENTITY = 'targetEntity'
    NAME = 'name'
    ENTITY_NAME = 'entity_name'
    ENTITY_GROUP = Constants.GROUP
    ASSOCIATE_DOMAIN = 'AssociatedDomains'
    CARDINALITY = 'cardinality'
    IS_DEPRECATED = 'isDeprecated'
    MAIN_DOMAIN = 'MainDomain'
    # PreferredSchemaVersion keys
    MAX_KIND_VER = 'MaximumKindVersion'
    MIN_KIND_VER = 'MinimumKindVersion'
    PRF_KIND_VER = 'PreferredKindVersion'
    PREFERRED_MAJOR = 'IsPreferredMajorVersion'

    def __init__(self):
        if EntityDependencies.ENTITY_DEPENDENCIES is None:
            if not os.path.exists(EntityDependencies.ENTITY_DEPENDENCIES_PATH):
                raise FatalOsduComposerException(
                    f'Error dependency and relationship resource not found: '
                    f'{EntityDependencies.ENTITY_DEPENDENCIES_PATH}'
                )
            raw = Utility.load_json(str(EntityDependencies.ENTITY_DEPENDENCIES_PATH))
            raw = EntityDependencies.__remove_stale_definitions(raw)  # remove any deleted or renamed schemas
            EntityDependencies.ENTITY_DEPENDENCIES = dict(sorted(raw.items()))  # order by schema names, alphabetically

    @staticmethod
    def reset():
        EntityDependencies.ENTITY_DEPENDENCIES = None

    @staticmethod
    def group_type_for_entity_name(entity_name: str) -> list[str]:
        if not EntityDependencies.ENTITY_DEPENDENCIES:
            EntityDependencies()
        result = []
        for value in EntityDependencies.ENTITY_DEPENDENCIES.values():
            gt = value.get(EntityDependencies.ENTITY_GROUP)
            if value.get(EntityDependencies.ENTITY_NAME, '') == entity_name and gt and gt not in result:
                result.append(gt)
        return result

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
                for relation in value.get(EntityDependencies.RELATIONS, []):
                    tg = relation.get(EntityDependencies.TARGET_GROUP)
                    te = relation.get(EntityDependencies.TARGET_ENTITY)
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
        Logger.report(report_spelling=False, what='Orphaned Entities Reporting')

    @staticmethod
    def __is_deprecated(dependencies: dict) -> bool:
        group = dependencies.get(EntityDependencies.ENTITY_GROUP)
        kind = dependencies.get(Constants.SYS_KIND)
        entity_name = dependencies.get(EntityDependencies.ENTITY_NAME)
        if group and kind and entity_name:
            fn = f'{entity_name}.{kind.split(":")[-1]}{Constants.JSON_EXTENSION}'
            path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.GENERATED_FOLDER, group, fn))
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
                path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.GENERATED_FOLDER, gt,
                                        entity + Constants.JSON_EXTENSION))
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
    def __find_latest_version_for_name(entity_name: str) -> Union[str, None]:
        if not EntityDependencies.ENTITY_DEPENDENCIES:
            EntityDependencies()
        candidates = [name_version for name_version in EntityDependencies.ENTITY_DEPENDENCIES.keys()
                      if name_version.startswith(entity_name)]
        for candidate in candidates:
            if Constants.SUPERSEDED_BY_LATEST not in EntityDependencies.ENTITY_DEPENDENCIES[candidate]:
                return EntityDependencies.ENTITY_DEPENDENCIES[candidate].get(Constants.SYS_KIND)
            superseded = EntityDependencies.ENTITY_DEPENDENCIES[candidate][Constants.SUPERSEDED_BY_LATEST]
            return EntityDependencies.ENTITY_DEPENDENCIES[superseded].get(Constants.SYS_KIND)
        return None

    @staticmethod
    def __check_description(js: dict) -> Union[str, None]:
        missing = 'entirely missing'
        description = js.get(Constants.DESCRIPTION, missing)
        if description == missing or description.strip() == '':
            return missing
        dummy = 'a meaningful description for'
        return description if dummy in description else None

    @staticmethod
    def multi_target_relationships():
        EntityDependencies()
        report = {}
        for entity, dep in EntityDependencies.ENTITY_DEPENDENCIES.items():
            relations = {}
            kind = dep.get(Constants.SYS_KIND)
            for rel in dep.get(EntityDependencies.RELATIONS, []):
                prp = rel.get('name')
                if rel.get(Constants.TYPE, '') == EntityDependencies.RELATION:
                    groups = relations.get(prp, [])
                    groups.append(rel.get(EntityDependencies.TARGET_GROUP))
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
    def dependency_by_kind(kind: str) -> Union[dict, None]:
        for item in EntityDependencies.ENTITY_DEPENDENCIES.values():
            item_kind = item.get(Constants.SYS_KIND)
            if item_kind and item_kind == kind:
                return item
        return None

    @staticmethod
    def determine_kind_from_json_record(record: dict) -> Union[str, None]:
        if kind := record.get(Constants.SYS_KIND):
            return kind
        if kind := record.get('SchemaKind'):
            return kind
        if r_type := record.get(Constants.TYPE):
            if r_type == 'FeatureCollection':
                return EntityDependencies.__find_latest_version_for_name(Constants.GEO_JSON_OSDU_PROPERTIES)
            elif r_type == 'AnyCrsFeatureCollection':
                return EntityDependencies.__find_latest_version_for_name(Constants.ANY_CRS_GEO_JSON_OSDU_PROPERTIES)
        return None

    @staticmethod
    def entity_key_by_kind(kind: str) -> Union[str, None]:
        parts = kind.split(':')
        if len(parts) != 4:
            return None
        return f'{parts[2]}.{parts[3]}'

    @staticmethod
    def entity_keys_given_file_name(path: str) -> Union[list[str]]:
        base_name = os.path.splitext(os.path.basename(path))[0]
        if base_name in EntityDependencies.ENTITY_DEPENDENCIES:
            return [base_name]
        if candidates := [key for key in EntityDependencies.ENTITY_DEPENDENCIES.keys() if key.endswith(base_name)]:
            return candidates
        return []

    @staticmethod
    def list_active_entities() -> list[dict[str, str]]:
        if not EntityDependencies.ENTITY_DEPENDENCIES:
            EntityDependencies()
        result = {}
        for key, dep in EntityDependencies.ENTITY_DEPENDENCIES.items():
            if '*' in key or dep.get(EntityDependencies.ENTITY_GROUP, '') in [Constants.ABSTRACT, Constants.MANIFEST,
                                                                              Constants.DATA_COLLECTION]:
                continue
            if dep.get(Constants.DEPRECATED, False):
                continue
            if (Constants.SUPERSEDED_BY_LATEST in dep and dep.get(Constants.SUPERSEDED_BY_LATEST) == key) or \
                    Constants.SUPERSEDED_BY_LATEST not in dep:
                result[key] = {EntityDependencies.ENTITY_NAME: dep.get(EntityDependencies.ENTITY_NAME, ''),
                               EntityDependencies.ENTITY_GROUP: dep.get(EntityDependencies.ENTITY_GROUP, ''),
                               Constants.SYS_KIND: dep.get(Constants.SYS_KIND)}
        return [result[key] for key in sorted(result.keys(), key=str.casefold)]

    @staticmethod
    def preferred_schema_version_defaults(default=None) -> dict[dict]:
        if default is None:
            default = {}
        if not EntityDependencies.ENTITY_DEPENDENCIES:
            EntityDependencies()
        for key, dep in EntityDependencies.ENTITY_DEPENDENCIES.items():
            group_type = dep.get(EntityDependencies.ENTITY_GROUP, '')
            if group_type in Constants.NO_SYSTEM_PROPERTIES_GROUP_TYPES and group_type != Constants.CONTENT:
                continue
            if kind := dep.get(Constants.SYS_KIND):
                latest_version = EntityDependencies.ENTITY_DEPENDENCIES.get(dep.get(Constants.SUPERSEDED_BY_LATEST, ''),
                                                                            {}).get(Constants.SYS_KIND, kind)
                max_kind = ''
                ei = EntityInfo.from_kind(kind)
                major_v = ei.major_version
                name = f'{kind.split(":")[2]} major version {major_v}'
                major = f'{":".join(kind.split(":")[:-1])}:{major_v}'
                preferred_schema_version = default.get(major, {})
                min_kind = preferred_schema_version.get(EntityDependencies.MIN_KIND_VER, '')
                minor_v = ei.minor_version * 100000 + ei.patch_version
                if superseded_kind := EntityDependencies.ENTITY_DEPENDENCIES.get(dep.get(Constants.SUPERSEDED_BY, ''),
                                                                                 {}).get(Constants.SYS_KIND):
                    s_ei = EntityInfo.from_kind(superseded_kind)
                    if s_ei.major_version != major_v:
                        EntityDependencies.__set_default_record(default, latest_version, major, major_v,
                                                                kind, max_kind, min_kind, name)
                        continue  # breaking changes, major version different
                    s_minor_v = int(s_ei.minor_version) * 100000 + int(s_ei.patch_version)
                    if s_minor_v > minor_v:
                        max_kind = superseded_kind
                if min_kind:
                    m_ei = EntityInfo.from_kind(min_kind)
                    if m_ei.major_version != major_v:
                        EntityDependencies.__set_default_record(default, latest_version, major, major_v,
                                                                kind, max_kind, min_kind, name)
                        continue  # breaking changes, major version different
                    m_minor_v = m_ei.minor_version * 100000 + m_ei.patch_version
                    if minor_v < m_minor_v:
                        min_kind = kind
                EntityDependencies.__set_default_record(default, latest_version, major, major_v,
                                                        kind, max_kind, min_kind, name)
        return default

    @staticmethod
    def __set_default_record(default, latest_version, major, major_v, kind, max_kind, min_kind, name):
        if not min_kind:
            min_kind = kind
        if not max_kind:
            max_kind = kind
        preferred_schema_version = {'Code': major, 'Name': name,
                                    'Description': f'Minimum, maximum and preferred schema version '
                                                   f'(also known as kind) for "{major}".',
                                    EntityDependencies.PRF_KIND_VER: max_kind,
                                    EntityDependencies.MAX_KIND_VER: max_kind,
                                    EntityDependencies.MIN_KIND_VER: min_kind,
                                    EntityDependencies.PREFERRED_MAJOR: EntityInfo.from_kind(
                                        latest_version).major_version == major_v}
        default[major] = preferred_schema_version

    @staticmethod
    def update_proposal_commands_for_fragment(fragment_to_update: str,
                                              increment='minor', status='Pending') -> list[str]:
        key = f'{Constants.ABSTRACT}{Constants.SEPARATOR_UNESCAPED}{fragment_to_update}'
        if not EntityDependencies.ENTITY_DEPENDENCIES:
            EntityDependencies()
        if key not in EntityDependencies.ENTITY_DEPENDENCIES:
            return []
        cmd = 'python ProposalGenerator.py -g {} -e {} -v {}'
        if status != 'Pending':
            cmd += f' -status {status}'
        result = []
        for et, dep in EntityDependencies.ENTITY_DEPENDENCIES.items():
            if '*' in et or dep.get(EntityDependencies.ENTITY_GROUP, '') in \
                    [Constants.MANIFEST, Constants.DATA_COLLECTION]:
                continue
            if dependencies := dep.get(EntityDependencies.ED_DEPENDENCIES):
                is_latest_version = \
                    (Constants.SUPERSEDED_BY_LATEST in dep and dep.get(Constants.SUPERSEDED_BY_LATEST) == et) or \
                    Constants.SUPERSEDED_BY_LATEST not in dep
                if fragment_to_update in dependencies and is_latest_version:
                    kind = dep[Constants.SYS_KIND]
                    ev = EntityInfo.from_kind(kind)
                    if increment == 'major':
                        ev.major_version = ev.major_version + 1
                        ev.minor_version = 0
                        ev.patch_version = 0
                    elif increment == 'minor':
                        ev.minor_version = ev.minor_version + 1
                        ev.patch_version = 0
                    else:
                        ev.patch_version = ev.patch_version + 1
                    incremented_sem_version = ev.version()
                    gt = et.split(Constants.SEPARATOR_UNESCAPED)[0]
                    en = et.split(Constants.SEPARATOR_UNESCAPED)[-1]
                    command = cmd.format(gt, en, incremented_sem_version)
                    result.append(command)
        print('\n\n')
        print('\n'.join(result))
        print('\n\n')
        return result

    @staticmethod
    def list_superseded_kinds() -> list[str]:
        if not EntityDependencies.ENTITY_DEPENDENCIES:
            EntityDependencies()
        result = []
        for key, dep in EntityDependencies.ENTITY_DEPENDENCIES.items():
            if '*' in key or dep.get(EntityDependencies.ENTITY_GROUP, '') in [Constants.ABSTRACT, Constants.MANIFEST,
                                                                              Constants.DATA_COLLECTION]:
                continue
            if Constants.SUPERSEDED_BY_LATEST in dep and dep.get(Constants.SUPERSEDED_BY_LATEST) != key:
                result.append(dep.get(Constants.SYS_KIND, ''))
        return result

    @staticmethod
    def latest_superseded_minor_version_kind(kind: str) -> str:
        result = kind
        major = EntityInfo.from_kind(kind).major_version
        if not EntityDependencies.ENTITY_DEPENDENCIES:
            EntityDependencies()
        if dep := EntityDependencies.dependency_by_kind(kind):
            s_key = dep.get(Constants.SUPERSEDED_BY)
            while s_key:
                if n_dep := EntityDependencies.ENTITY_DEPENDENCIES.get(s_key):
                    n_kind = n_dep.get(Constants.SYS_KIND)
                    if n_kind:
                        n_major = EntityInfo.from_kind(n_kind).major_version
                        if n_major != major:
                            return result
                        result = n_kind
                        s_key = n_dep.get(Constants.SUPERSEDED_BY)
                    else:
                        return result
        return result

    @staticmethod
    def get_schema_and_e_r_md_path_for_kind(kind: str) -> Tuple[str, str]:
        ei = EntityInfo.from_kind(kind)
        if ei.is_ok():
            md_fn = f'{ei.name_with_version()}.md'
            js_fn = f'{ei.name_with_version()}{Constants.JSON_EXTENSION}'
            md_path = os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, ei.group_type, md_fn)
            js_path = os.path.join(Constants.SCHEMA_ROOT, *Constants.GENERATED_FOLDER, ei.group_type, js_fn)
            return str(js_path), str(md_path)
        return '', ''

    @staticmethod
    def get_latest_description_and_e_r_md_for_entity_key(group_type__entity_type: str, path: str) \
            -> dict[str, dict[str, str]]:
        result = {}
        if not EntityDependencies.ENTITY_DEPENDENCIES:
            EntityDependencies()
        for key, dep in EntityDependencies.ENTITY_DEPENDENCIES.items():
            key_wo_version = '.'.join(key.split('.')[:-3])
            if key_wo_version == group_type__entity_type:
                if latest_kind := EntityDependencies.latest_superseded_minor_version_kind(
                        dep.get(Constants.SYS_KIND, '')):
                    js_path, md_path = EntityDependencies.get_schema_and_e_r_md_path_for_kind(latest_kind)
                    if schema := Utility.load_json(js_path):
                        if description := schema.get(Constants.DESCRIPTION):
                            if description.startswith(Constants.DEPRECATED):
                                description = f'{Constants.STRIKE}{description}{Constants.STRIKE}'
                            rel_path = pathlib.Path(Utility.get_relative_path(md_path, path)).as_posix()
                            result[latest_kind] = {Constants.DESCRIPTION: description.replace('\n', ''),
                                                   Constants.RELATIVE_PATH: rel_path}
        return result

    @staticmethod
    def __remove_stale_definitions(incoming_ed: dict[str, dict]) -> dict[str, dict]:
        new_ed = {}
        if incoming_ed:
            all_live_entities = []
            for file in Utility.find_files(Constants.AUTHORING_FOLDER, Constants.SCHEMA_ROOT):  # all json
                gt = os.path.basename(os.path.dirname(file))
                ev = os.path.splitext(os.path.basename(file))[0]
                all_live_entities.append(f'{gt}--{ev}')
            for entity, dep in incoming_ed.items():
                if '*' in entity or entity in all_live_entities:
                    new_ed[entity] = dep
                else:
                    print(f'{entity} does not have a json schema')
        return new_ed

    @staticmethod
    def kind_by_entity_key(entity_key: str) -> str:
        return EntityDependencies.ENTITY_DEPENDENCIES.get(entity_key, {}).get(Constants.SYS_KIND, '')

    @staticmethod
    def save_dependencies(dependencies: dict[str, dict]):
        dependencies = EntityDependencies.__remove_stale_definitions(dependencies)
        Utility.save_json(dependencies, EntityDependencies.ENTITY_DEPENDENCIES_PATH, sort_keys=True)  # save
        EntityDependencies.ENTITY_DEPENDENCIES = dependencies  # update with latest


class DomainAssociation(object):
    OTHER_DOMAINS = 'OtherDomains'

    def __init__(self):
        EntityDependencies()
        self.the_stack = []
        self.visited = []
        self.lut = {}
        domains, self.assoc_seed = self.__build_assoc_seed()
        domain_counters = {domain: 0 for domain in domains}
        domain_assoc = {}
        types = ['master-data', 'work-product-component', 'reference-data', 'abstract', 'dataset']
        for entity, dep in EntityDependencies.ENTITY_DEPENDENCIES.items():
            if '*' in entity:
                continue
            en = dep.get(EntityDependencies.ENTITY_NAME)
            gr = dep.get(EntityDependencies.ENTITY_GROUP)
            key = dep.get(Constants.SUPERSEDED_BY_LATEST, entity)
            if gr in types:
                main_domain = 'Dataset' if gr == 'dataset' else self.assoc_seed.get(en)
                domain_assoc[key] = {EntityDependencies.MAIN_DOMAIN: main_domain,
                                     EntityDependencies.ASSOCIATE_DOMAIN: copy.deepcopy(domain_counters)}
                self.lut[en] = key
        self.domain_assoc = domain_assoc
        all_count = len(self.domain_assoc)
        count = 0
        for gt in types:
            for key, associations in self.domain_assoc.items():
                er = EntityDependencies.ENTITY_DEPENDENCIES[key]
                if er[Constants.GROUP] == gt:  # proceed in order
                    self.visited = []
                    count += 1
                    print(f'Working with {key} - {count} of {all_count}')
                    relationships = EntityDependencies.ENTITY_DEPENDENCIES[key].get(EntityDependencies.RELATIONS, [])
                    if gt != Constants.ABSTRACT:
                        self.__update_assoc('AbstractCommonResources.1.0.0',
                                            associations.get(EntityDependencies.MAIN_DOMAIN))
                    for relationship in relationships:
                        target_en = self.__get_name_without_version(relationship.get(EntityDependencies.TARGET_ENTITY))
                        self.__update_assoc(target_en,
                                            associations.get(EntityDependencies.MAIN_DOMAIN))
        self.__post_process()
        path = os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, '_domains', 'DomainAssociationAnalysis.json')
        Utility.save_json(self.domain_assoc, path)
        self.all_items = []
        for key in self.domain_assoc.keys():
            gt = EntityDependencies.ENTITY_DEPENDENCIES[key][Constants.GROUP]
            self.all_items.append(f'{gt},{key}')

    def __post_process(self):
        print('Post-processing')
        for key, assoc in self.domain_assoc.items():
            domain = assoc.get(EntityDependencies.MAIN_DOMAIN)
            domain_counters = assoc.get(EntityDependencies.ASSOCIATE_DOMAIN)
            if other_domains := self.__sort_domains(domain_counters):
                guessed = other_domains[0] if domain_counters[other_domains[0]] else None
                if domain and domain != guessed:
                    print(f'{key}: mismatch {domain}, guessed: {guessed}')
                assoc[EntityDependencies.MAIN_DOMAIN] = domain or guessed
                if len(other_domains) > 1:
                    if assoc[EntityDependencies.MAIN_DOMAIN]:
                        other_domains.remove(assoc[EntityDependencies.MAIN_DOMAIN])
                    if other_domains:
                        assoc[self.OTHER_DOMAINS] = other_domains

    @staticmethod
    def __sort_domains(domain_counters: dict) -> list:
        domains = []
        svs = sorted(list(domain_counters.values()))
        for sv, (k, v) in itertools.product(reversed(svs), domain_counters.items()):
            if v == sv and v > 0 and k not in domains:
                domains.append(k)
        return domains

    @staticmethod
    def __build_assoc_seed() -> Tuple[list, dict]:
        domains = []
        seeds = {}
        assoc_seed = Utility.load_json(str(os.path.join(Constants.SCHEMA_ROOT,
                                                        *Constants.ER_FOLDER, '_domains', 'DomainAssociation.json')))
        for key, item in assoc_seed.items():
            en = key.split(Constants.SEPARATOR_UNESCAPED)[-1]
            seeds[en] = item
            if item not in domains:
                domains.append(item)
        domains.append('Dataset')
        return domains, seeds

    def __update_assoc(self, key: str, domain: Union[str, None]):
        if not key or key in self.the_stack or key in self.visited:
            return
        if associations := self.domain_assoc.get(key):
            self.the_stack.append(key)
            if domain and domain in associations[EntityDependencies.ASSOCIATE_DOMAIN]:
                associations[EntityDependencies.ASSOCIATE_DOMAIN][domain] = \
                    associations[EntityDependencies.ASSOCIATE_DOMAIN][domain] + 1
            for relationship in EntityDependencies.ENTITY_DEPENDENCIES[key].get(EntityDependencies.RELATIONS, []):
                if target := self.__get_name_without_version(relationship.get(EntityDependencies.TARGET_ENTITY)):
                    self.__update_assoc(target, domain)
            self.the_stack.pop()
        self.visited.append(key)  # been here done that.

    def __get_name_without_version(self, name: str) -> str:
        key = '.'.join(name.split('.')[:-3]) if name.count('.') >= 3 else name
        return self.lut.get(key)


if __name__ == '__main__':
    EntityDependencies.update_proposal_commands_for_fragment('AbstractFileSourceInfo.1.0.0', status='Accepted')
