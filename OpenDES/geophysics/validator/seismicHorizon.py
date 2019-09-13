# coding: utf-8
"""Validate json schema and create example json data for seismic horizon"""

import argparse
import datetime
from random import randint

import python_jsonschema_objects

from wke_base import WkeBase
from wke_constants import Constants


class SeismicHorizon(WkeBase):
    """Class representing a seismic horizon"""
    ANN = 'Annotation'
    PRJ = "NativeProjectedCrs"
    GEO = "NativeGeographicCrs"
    WGS = "WGS84"

    def __init__(self):
        super(SeismicHorizon, self).__init__()
        self.seismic_horizon = None
        self.init_file_paths('geophysics', 'slb_wke_seismicHorizon')
        self.merge_json(self.schema_template, self.schema_json)
        self.builder = python_jsonschema_objects.ObjectBuilder(self.schema_json)
        self.classes = self.builder.build_classes(
            strict=False)  # strict=True requires setting mandatory properties in constructor
        self._make_schema_dictionary()
        self.wke = None
        self.__make_seismic_horizon()

    def __make_seismic_horizon(self):
        self.wke = self.classes.SeismicHorizon()
        self.wke.acl = self.make_dummy_acl()
        self.wke.legal = self.make_legal()
        self.wke.id = self.make_entity_reference()
        self.wke.ancestry = self.make_dummy_ancestry([['BP','wg']])
        self.wke.data = self.classes.SeismicHorizonData()
        self.__create_meta()
        self.populate_entity_examples()
        self.populate_data_with_examples()
        relationships = self.classes.Relationships()
        relationships.parentSeismicHorizon = self.classes.ToOneRelationship(id="slb:petrel:horizon_35937763529338",
                                                                            name="Base Cretaceous", confidence=1.0)
        relationships.stratigraphicHorizon = self.classes.ToOneRelationship(name="Base Cretaceous", confidence=0.5)
        self.wke.data.relationships = relationships
        self.__make_perimeter()
        self.populate_meta()
        pass

    def __make_perimeter(self):
        prj = [[1276435.30327653, 242030.606060526], [1281357.78308799, 239567.365959832],
               [1280002.52085561, 236859.042489362], [1275080.04104415, 239322.282590056]]
        geo = [[-93.6037026271828, 29.3125129260562], [-93.5881090225113, 29.3060076035843],
               [-93.5921926370835, 29.2984877614165], [-93.6077853387376, 29.3049925939912]]
        poly = list()
        for pt in geo:
            poly.append({"x": pt[0], "y": pt[1]})
        poly.append(poly[0])
        fc = self.make_feature_collection_polygon(poly, str(self.wke.data.name))
        self.wke.data.locationWGS84 = fc

    def __create_meta(self):
        m = self.make_meta_item()
        m.name = 'WGS 84 [4326]'
        m.kind = Constants.CRS_KIND
        m.persistableReference = Constants.WGS84
        m.uncertainty = 0.000002
        self.meta_dict[self.WGS] = m


class CreateSeismicHorizon(object):
    def __init__(self, args):
        entity = SeismicHorizon()
        if args.e:
            entity.to_json(entity.schema_example)
        if args.s:
            entity.create_schema_doc(entity.schema_md)
        if args.d:
            entity.translate_to_de_schema(entity.schema_search)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Validate seismic horizon json schema")
    parser.add_argument('-s', action='store_true', help='create a schema documentation', default=True)
    parser.add_argument('-e', action='store_true', help='create a bin grid example', default=True)
    parser.add_argument('-d', action='store_true', help='translate to a DE schema', default=True)
    CreateSeismicHorizon(parser.parse_args())
    bg = SeismicHorizon()
