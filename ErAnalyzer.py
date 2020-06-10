import os
import pathlib
import argparse
import json
import re
import sys
import subprocess
import html
from OsduSchemaComposer import Constants, Utility


class ErAnalyzer(object):
    def __init__(self):
        parser = argparse.ArgumentParser(
            description="Analyze the entity relationships, create E-R diagrams (PlantUML) and markdown "
                        "documentation for each entity.")
        parser.add_argument('-e', type=str,
                            help='The entity name to analyze (must match a file name with the same name); '
                                 'no argument: create E-R diagrams for all entities in the Generated folder.',
                            default=None)
        parser.add_argument('-d', action='store_true', help='create markdown documentation(s)', default=True)
        parser.add_argument('-g', action='store_true', help='generate png images from PlantUML files', default=False)
        parser.add_argument('-skip', type=str, help='include reference type relationships in E-R diagram',
                            default=None)
        arguments = parser.parse_args()
        self.entity_dependencies = Utility.load_json(self.__dependency_file())
        self.skip_filter = None
        self.main_entity = None
        self.group_type = None
        if arguments.skip:
            match = arguments.skip.replace('*', '.+')
            self.skip_filter = re.compile(match)
        else:
            self.skip_filter = re.compile('.+Type')  # drop all entities with Type in the name
        self.do_all = arguments.e is None
        if self.do_all:
            entities = self.__all_entities()
        else:
            entities = arguments.e.split(',')
        # round 1, make e-r puml
        for entity in entities:
            print('Working on E-R for {}'.format(entity))
            self.__create_single_e_r(entity)

        if arguments.g:
            self.__generate_plant_uml_png()

        if arguments.d:
            for entity in entities:
                print('Working on markdown for {}'.format(entity))
                dependencies = None
                if entity in self.entity_dependencies:
                    dependencies = self.entity_dependencies[entity]
                Report(entity, dependencies)
            Report.create_e_r_readme()

    @staticmethod
    def __generate_plant_uml_png():
        command = 'java -jar plantuml.jar -DPLANTUML_LIMIT_SIZE=8192 "{}/{}/*/*.puml"'.format(Constants.ER_FOLDER[0],
                                                                                              Constants.DIAGRAMS_FOLDER)
        print('Creating image files with command {}'.format(command))
        result = []
        process = subprocess.Popen(command,
                                   shell=True,
                                   stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE)
        errcode = process.returncode
        for line in process.stderr:
            sys.stdout.write(line)
            errcode = 'Something went wrong'
        sys.stdout.flush()
        for line in process.stdout:
            sys.stdout.write(line)
            result.append(line)
        sys.stdout.flush()

        if errcode is not None:
            raise subprocess.CalledProcessError(returncode=-1,
                                                cmd='Command {} failed, see above for details'.format(command))
        print('Creating image files finished')

    def __do_expand(self, entity):
        if self.skip_filter is None:
            return entity not in ['AbstractSpatialLocation']
        else:
            if self.group_type == 'reference-data' and 'Abstract' in entity:
                #  if 'Type' in self.main_entity and 'Abstract' in entity:
                return True
            return (entity.startswith('AbstractWPCGroupType')) or (not self.skip_filter.match(entity))

    @staticmethod
    def __all_entities():
        paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT)  # all .json
        entities = list()
        for path in paths:
            entity = os.path.basename(path).replace(Constants.JSON_EXTENSION, '')
            entities.append(entity)
        return sorted(entities)

    def __create_single_e_r(self, entity):
        if entity not in self.entity_dependencies:
            exit('Entity {} not found in {}'.format(entity, Utility.get_relative_path(self.__dependency_file())))
        self.main_entity = entity
        self.group_type = self.entity_dependencies[entity]['group']
        diagram = self.__puml_prelude(entity, self.entity_dependencies[entity]['entity_name'])

        self.__add_compositions(diagram, entity)
        self.__add_relations(diagram, entity)

        diagram.extend(self.__puml_postlude())

        e_path = Utility.get_authoring_path(entity)
        path = Utility.get_target_path(e_path, Constants.ER_FOLDER[0], Constants.DIAGRAMS_FOLDER)
        path = path.replace(Constants.JSON_EXTENSION, '.puml')
        self.__save_puml(diagram, path)

    def __puml_prelude(self, entity_version, entity_name):
        return ['@startuml',
                'skinparam class {',
                '    BackgroundColor<<master-data>> LightSalmon',
                '    BackgroundColor<<work-product-component>> Gold',
                '    BackgroundColor<<abstract>> LightSteelBlue',
                '    BackgroundColor<<reference-data>> Turquoise',
                '    BackgroundColor<<error>> Red',
                '    packageStyle rectangle',
                '}',
                'package "{} Entity" <<rectangle>>'.format(entity_version),
                '{',
                '   {}'.format(self.__class_definition(entity_name, main_class=True)),
                '   note top of "{}" : Class evaluated\\nin this E-R diagram'.format(entity_name)
                ]

    @staticmethod
    def __puml_postlude():
        return [
            '}',
            'package "Legend"  <<rectangle>> #EEEEEE {',
            '   class MasterDataEntity <<master-data>>',
            '   class WorkProductComponent <<work-product-component>>',
            '   abstract class AbstractEntity <<abstract>>',
            '   MasterDataEntity *- "1" AbstractEntity : MasterDataEntity\\nis composed of one\\nAbstractEntity',
            '   WorkProductComponent *- "*" AbstractEntity : ' +
            'WorkProductComponent\\nis composed of many\\nAbstractEntities',
            '   MasterDataEntity "1" <-- WorkProductComponent : Relationship\\nto one',
            '   class UnspecifiedEntity <<any-group-type>>',
            '   WorkProductComponent --> "*" UnspecifiedEntity: Named relationship\\nto many',
            '   class ReferenceEntity << reference-data >>',
            '   WorkProductComponent --> "1" ReferenceEntity: Named relationship\\nto one',
            '}',
            '@enduml'
        ]

    def __add_compositions(self, diagram, entity):
        for dep in self.entity_dependencies[entity]['dependencies']:
            diagram.append(self.__class_definition(dep))
            self.__add_compositions(diagram, dep)
            if self.__do_expand(dep):
                self.__add_relations(diagram, dep)

    def __add_relations(self, diagram, entity, expand=True):
        if entity == Constants.ANY_OBJECT:
            return  # we cannot chase unspecified object relations
        entity_version, entity_def = self.__try_find_entity_name_in_dependencies(entity)
        entity_name = entity_def['entity_name']

        for relationship in self.entity_dependencies[entity_version]['relations']:
            try:
                target_entity = relationship['targetEntity']
                if target_entity is None:
                    continue  # give up
                if self.skip_filter is not None and not self.__do_expand(target_entity):
                    continue  # give up
                name = relationship['name']
                cardinality = relationship['cardinality']
                rel_type = relationship['type']
                class_def = self.__class_definition(target_entity)
                relation_def = self.__relation(entity_name, target_entity, name, cardinality, rel_type)
                self.__add_to_diagram(class_def, diagram, expand, rel_type, relation_def, target_entity)
            except KeyError as err:
                print('Error for entity {}: {}'.format(entity, str(err)))

    def __add_to_diagram(self, class_def, diagram, expand, rel_type, relation_def, target_entity):
        add = (class_def not in diagram or relation_def not in diagram) and (rel_type == 'composition' or expand)
        if add:
            if class_def not in diagram:
                diagram.append(class_def)
            if relation_def not in diagram:
                diagram.append(relation_def)
            if expand:
                self.__add_relations(diagram, target_entity, self.__do_expand(target_entity))

    def __try_find_entity_name_in_dependencies(self, entity):
        entity_version = entity
        if entity not in self.entity_dependencies:
            entity_def = None
            for key, value in self.entity_dependencies.items():
                if value['entity_name'] == entity:
                    entity_def = value
                    entity_version = key
            if entity_def is None:
                exit('Error: entity {} not found as target definition.'.format(entity))
        else:
            entity_def = self.entity_dependencies[entity]
            entity_version = entity
        return entity_version, entity_def

    @staticmethod
    def __save_puml(lines, path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding='utf-8') as text_file:
            text_file.writelines('\n'.join(lines))

    @staticmethod
    def __relation(entity, relation, name, cardinality=None, rel_type=None):
        arrow = '-->'
        if rel_type is not None and rel_type == 'composition':
            arrow = '*--'
        crd = ''
        if '.' in relation:
            relation = relation.split('.')[0]
        if cardinality is not None:
            crd = '"{}"'.format(cardinality)
        return '   "{}" {} {} "{}" : "{}"'.format(entity, arrow, crd, relation, name)

    @staticmethod
    def __class_definition(name, main_class=False):
        entity = name.split('.')[0]
        prefix = '   '
        if main_class:
            prefix = ''
        if name.startswith('Abstract'):
            prefix += 'abstract '
        group_type = ErAnalyzer.__get_group_type(name)
        stereotype = group_type
        if entity.endswith('Type') and group_type == 'reference-data':
            stereotype = 'reference-value'
        return '{}class "{}" <<{}>>'.format(prefix, entity, stereotype)

    @staticmethod
    def __get_group_type(entity):
        if entity == Constants.ANY_OBJECT:
            return 'any-group-type'
        path = Utility.get_authoring_path(entity, False)
        if path is None:
            return 'error'
        else:
            group_type = os.path.dirname(path)
            group_type = os.path.basename(group_type)
            return group_type

    @staticmethod
    def __dependency_file():
        path = os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, Constants.DEPENDENCIES)
        if not os.path.exists(path):
            exit('Error dependency and relationship resource not found: {}'.format(path))
        return path


