import os
import argparse
from OsduSchemaComposer import Constants, Utility


class ErAnalyzer(object):
    def __init__(self):
        parser = argparse.ArgumentParser(
            description="Analyze the entity relationships.")
        parser.add_argument('-e', type=str,
                            help='The entity name to analyze (must match a file name with the same name); '
                                 'no argument: create E-R diagrams for all (listed) entities.',
                            default=None)
        arguments = parser.parse_args()
        self.entity_dependencies = Utility.load_json(self.__dependency_file())
        self.do_all = arguments.e is None
        if self.do_all:
            entities = self.__all_entities()
        else:
            entities = [arguments.e]
        for entity in entities:
            print('Working on {}'.format(entity))
            self.__create_single_e_r(entity)

    @staticmethod
    def __all_entities():
        return ['DataCollection',
                'SeismicAcquisitionProject', 'SeismicInterpretationProject', 'SeismicProcessingProject',
                'Well', 'Wellbore',
                'FaultSystem', 'SeismicTraceData', 'VelocityModeling',
                'TubularAssembly', 'TubularComponent',
                'WellboreMarker','WellboreTrajectory', 'WellLog']

    def __create_single_e_r(self, entity):
        if entity not in self.entity_dependencies:
            exit('Entity {} not found in {}'.format(entity, Utility.get_relative_path(self.__dependency_file())))
        diagram = self.__puml_prelude(entity)

        self.__add_compositions(diagram, entity)
        self.__add_relations(diagram, entity)

        diagram.append('@enduml')

        e_path = Utility.get_authoring_path(entity)
        path = Utility.get_target_path(e_path, Constants.ER_FOLDER[0])
        path = path.replace('.json', '.puml')
        self.__save_puml(diagram, path)

    def __puml_prelude(self, entity):
        return ['@startuml',
                'skinparam class {',
                '    BackgroundColor<<master-data>> LightSalmon',
                '    BackgroundColor<<work-product-component>> Gold',
                '    BackgroundColor<<reference-data>> LightSteelBlue',
                '    BackgroundColor<<reference-value>> Turquoise',
                '    BackgroundColor<<error>> Red',
                '}',
                self.__class_definition(entity)
                ]

    def __add_compositions(self, diagram, entity):
        for dep in self.entity_dependencies[entity]['dependencies']:
            diagram.append(self.__class_definition(dep))
            composition = self.__composition(dep, entity)
            if composition not in diagram:
                diagram.append(composition)
            self.__add_compositions(diagram, dep)
            self.__add_relations(diagram, dep)

    def __add_relations(self, diagram, entity):
        if entity not in self.entity_dependencies:
            if entity == Constants.ANY_OBJECT:
                return  # we cannot chase unspecified object relations
            print('Error: entity {} not found as target definition.'.format(entity))
            for key in self.entity_dependencies.keys():
                if key.lower() == entity.lower():
                    entity = key
                    break
        for relationship in self.entity_dependencies[entity]['relations']:
            try:
                target_entity = relationship['targetEntity']
                name = relationship['name']
                class_def = self.__class_definition(target_entity)
                relation_def = self.__relation(entity, target_entity, name)
                if class_def not in diagram or relation_def not in diagram:
                    diagram.append(class_def)
                    diagram.append(relation_def)
                    if relation_def not in diagram:
                        diagram.append(relation_def)
                    self.__add_relations(diagram, target_entity)
            except KeyError as err:
                # exit('Error for entity {}: {}'.format(entity, str(err)))
                pass

    @staticmethod
    def __save_puml(lines, path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as text_file:
            text_file.writelines('\n'.join(lines))

    @staticmethod
    def __composition(dep, entity):
        return '"{}" --* "{}"'.format(dep, entity)

    @staticmethod
    def __relation(entity, relation, name, cardinality=None):
        crd = ''
        if cardinality is not None:
            crd = '"{}"'.format(cardinality)
        return '"{}" --> {} "{}" : "{}"'.format(entity, crd, relation, name)

    @staticmethod
    def __class_definition(name):
        prefix = ''
        if name.startswith('Abstract'):
            prefix = 'abstract '
        group_type = ErAnalyzer.__get_group_type(name)
        stereotype = group_type
        if name.endswith('Type') and group_type == 'reference-data':
            stereotype = 'reference-value'
        return '{}class "{}" <<{}>>'.format(prefix, name, stereotype)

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
        path = os.path.join(Constants.SCHEMA_ROOT, *Constants.GENERATED_FOLDER, Constants.DEPENDENCIES)
        if not os.path.exists(path):
            exit('Error dependency and relationship resource not found: {}'.format(path))
        return path


if __name__ == '__main__':
    ErAnalyzer()