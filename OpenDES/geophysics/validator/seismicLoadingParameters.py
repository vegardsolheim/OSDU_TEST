# coding: utf-8
"""Validate json schema and create example json data for seismic loading parameters"""

import argparse
import datetime
import base64
from random import randint

import python_jsonschema_objects

from wke_base import WkeBase
from wke_constants import Constants


class SeismicLoadingParameters(WkeBase):
    """Class representing an seismic loading parameters"""

    def __init__(self):
        super(SeismicLoadingParameters, self).__init__()
        self.init_file_paths('geophysics', 'slb_wke_seismicLoadingParameters')
        self.merge_json(self.schema_template, self.schema_json)
        self.builder = python_jsonschema_objects.ObjectBuilder(self.schema_json)
        self.classes = self.builder.build_classes(
            strict=False)  # strict=True requires setting mandatory properties in constructor
        self._make_schema_dictionary()
        self.wke = None
        self.__make_empty_entity()

    def __make_empty_entity(self):
        self.wke = self.classes.SeismicLoadingParameters()
        self.wke.acl = self.make_dummy_acl()
        self.wke.legal = self.make_legal()
        self.wke.id = self.make_entity_reference()
        self.wke.ancestry = self.make_dummy_ancestry(list())
        self.wke.data = self.classes.SeismicLoadingParametersData()
        self.__create_meta()
        self.populate_entity_examples()
        self.populate_data_with_examples()
        self.populate_meta()
        pass

    def __create_meta(self):
        # m = self.make_meta_item()
        # m.name = 'Ma'
        # m.kind = Constants.UNIT_KIND
        # m.persistableReference = Constants.MA
        # self.meta_dict['Ma'] = m
        pass


class CreateSeismicLoadingParameters(object):
    def __init__(self, args):
        entity = SeismicLoadingParameters()
        if args.s:
            entity.create_schema_doc(entity.schema_md)
        if args.e:
            entity.to_json(entity.schema_example)
        if args.d:
            entity.translate_to_de_schema(entity.schema_search)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Validate seismicLoadingParameters json schema")
    parser.add_argument('-s', action='store_true', help='create a schema documentation', default=True)
    parser.add_argument('-e', action='store_true', help='create a seismic loading parameters example', default=True)
    parser.add_argument('-d', action='store_true', help='translate to a DE schema', default=True)
    CreateSeismicLoadingParameters(parser.parse_args())
