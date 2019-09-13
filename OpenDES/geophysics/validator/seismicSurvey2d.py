# coding: utf-8
"""Validate json schema and create example json data for seismic survey 2d"""

import argparse
import python_jsonschema_objects

from wke_base import WkeBase
from wke_constants import Constants


class SeismicSurvey2d(WkeBase):
    """Class representing an seismic survey 2d"""
    WGS = "WGS84"

    def __init__(self):
        super(SeismicSurvey2d, self).__init__()
        self.init_file_paths('geophysics', 'slb_wke_seismicSurvey2d')
        self.merge_json(self.schema_template, self.schema_json)
        self.builder = python_jsonschema_objects.ObjectBuilder(self.schema_json)
        self.classes = self.builder.build_classes(
            strict=False)  # strict=True requires setting mandatory properties in constructor
        self._make_schema_dictionary()
        self.wke = None
        self.__make_empty_entity()

    def __make_empty_entity(self):
        self.wke = self.classes.SeismicSurvey2d()
        self.wke.acl = self.make_dummy_acl()
        self.wke.legal = self.make_legal()
        self.wke.id = self.make_entity_reference()
        self.wke.ancestry = self.make_dummy_ancestry(list())
        self.wke.data = self.classes.SeismicSurvey2dData()
        self.__create_meta()
        self.populate_entity_examples()
        self.populate_data_with_examples()
        wgs = [[[1.42822265625, 66.44639938386396], [1.5147399902343748, 66.4238894129363],
                [1.6204833984374998, 66.46614752423213], [1.671295166015625, 66.53131502527631],
                [1.564178466796875, 66.54717036321048], [1.4694213867187498, 66.49081074019841],
                [1.42822265625, 66.44639938386396]]]
        org = [[[163107.73922475567, 7390326.626817262], [166642.5554462563, 7387367.437127024],
                [171891.0897407767, 7391490.227071961], [174994.32551868883, 7398447.450486506],
                [170471.44240535848, 7400767.180407752], [165530.4453558902, 7395026.027741219],
                [163107.73922475567, 7390326.626817262]]]
        ps = self.classes.Polygon(type='Polygon', coordinates=wgs)
        fe = self.classes.GeoJsonFeature(type='Feature', geometry=ps, properties={"name": "ST2009-2D"})
        fc = self.classes.GeoJsonFeatureCollection(type='FeatureCollection', features=[fe])
        self.wke.data.locationWGS84 = fc
        ps = self.classes.AnyCrsGeoJsonPolygon(type='AnyCrsPolygon', coordinates=org)
        fe = self.classes.AnyCrsGeoJsonFeature(type='AnyCrsFeature', geometry=ps,
                                               properties={"name": "ST2009-2D"})
        fc = self.classes.AnyCrsGeoJsonFeatureCollection(type='AnyCrsFeatureCollection', features=[fe],
                                                         persistableReferenceCrs=Constants.PROJCS_23032)

        self.wke.data.originalGeometry = fc

        rel = self.classes.Relationships()
        rel.parentEntity = self.classes.ToOneRelationship(id=self.make_entity_reference(other_key='parent',
                                                                                        entity='collection'))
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
        m.name = 'm2'
        m.kind = Constants.UNIT_KIND
        m.persistableReference = Constants.MI2
        self.meta_dict['m2'] = m


class CreateSeismicSurvey2d(object):
    def __init__(self, args):
        entity = SeismicSurvey2d()
        if args.s:
            entity.create_schema_doc(entity.schema_md)
        if args.e:
            entity.to_json(entity.schema_example)
        if args.d:
            entity.translate_to_de_schema(entity.schema_search)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Validate seismicSurvey2d json schema")
    parser.add_argument('-s', action='store_true', help='create a schema documentation', default=True)
    parser.add_argument('-e', action='store_true', help='create a seismic survey 2d example', default=True)
    parser.add_argument('-d', action='store_true', help='translate to a DE schema', default=True)
    CreateSeismicSurvey2d(parser.parse_args())