class EntityTypeToMarkdown(object):
    def __init__(self):
        self.entity_md = dict()
        for md_file in Utility.find_files(Constants.ER_FOLDER, Constants.SCHEMA_ROOT, '*.md'):
            name = os.path.basename(md_file).split('.')[0]
            entity_version = os.path.basename(os.path.splitext(md_file)[0])
            self.entity_md[entity_version] = md_file
            if self.entity_md.get(name, md_file) >= md_file:
                self.entity_md[name] = md_file

    def find_markdown_for_entity(self, entity):
        return self.entity_md.get(entity, None)


class Report(object):
    ENTITY_TYPE_TO_MD = EntityTypeToMarkdown()
    BASE_TYPES = ['string', 'integer', 'number', 'boolean']
    CUM_NAME = 0
    PARENT_TYPE = 1
    REQUIRED = 3
    TITLE = 4
    PATTERN = 6
    EXAMPLE = 8
    COLUMNS = ['cumulativeName', 'parentType', 'type', 'required', 'title', 'description', 'pattern', 'format',
               'example']
    COLUMN_HS = ['Cumulative Name', 'Parent Type', 'Value Type', 'Required?', 'Title', 'Description',
                 'Pattern',
                 'Format', 'Example']
    RELATIONSHIP = '{} &rarr; [{}]({})'

    def __init__(self, entity, dependencies):
        self.dependencies = dependencies
        self.entity = entity
        self.all_structures = list()
        all_properties = list()
        path = Utility.get_generated_path(entity)
        self.md_path = self.__make_md_path(path)
        if not os.path.isfile(path):
            print('The entity {} does not exist: {}'.format(entity, path))
            return
        schema = Utility.load_json(path)
        cumulative_name = ' '
        self.__process_schema(schema, cumulative_name, all_properties, ' ')
        self.__create_report(entity, schema, all_properties, path)

    def __create_report(self, entity, schema, all_properties, path):
        md_path = Report.__make_md_path(path)
        lines = list()
        parts = entity.split('.')
        version = '.'.join(parts[1:])
        if 'title' in schema:
            title = schema['title']
        else:
            title = entity
        lines.append('# {}'.format(title))
        if 'description' in schema: lines.append(schema['description'])
        self.__links_to_json_schemas(entity, path, md_path, lines)
        self.__back_to_overview(lines)
        lines.append('## Table of {} Properties (Version {})'.format(title, version))
        lines.append(' ')
        lines.append('|'.join(Report.COLUMN_HS))
        sep = ['-----']
        for _ in range(1, len(Report.COLUMN_HS)):
            sep.append(sep[0])
        lines.append('|'.join(sep))
        for item in all_properties:
            parts = list()
            for p in Report.COLUMNS:
                parts.append(item[p])
            lines.append('|'.join(parts))

        png = Report.__get_e_r_png(path, md_path)
        self.__back_to_overview(lines)
        if png:
            lines.append(' ')
            lines.append('# E-R Diagram {}'.format(title))
            lines.append(' ')
            lines.append('![{}]({})'.format(entity, png))
            lines.append(' ')
            self.__back_to_overview(lines)
        Report.__save_md(lines, md_path)

    def __process_schema(self, schema, cumulative_name, all_properties, parent_type, parent_schema=None, required=None):
        if isinstance(schema, dict):
            if 'properties' in schema:
                self.__process_schema_properties(all_properties, cumulative_name, parent_type, schema)
            elif 'type' in schema or 'const' in schema:
                self.__process_schema_type(all_properties, cumulative_name, parent_schema, parent_type, required,
                                           schema)
            elif 'allOf' in schema or 'oneOf' in schema or 'anyOf' in schema:
                self.__process_schema_of(all_properties, cumulative_name, parent_type, required, schema)
            elif '$ref' in schema:
                ref_schema = self.__get_referenced_schema(schema['$ref'])
                if ref_schema is not None:
                    parent_type = self.__get_referenced_entity(schema['$ref'])
                    self.__process_schema(ref_schema, cumulative_name, all_properties, parent_type, required=required)

    def __process_schema_of(self, all_properties, cumulative_name, parent_type, required, schema):
        for what_of in ['allOf', 'anyOf', 'oneOf']:
            if what_of in schema:
                for item in schema[what_of]:
                    self.__process_schema(item, cumulative_name, all_properties, parent_type, required=required)

    def __process_schema_type(self, all_properties, cumulative_name, parent_schema, parent_type, required, schema):
        typ = schema.get('type', None)
        if typ in self.BASE_TYPES or 'const' in schema:
            info = self.__compose_info(cumulative_name, parent_type, schema, parent_schema, required)
            all_properties.append(info)
        elif 'array' == typ:
            items = schema['items']
            self.__process_schema(items, cumulative_name + '[]', all_properties, parent_type, schema, required=required)

    def __process_schema_properties(self, all_properties, cumulative_name, parent_type, schema):
        required = schema.get('required', None)
        for key, value in schema['properties'].items():
            p_name = self.__make_cumulative_name(cumulative_name, key)
            self.__process_schema(value, p_name, all_properties, parent_type, required=required)

    def __compose_info(self, cumulative_name, parent_type, schema, parent_schema, required):
        title = cumulative_name.split('.')[-1].replace('[]', '')
        is_required = self.__is_required(required, title)
        title = Report.__camel_case_split(title)
        info = {Report.COLUMNS[Report.CUM_NAME]: cumulative_name,
                Report.COLUMNS[Report.PARENT_TYPE]: parent_type,
                Report.COLUMNS[Report.TITLE]: title}
        if is_required:
            info[Report.COLUMNS[Report.REQUIRED]] = 'required'
        else:
            info[Report.COLUMNS[Report.REQUIRED]] = 'optional'
        for i in range(2, len(Report.COLUMNS)):
            pp = Report.COLUMNS[i]
            if pp in schema:
                self.__set_info(info, pp, schema)
            elif parent_schema and pp in parent_schema:
                self.__set_info_from_parent(info, parent_schema, pp)
            else:
                if pp == 'type' and 'const' in schema:
                    self.__set_info_const(info, schema)
                elif pp not in info:
                    info[pp] = '(No {})'.format(Report.COLUMN_HS[i].lower())
            self.__post_process_info_column(i, info, pp)
        self.__make_link(info)
        return info

    def __post_process_info_column(self, i, info, pp):
        if info[pp] == '': info[pp] = ' '
        if i == self.PATTERN:
            info[pp] = self.__set_info_pattern_link(info, pp)
        elif i == self.EXAMPLE:
            info[pp] = html.escape(info[pp])
        info[pp] = info[pp].replace('|', '&#124;')

    def __set_info_pattern_link(self, info, pp):
        pattern = info[pp]
        if pattern.startswith('^'):
            entity_type = self.__extract_entity_type_from_pattern(pattern)
            target_file = self.ENTITY_TYPE_TO_MD.find_markdown_for_entity(entity_type)
            if target_file is not None:
                rel_path = pathlib.Path(
                    Utility.get_relative_path(target_file, os.path.dirname(self.md_path))).as_posix()
                pattern = self.RELATIONSHIP.format(html.escape(pattern), entity_type, rel_path)
                cum_name = info[self.COLUMNS[self.CUM_NAME]]
                if cum_name != 'ID' and '&rarr;' not in cum_name:
                    info[self.COLUMNS[self.CUM_NAME]] = self.RELATIONSHIP.format(cum_name, entity_type,
                                                                                 rel_path)
        else:
            return html.escape(pattern)
        return pattern

    @staticmethod
    def __extract_entity_type_from_pattern(pattern):
        entity_type = pattern.split('\\/')[-1]
        entity_type = entity_type.split(':')[0]
        return entity_type

    @staticmethod
    def __set_info_from_parent(info, parent_schema, pp):
        if isinstance(parent_schema[pp], list) and parent_schema['type'] != 'array':
            info[pp] = parent_schema[pp][0]
        elif isinstance(parent_schema[pp], dict):
            info[pp] = json.dumps(parent_schema[pp])
        elif not isinstance(parent_schema[pp], str):
            info[pp] = json.dumps(parent_schema[pp])
        else:
            info[pp] = parent_schema[pp]

    @staticmethod
    def __set_info(info, pp, schema):
        if isinstance(schema[pp], list):
            info[pp] = schema[pp][0]
        elif isinstance(schema[pp], dict):
            info[pp] = json.dumps(schema[pp])
        elif not isinstance(schema[pp], str):
            info[pp] = json.dumps(schema[pp])
        else:
            info[pp] = schema[pp]

    @staticmethod
    def __set_info_const(info, schema):
        const = schema.get('const', None)
        if isinstance(const, str):
            info['type'] = 'const string'
        elif isinstance(const, int):
            info['type'] = 'const integer'
        elif isinstance(const, float):
            info['type'] = 'const number'
        elif isinstance(const, bool):
            info['type'] = 'const boolean'
        info['example'] = str(const)
        info['pattern'] = str(const)

    @staticmethod
    def __is_required(required, title):
        if isinstance(required, list):
            is_required = title in required
        else:
            is_required = False
        return is_required

    def __make_link(self, info):
        dir_path = os.path.dirname(self.md_path)
        other_entity, path = self.__find_relation_by_cumulative(info[self.COLUMNS[self.CUM_NAME]])
        if other_entity and path:
            ref = pathlib.Path(os.path.relpath(path, dir_path)).as_posix()
            info[self.COLUMNS[0]] = self.RELATIONSHIP.format(info[self.COLUMNS[self.CUM_NAME]], other_entity,
                                                             ref)
        other_entity = info[self.COLUMNS[self.PARENT_TYPE]]
        md_file = self.ENTITY_TYPE_TO_MD.find_markdown_for_entity(other_entity)
        if md_file is not None:
            ref = pathlib.Path(os.path.relpath(md_file, dir_path)).as_posix()
            info[self.COLUMNS[1]] = '[{}]({})'.format(other_entity, ref)

    def __back_to_overview(self, lines):
        dir_path = os.path.dirname(self.md_path)
        overview_path = Report.__get_overview_readme_path()
        ref = pathlib.Path(os.path.relpath(overview_path, dir_path)).as_posix()
        lines.append(' ')
        lines.append('[Back to Overview README]({})'.format(ref))
        lines.append(' ')

    @staticmethod
    def __links_to_json_schemas(entity, path, md_path, lines):
        authoring = Report.__get_authoring_schema(path, md_path)
        generated = pathlib.Path(os.path.relpath(path, os.path.dirname(md_path))).as_posix()
        lines.append('* Link to [Authoring Schema {}]({})'.format(entity, authoring))
        lines.append('* Link to [Generated Schema {}]({})'.format(entity, generated))

    def __find_relation_by_cumulative(self, cumulative):
        if self.dependencies and 'relations' in self.dependencies:
            parts = cumulative.split('.')
            prp = parts[-1].replace('[]', '')
            for dep in self.dependencies['relations']:
                if dep['name'] == prp and dep['type'] == 'relation' and dep['targetEntity'] is not None:
                    md_file = self.ENTITY_TYPE_TO_MD.find_markdown_for_entity(dep['targetEntity'])
                    if md_file is not None:
                        return dep['targetEntity'], md_file
        return None, None

    @staticmethod
    def __get_referenced_entity(ref):
        parts = ref.split('/')
        if ref.startswith('#/definitions/'):
            return parts[-1]
        else:
            return parts[-1].replace(Constants.JSON_EXTENSION, '')

    @staticmethod
    def __get_referenced_schema(ref):
        file = ref.split('/')[-1]
        path = Utility.get_generated_path(file)
        if path:
            schema = Utility.load_json(path)
            return schema
        return None

    @staticmethod
    def __make_cumulative_name(prefix, name):
        if prefix == ' ':
            return name
        return '.'.join([prefix, name])

    @staticmethod
    def __camel_case_split(text):
        words = re.sub(r'((?<=[a-z])[A-Z]|(?<!\A)[A-Z](?=[a-z]))', r' \1', text)
        result = words.title()
        return result

    @staticmethod
    def __make_md_path(path):
        path = Utility.get_target_path(path, Constants.ER_FOLDER[0])
        path = path.replace(Constants.JSON_EXTENSION, '.md')
        return path

    @staticmethod
    def __save_md(lines, path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding='utf-8') as text_file:
            text_file.writelines('\n'.join(lines))

    @staticmethod
    def __get_e_r_png(path, md_path):
        path = Utility.get_target_path(path, Constants.ER_FOLDER[0], Constants.DIAGRAMS_FOLDER)
        path = path.replace(Constants.JSON_EXTENSION, '.png')
        if os.path.isfile(path):
            rel_path = pathlib.Path(os.path.relpath(path, os.path.dirname(md_path))).as_posix()
            return rel_path
        return None

    @staticmethod
    def __get_authoring_schema(path, md_path):
        path = Utility.get_target_path(path, Constants.AUTHORING_FOLDER[0])
        if os.path.isfile(path):
            rel_path = pathlib.Path(os.path.relpath(path, os.path.dirname(md_path))).as_posix()
            return rel_path
        else:
            print('Error: no schema at {}.'.format(path))
        return None

    @staticmethod
    def __get_overview_readme_path():
        return os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, 'README.md')

    @staticmethod
    def create_e_r_readme():
        files = Utility.find_files(Constants.ER_FOLDER, Constants.SCHEMA_ROOT, '*.md')
        path = Report.__get_overview_readme_path()
        dir_path = os.path.dirname(path)
        lines = list()
        lines.append('# List of Documented Entities')
        lines.append(' ')
        group = ''
        for file in sorted(files):
            if file != path:  # ignore the README.md
                ref = pathlib.Path(os.path.relpath(file, dir_path)).as_posix()
                entity = os.path.basename(os.path.splitext(file)[0])
                new_group = os.path.basename(os.path.dirname(file))
                if new_group != group:
                    lines.append('* {}'.format(new_group))
                    group = new_group
                lines.append('   * [{}]({})'.format(entity, ref))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding='utf-8') as text_file:
            text_file.writelines('\n'.join(lines))


if __name__ == '__main__':
    ErAnalyzer()
