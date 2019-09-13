# coding: utf-8
"""Validate json schema and create example json data for seismic survey 3d"""

import argparse
import python_jsonschema_objects

from wke_base import WkeBase
from wke_constants import Constants


class SeismicSurvey3d(WkeBase):
    """Class representing an seismic survey 3d"""
    WGS = "WGS84"

    def __init__(self):
        super(SeismicSurvey3d, self).__init__()
        self.init_file_paths('geophysics', 'slb_wke_seismicSurvey3d')
        self.merge_json(self.schema_template, self.schema_json)
        self.builder = python_jsonschema_objects.ObjectBuilder(self.schema_json)
        self.classes = self.builder.build_classes(
            strict=False)  # strict=True requires setting mandatory properties in constructor
        self._make_schema_dictionary()
        self.wke = None
        self.__make_empty_entity()

    def __make_empty_entity(self):
        self.wke = self.classes.SeismicSurvey3d()
        self.wke.acl = self.make_dummy_acl()
        self.wke.legal = self.make_legal()
        self.wke.id = self.make_entity_reference()
        self.wke.ancestry = self.make_dummy_ancestry(list())
        self.wke.data = self.classes.SeismicSurvey3dData()
        self.__create_meta()
        self.populate_entity_examples()
        self.populate_data_with_examples()
        wgs = [[[-93.6038651382314, 29.312752098181], [-93.5882713360104, 29.3062471749063],
               [-93.5923550518139, 29.2987274982437], [-93.6079479522651, 29.3052319347273],
               [-93.6038651382314, 29.312752098181]]]
        org = [[[1276435.30327653, 242030.606060526], [1281357.78308799, 239567.365959832],
               [1280002.52085561, 236859.042489362], [1275080.04104415, 239322.282590056],
               [1276435.30327653, 242030.606060526]]]
        ps = self.classes.Polygon(type='Polygon', coordinates=wgs)
        fe = self.classes.GeoJsonFeature(type='Feature', geometry=ps, properties={"name": "ST2013-L"})
        fc = self.classes.GeoJsonFeatureCollection(type='FeatureCollection', features=[fe])
        self.wke.data.locationWGS84 = fc
        ps = self.classes.AnyCrsGeoJsonPolygon(type='AnyCrsPolygon', coordinates=org)
        fe = self.classes.AnyCrsGeoJsonFeature(type='AnyCrsFeature', geometry=ps,
                                               properties={"name": "ST2013-L"})
        fc = self.classes.AnyCrsGeoJsonFeatureCollection(type='AnyCrsFeatureCollection', features=[fe],
                                                         persistableReferenceCrs=Constants.PROJCS_26782,
                                                         persistableReferenceUnitZ=Constants.FT)
        self.wke.data.originalGeometry = fc

        rel = self.classes.Relationships()
        rel.parentEntity = self.classes.ToOneRelationship(id=self.make_entity_reference(other_key='parent',
                                                                                        entity='collection'))
        rel.binGrid = self.classes.ToOneRelationship(id='slb:wke:binGrid-5067af51fe6542968ce8868c01af6cb7')
        self.wke.data.relationships = rel

        self.populate_meta()
        pass

    def __create_meta(self):
        m = self.make_meta_item()
        m.name = 'WGS 84 [4326]'
        m.kind = Constants.CRS_KIND
        m.persistableReference = Constants.WGS84
        m.uncertainty = 0.000002
        self.meta_dict[self.WGS] = m

        m = self.make_meta_item()
        m.name = 'mi2'
        m.kind = Constants.UNIT_KIND
        m.persistableReference = Constants.MI2
        self.meta_dict['mi2'] = m



class CreateSeismicSurvey3d(object):
    def __init__(self, args):
        entity = SeismicSurvey3d()
        if args.s:
            entity.create_schema_doc(entity.schema_md)
        if args.e:
            entity.to_json(entity.schema_example)
        if args.d:
            entity.translate_to_de_schema(entity.schema_search)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Validate seismicSurvey3d json schema")
    parser.add_argument('-s', action='store_true', help='create a schema documentation', default=True)
    parser.add_argument('-e', action='store_true', help='create a seismic survey 3d example', default=True)
    parser.add_argument('-d', action='store_true', help='translate to a DE schema', default=True)
    CreateSeismicSurvey3d(parser.parse_args())
