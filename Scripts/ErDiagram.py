import os
import re
import pathlib
import subprocess
from typing import Tuple, Union, Callable

from Scripts.Logger import FatalOsduComposerException, Logger
from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.EntityDependencies import EntityDependencies
from Scripts.EntityInfo import EntityInfo


class PumlHelper(object):
    ARROW = ' → '
    __LEGEND = 'Legend'
    __IS_ABSTRACT_REFERENCE_DATA_RELATIONSHIP = None

    @staticmethod
    def set_is_abstract_reference_data_relationship(method: Callable[[str], bool]):
        """Dependency injection: register the callback to figure out whether a
        property is part of an inherited schema fragment."""
        PumlHelper.__IS_ABSTRACT_REFERENCE_DATA_RELATIONSHIP = method

    @staticmethod
    def is_abstract_reference_data_relationship(property_name: str) -> bool:
        """Invoke the injected method to check whether a
        property is part of an inherited schema fragment.
        :return True if it can be omitted from the outgoing relationship E-R diagram"""
        if PumlHelper.__IS_ABSTRACT_REFERENCE_DATA_RELATIONSHIP:
            return PumlHelper.__IS_ABSTRACT_REFERENCE_DATA_RELATIONSHIP(property_name)
        return False

    @staticmethod
    def colors() -> list[str]:
        lines = ['    ArrowColor Black',
                 '    BorderColor Black',
                 '    BackgroundColor<<master-data>> #ffa080',
                 '    BackgroundColor<<work-product-component>> #f9d949',
                 '    BackgroundColor<<abstract>> #97ccf6',
                 '    BackgroundColor<<dataset>> #ddddff',
                 '    BackgroundColor<<reference-data>> #79dfdf',
                 '    BackgroundColor<<any-group-type>> #ddffee',
                 '    BackgroundColor<<Abstraction>> #97ccf6',
                 '    BackgroundColor<<error>> Red']
        for abstraction in Constants.doc_abstractions().values():
            if abstraction == Constants.DATASET_DATA_GROUP_TYPE.title():  # this overrides the dataset colour
                continue
            line = f'    BackgroundColor<<{abstraction}>> #97ccf6'
            if line not in lines:
                lines.append(line)
        lines.extend(['    BackgroundColor<<nested array>> #f1f1f1', '    BackgroundColor<<nested>> #f1f1f1'])
        return lines

    @staticmethod
    def puml_prelude(package: str) -> list:
        lines = ['@startuml',
                 'hide methods', 'skinparam groupInheritance 2',
                 'skinparam class {',
                 *PumlHelper.colors(),
                 '    packageStyle rectangle',
                 ]
        if package != PumlHelper.__LEGEND:
            lines.extend(['}', package, '{'])
        return lines

    @staticmethod
    def post_lude(add_legend=True) -> list:
        legend = ['package "Legend"  <<rectangle>> #ffffff {',
                  '   abstract class "Super Type" <<Abstraction>>',
                  '   class MasterDataEntity <<master-data>>',
                  '   class WorkProductComponent <<work-product-component>>',
                  #                  '   class ReferenceEntity <<reference-data>>',
                  '   abstract class AbstractEntity <<nested>>',
                  '   "Super Type" <|-- MasterDataEntity',
                  '   MasterDataEntity *- "1" AbstractEntity : MasterDataEntity\\nis composed of one\\n'
                  'AbstractEntity or\\n nested object',
                  '   WorkProductComponent *- "*" AbstractEntity : WorkProductComponent\\nis composed of many\\n'
                  'AbstractEntities or\\n nested objects',
                  '   MasterDataEntity "1" <-- WorkProductComponent : Relationship\\nto one',
                  '   class UnspecifiedEntity <<any-group-type>>',
                  '   WorkProductComponent --> "*" UnspecifiedEntity: Named relationship\\nto many',
                  '   class Dataset <<dataset>>',
                  '   WorkProductComponent --> "*" Dataset: Datasets[]\\nArtefacts[]',
                  '   class ReferenceEntity <<reference-data>>',
                  '   WorkProductComponent --> "1" ReferenceEntity: Named relationship\\nto one',
                  '}'] if add_legend else []
        return [
            '}',
            *legend,
            '@enduml'
        ]

    @staticmethod
    def create_legend():
        records = PumlHelper.puml_prelude(PumlHelper.__LEGEND)
        records.extend(PumlHelper.post_lude(True))
        path = PumlHelper.legend_png_path()
        PumlHelper.save_and_generate_png(path, records)

    @staticmethod
    def legend_png_path() -> str:
        return str(os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, Constants.DIAGRAMS_FOLDER, 'Legend.puml'))

    @staticmethod
    def class_definition_from_kind(kind: str, main=False, size=0) -> Tuple[str, str]:
        parts = kind.split(':')
        entity = parts[2].split(Constants.SEPARATOR_UNESCAPED)[-1]
        if entity.startswith(Constants.ABSTRACT.title()):
            stereotype = 'Abstraction' if entity in Constants.doc_abstractions().keys() else 'abstract'
            c_type = Constants.ABSTRACT
        else:
            stereotype = parts[2].split(Constants.SEPARATOR_UNESCAPED)[0]
            c_type = 'class'
            gt = parts[2].split(Constants.SEPARATOR_UNESCAPED)[0]
            if entity == Constants.ANY_OBJECT:
                name = ''.join(part.title() for part in gt.split('-'))
                entity = f'{name}Object' if name.startswith('Any') else f'Any{name}'
        entity = PumlHelper.swap_dots_remove_version_no(entity)
        if main:
            if size < 5:
                ts = '16'
            elif size < 10:
                ts = '24'
            elif size < 15:
                ts = '36'
            else:
                ts = '48'
            text = f'<size:{ts}>{entity}</size>' if main else entity
            return f'{c_type} "{text}" as {entity} <<{stereotype}>>', entity
        return f'{c_type} "{entity}" <<{stereotype}>>', entity

    @staticmethod
    def create_reference_relationship_list(property_to_kind: dict[str, list[str]],
                                           all_reference_data: bool) -> list[str]:
        lines = []
        for name in sorted(property_to_kind.keys()):
            if (all_reference_data or
                    not PumlHelper.is_abstract_reference_data_relationship(name)):
                lines.extend(f'{name}{PumlHelper.ARROW}{kind}' for kind in sorted(property_to_kind[name]))
        result = PumlHelper.prettify_reference_data_list(lines)
        return result

    @staticmethod
    def prettify_reference_data_list(lines: list[str]) -> list[str]:
        lines = sorted(lines)
        previous = ''
        result = []
        for line in lines:
            parts = line.split(PumlHelper.ARROW)
            prp = parts[0]
            et = parts[1].split(':')[2] if ':' in parts[1] else parts[1]  # strip osdu:wks: if kind style et
            et = et.replace(f'{Constants.REFERENCE_DATA_GROUP_TYPE}{Constants.SEPARATOR_UNESCAPED}', '')
            prefix = '.'.join(prp.split('.')[:-1]) if '.' in prp else ''
            if prefix != previous and previous:
                result.append('==')
            previous = prefix
            result.append(f'"{prp}"{PumlHelper.ARROW}{et}')
        return result

    @staticmethod
    def strip_data(prp_name: str) -> str:
        return prp_name[5:] if prp_name.startswith('data.') else prp_name

    @staticmethod
    def swap_dots_remove_version_no(name: str) -> str:
        parts = name.split('.')
        return '·'.join(parts)

    @staticmethod
    def puml_relation(entity, relation, name, cardinality=None, rel_type=None, direction='') -> str:
        arrow = f'*-{direction}-' if (rel_type is not None and
                                      rel_type == EntityDependencies.COMPOSITION) else f'-{direction}->'
        if '.' in relation:
            relation = relation.split('.')[0]
        cardinality = '*' if '[]' in name else cardinality
        crd = f'"{cardinality}"' if cardinality is not None else ''
        entity = PumlHelper.swap_dots_remove_version_no(entity)  # swap . with : to prevent hiccups in puml
        name = PumlHelper.strip_data(name)
        named_rel = name if f' : "{name}"' != ' ' else ''
        return f'"{entity}" {arrow} {crd} "{relation}"{named_rel}'

    @staticmethod
    def abstractions(main_entity: str, target_kind: str, name: str, puml_body: list):
        _, target_name = PumlHelper.class_definition_from_kind(target_kind)
        arrow = '-right-|>'
        entity = PumlHelper.swap_dots_remove_version_no(main_entity)  # swap . with : to prevent hiccups in puml
        relationship = f'"{entity}" {arrow}  "{target_name}"'
        if relationship not in puml_body:
            PumlHelper.__stack_relationships(relationship, puml_body)

    @staticmethod
    def relationships_from_properties(main_entity: str, target_kind: str, properties: list, puml_body: list):
        for property_name_path in properties:
            property_name = PumlHelper.strip_data(property_name_path)
            _, target_name = PumlHelper.class_definition_from_kind(target_kind)
            structures = property_name.split('.')
            from_e = main_entity
            for i in range(len(structures) - 1):
                structure = structures[i]
                crs = '"*"' if structure.endswith('[]') else '"1"'
                stereotype = '<<nested array>>' if '[]' in structure else '<<nested>>'
                struct_def = f'abstract "{structure}" {stereotype}'
                if struct_def not in puml_body:
                    puml_body.append(struct_def)
                relationship = f'"{from_e}" *-- {crs} "{structure}"'
                if relationship not in puml_body:
                    PumlHelper.__stack_relationships(relationship, puml_body)
                from_e = structure
            name = structures[-1]
            entity = from_e
            crd = '*' if name.endswith('[]') else '1'
            crd = f'"{crd}"' if crd != '' else ''
            arrow = '-->'
            entity = PumlHelper.swap_dots_remove_version_no(entity)  # swap . with : to prevent hiccups in puml
            relationship = f'"{entity}" {arrow} {crd} "{target_name}" : "{name}"'
            PumlHelper.__stack_relationships(relationship, puml_body)  # multiple relationships are combined in one

    @staticmethod
    def __stack_relationships(relationship: str, puml_body: list):
        in_rel_def, n_targets = PumlHelper.__rel_splitter(relationship)
        if in_rel_def is not None or n_targets is not None:
            sgl_target = n_targets[0]
            separator = ' : '
            for i, record in enumerate(puml_body):
                rel_def, targets = PumlHelper.__rel_splitter(record)
                if rel_def and targets and rel_def == in_rel_def:
                    if sgl_target in targets:
                        return  # already covered
                    targets.append(sgl_target)
                    trg_list = '\\n'.join(sorted(targets))  # stack line-break separated
                    puml_body[i] = f'{rel_def}{separator}"{trg_list}"'  # update existing relationship
                    return
        if relationship not in puml_body:
            puml_body.append(relationship)

    @staticmethod
    def __rel_splitter(relation_def: str) -> Tuple[Union[str, None], Union[list, None]]:
        separator = ' : '
        if separator not in relation_def:
            return None, None
        in_rels = relation_def.split(separator)
        in_rel_def = in_rels[0]
        trg = in_rels[1][1:-1]  # remove the quotes
        return in_rel_def, trg.split('\\n')

    @staticmethod
    def save_and_generate_png(path: str, records: list):
        do_image = Utility.save_md(records, path)
        if _ := do_image or not os.path.exists(PumlHelper.__puml_to_png_path(path)):
            Logger.stage_info_push(f'Creating image {os.path.basename(path)}')
            PumlHelper.__process_one_puml(path)
            Logger.stage_info_pop()

    @staticmethod
    def __puml_to_png_path(path: str) -> str:
        return f'{path[:-5]}.png'

    @staticmethod
    def __process_one_puml(path: str):
        j_path = os.path.join('_jar', 'plantuml.jar')
        command = f'java -jar "{j_path}" -charset UTF-8 -DPLANTUML_LIMIT_SIZE=8192 "{path}"'
        print(f'Creating image file with command {command}')
        process = subprocess.Popen(command, cwd=Constants.SCHEMA_ROOT, shell=True,
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
        _, errors = process.communicate()
        if process.returncode and errors:  # we can ignore warnings
            path = PumlHelper.__puml_to_png_path(path)
            if os.path.isfile(path):
                os.remove(path)
            raise FatalOsduComposerException(f'E-R image creation failed, image removed.\n{errors}')


class KindClassWithProperties(object):
    def __init__(self, name: str, kind: str):
        self.__name = name
        self.__properties = []
        self.__kind = kind
        self.__group_type = Constants.ABSTRACT if name.startswith(Constants.ABSTRACT.title()) \
            else kind.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[0]

    @property
    def name(self):
        return self.__name

    @property
    def kind(self):
        return self.__kind

    @property
    def group_type(self):
        return self.__group_type

    @property
    def properties(self) -> list:
        return sorted(self.__properties)

    def add_property(self, property_def: str):
        if property_def not in self.__properties:
            self.__properties.append(property_def)


class DiagramConfiguration(object):
    def __init__(self, add_generalisations=False,
                 show_outgoing=False,
                 show_referred_by=False,
                 show_only_reference_data_relations=False):
        self.__add_generalisations = add_generalisations
        self.__show_outgoing = show_outgoing
        self.__show_referred_by = show_referred_by
        self.__show_only_reference_data_relations = show_only_reference_data_relations

    @property
    def add_generalisations(self) -> bool:
        return self.__add_generalisations

    @property
    def show_outgoing(self) -> bool:
        return self.__show_outgoing

    @property
    def show_referred_by(self) -> bool:
        return self.__show_referred_by

    @property
    def show_only_reference_data_relations(self) -> bool:
        return self.__show_only_reference_data_relations


class ErDefinition(object):
    PROPERTY_NAME = 'propertyName'
    __ER_NAME_2_VERSION = None
    __REF_DATA = f':{Constants.REFERENCE_DATA_GROUP_TYPE}{Constants.SEPARATOR_UNESCAPED}'

    def __init__(self, kind: str):
        if not ErDefinition.__ER_NAME_2_VERSION:
            ErDefinition.__ER_NAME_2_VERSION = self.__build_entity_name_to_version()
        self.__kind = kind
        self.__all_entity_dependencies = EntityDependencies().ENTITY_DEPENDENCIES
        self.__name = ''
        self.__main_entity_dep = None
        self.__main_entity_kind = None
        self.__main_entity_type = None
        self.__main_group_type = None
        self.__file_name = None
        self.__prefix = ''
        self.__reference_data_properties = []
        for entity, dep in self.__all_entity_dependencies.items():
            if e_kind := dep.get(Constants.SYS_KIND):
                if self.__does_kind_match(e_kind, kind):
                    ei = EntityInfo.from_kind(kind)
                    self.__main_entity_dep = dep
                    self.__main_entity_kind = kind
                    self.__name = ei.kind_entity_type()
                    self.__main_group_type = self.__main_entity_dep.get(EntityDependencies.ENTITY_GROUP)
                    self.__main_entity_type = self.__name
                    self.__file_name = entity.split(Constants.SEPARATOR_UNESCAPED)[-1]
                    self.__prefix = '' if self.__main_group_type in Constants.NO_SYSTEM_PROPERTIES_GROUP_TYPES \
                        else Constants.SYS_DATA
                    break
        self.__abstractions = {}
        self.__out_going_kinds = {}
        self.__referencing_abstracts = {}
        self.__referencing_kinds = {}

    @staticmethod
    def __does_kind_match(kind_in_er: str, desired_kind: str) -> bool:
        return (kind_in_er == desired_kind or
                (desired_kind == 'osdu:wks:AbstractSystemProperties:1.0.0' and
                 kind_in_er == 'schema-namespace:source-context:entity-type:0.0.0'))

    def is_ok(self) -> bool:
        return self.__main_entity_kind is not None

    @staticmethod
    def reset():
        ErDefinition.__ER_NAME_2_VERSION = None

    @property
    def base_file_name(self) -> Union[str, None]:
        return self.__file_name

    @property
    def name(self) -> Union[str, None]:
        return self.__name.split(Constants.SEPARATOR_UNESCAPED)[-1]

    @property
    def kind(self) -> Union[str, None]:
        return self.__kind

    @property
    def main_entity_kind(self) -> Union[str, None]:
        return self.__main_entity_kind

    @property
    def main_group_type(self) -> Union[str, None]:
        return self.__main_group_type

    def build_abstractions(self):
        if not self.__main_entity_dep:
            return
        for inheritance in self.__main_entity_dep.get('inherited_from', []):
            if kind := inheritance.get(Constants.SYS_KIND):
                self.__abstractions[kind] = inheritance.get(Constants.NAME, kind)
        for dependency in self.__main_entity_dep.get(EntityDependencies.ED_DEPENDENCIES, []):
            et = f'{Constants.ABSTRACT}{Constants.SEPARATOR_UNESCAPED}{dependency}'
            if kind := self.__all_entity_dependencies.get(et, {}).get(Constants.SYS_KIND):
                name = kind.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[-1]
                if abstraction := Constants.doc_abstractions().get(name):
                    self.__abstractions[kind] = abstraction

    def build_outgoing_relationships(self):
        for dep in self.__main_entity_dep.get(EntityDependencies.RELATIONS, []):
            if not dep.get(EntityDependencies.IS_DEPRECATED, False):  # hide deprecated
                self.__chase_related_kinds(dep, self.__prefix)

    def build_referencing_relationships(self):
        abstract_entities = []
        for key, r_def in self.__all_entity_dependencies.items():
            if r_def.get(EntityDependencies.ENTITY_GROUP, '') == Constants.ABSTRACT:
                # first build up the abstract entities cache
                self.__chase_abstract(None, key, r_def, abstract_entities)
        for key, r_def in self.__all_entity_dependencies.items():
            if r_def.get(EntityDependencies.ENTITY_GROUP, '') != Constants.ABSTRACT:
                for rel in r_def.get(EntityDependencies.RELATIONS, []):
                    if rel.get(EntityDependencies.IS_DEPRECATED, False):
                        continue
                    self.__chase_referencing_relationships_in_composition(key, rel, abstract_entities, self.__prefix)

    def set_abstract_reference_value_list(self, reference_data_properties: list[str]):
        self.__reference_data_properties = reference_data_properties

    @property
    def get_abstract_reference_value_list(self) -> list[str]:
        return self.__reference_data_properties

    def __chase_abstract(self, prefix: Union[str, None], key: str, r_def: dict, abstract_entities: list):
        for rel in r_def.get(EntityDependencies.RELATIONS, []):
            if rel.get(EntityDependencies.IS_DEPRECATED, False):
                continue
            name = rel.get(EntityDependencies.NAME)
            c_name = name if prefix in ['allOf', 'anyOf', 'oneOf', None] else f'{prefix}.{name}'
            c_name = self.__remove_all_one_any_of(c_name)
            gt = rel.get(EntityDependencies.TARGET_GROUP, '')
            et = f'{gt}{Constants.SEPARATOR_UNESCAPED}{rel.get(EntityDependencies.TARGET_ENTITY, "")}'
            if rel.get(EntityDependencies.TARGET_GROUP, '') == self.__main_group_type and et == self.__main_entity_type:
                names = self.__referencing_abstracts.get(key, [])
                names.append(c_name)
                self.__referencing_abstracts[key] = names
                if key not in abstract_entities:
                    abstract_entities.append(key)
            elif rel.get(Constants.TYPE, '') == EntityDependencies.COMPOSITION:
                et = f'{rel.get(EntityDependencies.TARGET_GROUP)}' \
                     f'{Constants.SEPARATOR_UNESCAPED}' \
                     f'{rel.get(EntityDependencies.TARGET_ENTITY)}'
                if o_def := self.__all_entity_dependencies.get(et):
                    self.__chase_abstract(c_name, key, o_def, abstract_entities)

    def __chase_referencing_relationships_in_composition(self, referring: str, rel: dict, abstract_entities: list,
                                                         prefix: str):
        f_group = rel.get(EntityDependencies.TARGET_GROUP, '')
        f_entity = rel.get(EntityDependencies.TARGET_ENTITY, '')
        f_entity_t = f'{f_group}{Constants.SEPARATOR_UNESCAPED}{f_entity}'
        cumulative_name = f'{prefix}.{rel.get(EntityDependencies.NAME, "-")}'
        cumulative_name = self.__remove_all_one_any_of(cumulative_name)
        if f_group == self.__main_group_type and f_entity_t == self.__main_entity_type:
            names = self.__referencing_kinds.get(referring, [])
            names.append(cumulative_name)
            self.__referencing_kinds[referring] = names
        elif f_group == Constants.ABSTRACT and f_entity_t in abstract_entities:
            names = self.__referencing_kinds.get(f_entity_t, [])
            for a_entity in self.__referencing_abstracts.get(f_entity_t):
                names.append({referring: f'{cumulative_name}.{a_entity}'})
            self.__referencing_kinds[f_entity_t] = names
        elif rel.get(Constants.TYPE, '') == EntityDependencies.COMPOSITION:
            et = f'{f_group}{Constants.SEPARATOR_UNESCAPED}{f_entity}'
            if o_rel_def := self.__all_entity_dependencies.get(et):
                for o_rel in o_rel_def.get(EntityDependencies.RELATIONS, []):
                    if (rel.get(EntityDependencies.IS_DEPRECATED, False) or
                            o_rel.get(EntityDependencies.IS_DEPRECATED, False)):
                        continue
                    self.__chase_referencing_relationships_in_composition(referring, o_rel, abstract_entities,
                                                                          cumulative_name)

    def get_referring_relationships(self):
        return self.__referencing_kinds

    def get_outgoing_relationships(self) -> dict:
        keys = sorted(self.__out_going_kinds.keys())
        return {key: sorted(self.__out_going_kinds[key]) for key in keys if self.__REF_DATA not in key}

    def get_abstractions(self) -> dict:
        keys = sorted(self.__abstractions.keys())
        return {key: sorted(self.__abstractions[key]) for key in keys}

    def get_outgoing_reference_data_relationships_by_property_path(self) -> dict[str, list[str]]:
        inverted = {}
        for kind, properties in self.__out_going_kinds.items():
            if self.__REF_DATA in kind:
                for property_path in properties:
                    kinds = inverted.get(property_path, [])
                    if kind not in kinds:
                        kinds.append(kind)
                    inverted[property_path] = kinds
        return inverted

    def __chase_related_kinds(self, dependency: dict, prefix: str):
        target = dependency.get(EntityDependencies.TARGET_ENTITY)
        group = dependency.get(EntityDependencies.TARGET_GROUP)
        et = f'{group}{Constants.SEPARATOR_UNESCAPED}{target}'
        target_et = ErDefinition.__ER_NAME_2_VERSION.get(et, target)
        if group not in Constants.NO_SYSTEM_PROPERTIES_GROUP_TYPES:
            if kind := EntityDependencies.ENTITY_DEPENDENCIES.get(target_et, {}).get(Constants.SYS_KIND):
                self.__add_property_name_kinds(kind, dependency, prefix)
                if dependency.get(Constants.TYPE, '') == EntityDependencies.RELATION:
                    return  # we registered an outbound relationship
        if target_dep := EntityDependencies.ENTITY_DEPENDENCIES.get(target_et):
            for dep in target_dep.get(EntityDependencies.RELATIONS, []):
                if dep.get(EntityDependencies.IS_DEPRECATED, False):
                    continue  # don't show deprecated properties
                if dep.get(Constants.TYPE, '') == EntityDependencies.RELATION:
                    if kind := self.__related_kind_from_relationship(dep):
                        pfx = self.__compose_property_name(dependency, prefix)
                        self.__add_property_name_kinds(kind, dep, pfx)
                else:
                    pfx = self.__compose_property_name(dependency, prefix)
                    self.__chase_related_kinds(dep, pfx)
        elif kind := self.__related_kind_from_relationship(dependency):
            pfx = prefix if Constants.ANY_OBJECT in kind else self.__compose_property_name(dependency, prefix)
            self.__add_property_name_kinds(kind, dependency, pfx)

    @staticmethod
    def __related_kind_from_relationship(relationship: dict) -> str:
        target_rel = relationship.get(EntityDependencies.TARGET_ENTITY)
        target_grp = relationship.get(EntityDependencies.TARGET_GROUP)
        if target_rel == Constants.ANY_OBJECT or target_grp == Constants.ANY_GROUP:
            return f'{Constants.DEFAULT_KIND_AUTHORITY}:{Constants.WKS}:' \
                   f'{target_grp}{Constants.SEPARATOR_UNESCAPED}{target_rel}:0.0.0'
        target_rel = f'{target_grp}{Constants.SEPARATOR_UNESCAPED}{target_rel}'  # disambiguate
        target_rel = ErDefinition.__ER_NAME_2_VERSION.get(target_rel, target_rel)
        return EntityDependencies.ENTITY_DEPENDENCIES.get(target_rel, {}).get(Constants.SYS_KIND)

    def number_of_entities(self) -> int:
        names = []
        if self.__referencing_kinds or self.__referencing_abstracts:
            for key in self.__referencing_kinds.keys():
                name = '.'.join(key.split('.')[:-3])
                if name not in names:
                    names.append(name)
        if self.__out_going_kinds:
            for kind in self.__out_going_kinds.keys():
                gt = kind.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[0]
                if gt == Constants.REFERENCE_DATA_GROUP_TYPE and gt not in names:
                    names.append(gt)
                if gt != Constants.REFERENCE_DATA_GROUP_TYPE and kind not in names:
                    names.append(kind)
        return len(names)

    def __add_property_name_kinds(self, kind: str, dependency: dict, prefix: str):
        pfx = self.__compose_property_name(dependency, prefix)
        names = self.__out_going_kinds.get(kind, [])
        names.append(pfx)
        self.__out_going_kinds[kind] = names

    @staticmethod
    def __compose_property_name(rel_def: dict, prefix: str) -> str:
        name = rel_def.get(Constants.NAME, '').split('.all')[0]
        prefixed_name = f'{prefix}.{name}' if prefix else name
        return prefix if name in [Constants.ONE_OF, Constants.ALL_OF, 'anyOf'] else prefixed_name

    @staticmethod
    def __build_entity_name_to_version() -> dict:
        result = {}
        for key, rel_def in EntityDependencies().ENTITY_DEPENDENCIES.items():
            superseded = None if key.split(Constants.SEPARATOR_UNESCAPED)[0] == Constants.ABSTRACT else rel_def.get(
                Constants.SUPERSEDED_BY_LATEST)  # superseded types only for relationships, not composition
            result[key] = superseded if superseded is not None else key
            name = f'{rel_def[EntityDependencies.ENTITY_GROUP]}{Constants.SEPARATOR_UNESCAPED}' \
                   f'{rel_def.get(EntityDependencies.ENTITY_NAME)}'
            result[name] = result[key]
        return result

    @staticmethod
    def entity_name_to_version(name: str) -> str:
        if not ErDefinition.__ER_NAME_2_VERSION:
            ErDefinition.__ER_NAME_2_VERSION = ErDefinition.__build_entity_name_to_version()
        return ErDefinition.__ER_NAME_2_VERSION.get(name, name)

    @staticmethod
    def __remove_all_one_any_of(property_name: str) -> str:
        return re.sub('.allOf|.anyOf|.oneOf', '', property_name)


class SimpleErDiagram(object):
    __DIAGRAMS = {'Outgoing Relationships for {}': '',
                  '{} Referenced by other Entities': '.ref'}

    def __init__(self, data_domain: str, title: str,
                 e_r: ErDefinition, configuration: DiagramConfiguration):
        self.records = []
        self.__ok = e_r.is_ok()
        if not self.__ok:
            self.file_name = ''
            return
        self.__abstraction_names = list(Constants.doc_abstractions().keys())
        self.__all_entity_dependencies = EntityDependencies().ENTITY_DEPENDENCIES
        self.__configuration = configuration
        self.data_domain = data_domain
        self.title = title
        self.file_name = SimpleErDiagram.__puml_file_path(e_r, configuration)
        self.current_class = None
        self.__puml_diagram_prelude()
        self.__puml_body_new(e_r)
        self.records.extend(PumlHelper.post_lude(False))

    @classmethod
    def related_entities(cls, kind: str):
        configuration = DiagramConfiguration(add_generalisations=True, show_outgoing=True, show_referred_by=False)
        e_r = ErDefinition(kind)
        name = ''
        if e_r.is_ok():
            e_r.build_outgoing_relationships()
            name = e_r.name
            if configuration.add_generalisations:
                e_r.build_abstractions()
        return cls('', name, e_r, configuration)

    @classmethod
    def referencing_entities(cls, kind: str):
        configuration = DiagramConfiguration(add_generalisations=True, show_outgoing=False, show_referred_by=True)
        e_r = ErDefinition(kind)
        name = ''
        if e_r.is_ok():
            e_r.build_referencing_relationships()
            name = e_r.name
            if configuration.add_generalisations:
                e_r.build_abstractions()
        return cls('', name, e_r, configuration)

    @classmethod
    def schema_fragments(cls, kind: str, fragment_relations: dict[str, set[str],]):
        configuration = DiagramConfiguration(show_only_reference_data_relations=True)
        e_r = ErDefinition(kind)
        if e_r.is_ok():
            reference_data_properties = []
            for key in sorted(fragment_relations.keys()):
                reference_data = []
                for rel in sorted(fragment_relations[key]):
                    if rel.startswith(Constants.REFERENCE_DATA_GROUP_TYPE):
                        reference_data.append(rel)
                if reference_data:
                    for item in reference_data:
                        reference_data_properties.append(f'{key}{PumlHelper.ARROW}{item}')
            reference_data_properties = PumlHelper.prettify_reference_data_list(reference_data_properties)
            e_r.set_abstract_reference_value_list(reference_data_properties)
        return cls('', kind, e_r, configuration)

    def is_ok(self) -> bool:
        """This SimpleErDiagram is ready for use or not"""
        return self.__ok

    @staticmethod
    def __puml_file_path(e_r, configuration):
        base_file_name = f'{e_r.base_file_name}.ref' if configuration.show_referred_by else \
            f'{e_r.base_file_name}'
        folder = Constants.FRAGMENT_RELATIONS if configuration.show_only_reference_data_relations \
            else e_r.main_group_type
        return os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, Constants.DIAGRAMS_FOLDER,
                            folder, base_file_name)

    @staticmethod
    def get_image_references(title: str, generated_json_path: str, md_path: str) -> list[list[str]]:
        """Given a title string, generated_json_path (schema), and the md_path to create relative posix paths,
        :return a list of sections of markdown expressions to include the pictures"""
        lines = []
        path = Utility.get_target_path(generated_json_path, Constants.ER_FOLDER[0], Constants.DIAGRAMS_FOLDER)
        for title_fmt, ext in SimpleErDiagram.__DIAGRAMS.items():
            png_path = path.replace(Constants.JSON_EXTENSION, f'{ext}.png')
            if os.path.exists(png_path):
                rel_path = pathlib.Path(os.path.relpath(png_path, os.path.dirname(md_path))).as_posix()
                hdr = title_fmt.format(title)
                section = ['', f'## {hdr}', '']
                if not ext:  # reference value table only for outgoing relationships
                    section.extend(SimpleErDiagram.__get_abstract_sections(generated_json_path, md_path))
                section.extend([f'![{title}]({rel_path})', ''])
                lines.append(section)
        if lines:
            png_path = PumlHelper.legend_png_path().replace('.puml', '.png')
            if not os.path.exists(png_path):
                PumlHelper.create_legend()
            if os.path.exists(png_path):
                rel_path = pathlib.Path(os.path.relpath(png_path, os.path.dirname(md_path))).as_posix()
                lines.append(['', '## Legend', '', f'![Legend]({rel_path})', ''])
            lines[0] = ['', f'# E-R Diagrams {title}', '', *lines[0]]
        return lines

    @staticmethod
    def __get_abstract_sections(generated_json_path: str, md_path: str) -> list[str]:
        key = Constants.path_to_entity_dependency_key(generated_json_path)
        lines = []
        dep_info = EntityDependencies.ENTITY_DEPENDENCIES.get(key, {})
        abstractions = dep_info.get(EntityDependencies.ED_DEPENDENCIES, [])
        group_type = dep_info.get(EntityDependencies.ENTITY_GROUP, Constants.ABSTRACT)
        if group_type not in Constants.NO_SYSTEM_PROPERTIES_GROUP_TYPES:
            sp = Constants.kind_to_entity_dependency_key(
                Constants.SYSTEM_PROPERTIES_KIND_SCHEMA).split(Constants.SEPARATOR_UNESCAPED)[-1]
            abstractions = [sp, *abstractions]
            fragment_path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, Constants.DIAGRAMS_FOLDER,
                                             Constants.FRAGMENT_RELATIONS))
            lines.extend(['<details><summary>Expand for Outgoing reference-data Relationships for included Fragments'
                          '</summary>',
                          '',
                          '| Outgoing reference-data Relationships for included Fragments |',
                          '|:----:|'])
            for abstraction in abstractions:
                png_path = str(os.path.join(fragment_path, f'{abstraction}.png'))
                name = Constants.entity_name_from_entity_version(f'{Constants.ABSTRACT}'
                                                                 f'{Constants.SEPARATOR_UNESCAPED}{abstraction}')
                if os.path.isfile(png_path):
                    rel_path = pathlib.Path(os.path.relpath(png_path, os.path.dirname(md_path))).as_posix()
                    lines.append(f'| ![{name}]({rel_path}) |')
            lines.extend(['', '</details>', ''])
        return lines

    def __puml_diagram_prelude(self):
        data_domain = f'Data Domain {self.data_domain} - ' if self.data_domain else ''
        view = ''
        if self.configuration.show_outgoing:
            view = ' Outgoing Relationships View'
        elif self.configuration.show_only_reference_data_relations:
            view = ' Outgoing reference-data Relationships View'
        else:
            view = ' Referenced-by View'
        title = self.title or ''
        package = f'package "{data_domain}{title}{view}" <<rectangle>>'
        package = PumlHelper.swap_dots_remove_version_no(package)
        self.records.extend(PumlHelper.puml_prelude(package))

    def __puml_body_new(self, e_r: ErDefinition):
        n = e_r.number_of_entities()
        class_def, main_name = PumlHelper.class_definition_from_kind(e_r.main_entity_kind, True, n)
        if class_def not in self.records:
            self.records.append(class_def)
        if self.configuration.show_outgoing:
            self.__outgoing_relationships(main_name, e_r)
        if self.configuration.show_referred_by:
            self.records.append('left to right direction')
            self.__referencing_relationships(main_name, e_r)
        if self.configuration.add_generalisations:
            self.__abstractions(main_name, e_r)
        if self.configuration.show_only_reference_data_relations:
            self.__reference_data_relations(e_r)

    def __abstractions(self, main_name: str, e_r: ErDefinition):
        for kind, name in e_r.get_abstractions().items():
            class_def, name = PumlHelper.class_definition_from_kind(kind)
            if class_def not in self.records:
                self.records.append(class_def)
            PumlHelper.abstractions(main_name, kind, name, self.records)

    def __outgoing_relationships(self, main_name: str, e_r: ErDefinition):
        all_reference_data = e_r.main_group_type == Constants.ABSTRACT
        for kind, properties in e_r.get_outgoing_relationships().items():
            class_def, _ = PumlHelper.class_definition_from_kind(kind)
            if class_def not in self.records:
                self.records.append(class_def)
            PumlHelper.relationships_from_properties(main_name, kind, properties, self.records)

        if ref_data := PumlHelper.create_reference_relationship_list(
                e_r.get_outgoing_reference_data_relationships_by_property_path(), all_reference_data):
            self.records.extend(['', 'class "Reference Data Relationships" <<reference-data>> {'])
            self.records.extend(ref_data)
            et = e_r.name
            et = PumlHelper.swap_dots_remove_version_no(et)
            self.records.extend(['}', f'"{et}" .up.> "Reference Data Relationships"'])

    def __reference_data_relations(self, e_r: ErDefinition):
        self.records.extend(['', 'class "Reference Data Relationships" <<reference-data>> {'])
        self.records.extend(e_r.get_abstract_reference_value_list)

    def __referencing_relationships(self, main_name: str, e_r: ErDefinition):
        class_def, _ = PumlHelper.class_definition_from_kind(e_r.kind)
        if class_def not in self.records:
            self.records.append(class_def)
        abstract_refs, kind_refs = self.__consolidate_referencing_relationships(e_r)
        last_group = ''
        packages = []
        for a_ref in [abstract_refs, kind_refs]:
            direction = 'up' if a_ref == abstract_refs else ''
            for kind in sorted(a_ref.keys()):
                kcp = a_ref[kind]
                if last_group != kcp.group_type:
                    if last_group:
                        self.records.append('}')
                    last_group = kcp.group_type
                    package_code = ''.join(part.title() for part in last_group.split('-'))
                    packages.append(package_code)
                    self.records.extend([f'package "{last_group} Entities" as {package_code} <<frame>>', '{'])
                class_def, _ = PumlHelper.class_definition_from_kind(kind)
                self.records.append(class_def + ' {')
                self.__add_property_references(kcp)
                self.records.append('}')
        if packages:
            self.records.append('}')
        for package in packages:
            rel = PumlHelper.puml_relation(package, main_name, ' ', direction=direction)
            self.records.append(rel)

    def __add_property_references(self, kcp: KindClassWithProperties):
        if kcp.group_type == Constants.ABSTRACT and kcp.name in self.__abstraction_names:
            short_list = []
            ncn = f'All Entities including {kcp.name}'
            for prp in kcp.properties:
                cn = prp.split()[0]
                n_prp = prp.replace(cn, ncn)
                if n_prp not in short_list:
                    short_list.append(n_prp)
                else:
                    break
            self.records.extend(short_list)
        else:
            self.records.extend(kcp.properties)

    def __consolidate_referencing_relationships(self, e_r: ErDefinition) -> Tuple[dict, dict]:
        abstract_refs = {}
        kind_refs = {}
        arrow = PumlHelper.ARROW
        for e_v, properties in e_r.get_referring_relationships().items():
            if e_v.startswith(Constants.ABSTRACT):
                last_v = e_v
                refs = abstract_refs
            else:
                last_v = ErDefinition.entity_name_to_version(e_v)
                refs = kind_refs
            if rel_def := self.__all_entity_dependencies.get(last_v):
                kind = rel_def.get(Constants.SYS_KIND)
                kind_wov = ':'.join(kind.split(':')[:-1])
                name = rel_def.get(EntityDependencies.ENTITY_NAME)
                kcp = refs.get(kind_wov, KindClassWithProperties(name, kind))
                for prp in properties:
                    if isinstance(prp, str):
                        kcp.add_property(PumlHelper.strip_data(prp))
                    elif isinstance(prp, dict):
                        for k, v in prp.items():
                            en = ErDefinition.entity_name_to_version(k).split(Constants.SEPARATOR_UNESCAPED)[-1]
                            lv = '.'.join(en.split('.')[:-3])
                            the_def = f'{lv} {arrow} {PumlHelper.strip_data(v)}'
                            kcp.add_property(the_def)
                refs[kind_wov] = kcp
        return abstract_refs, kind_refs

    # @staticmethod
    def puml_path(self) -> str:
        return self.__file_path('puml')

    def png_path(self) -> str:
        return self.__file_path('png')

    def __file_path(self, extension: str) -> str:
        return f'{self.file_name}.{extension}' if self.file_name else ''

    def save_puml(self):
        if path := self.puml_path():
            os.makedirs(os.path.dirname(path), exist_ok=True)
            PumlHelper.save_and_generate_png(path, self.records)

    @property
    def configuration(self) -> DiagramConfiguration:
        return self.__configuration

    @staticmethod
    def set_is_abstract_reference_data_relationship(method: Callable[[str], bool]):
        """Dependency injection: register the callback to figure out whether a
        property is part of an inherited schema fragment"""
        PumlHelper.set_is_abstract_reference_data_relationship(method)
