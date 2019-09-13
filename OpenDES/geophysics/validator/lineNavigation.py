# coding: utf-8
"""Validate json schema and create example json data for line navigation"""

import argparse
import datetime
import base64
from random import randint

import python_jsonschema_objects

from wke_base import WkeBase
from wke_constants import Constants


class LineNavigation(WkeBase):
    """Class representing an line navigation"""
    WGS = "WGS84"

    def __init__(self):
        super(LineNavigation, self).__init__()
        self.init_file_paths('geophysics', 'slb_wke_lineNavigation')
        self.merge_json(self.schema_template, self.schema_json)
        self.builder = python_jsonschema_objects.ObjectBuilder(self.schema_json)
        self.classes = self.builder.build_classes(
            strict=False)  # strict=True requires setting mandatory properties in constructor
        self._make_schema_dictionary()
        self.wke = None
        self.__make_empty_entity()

    def __make_empty_entity(self):
        self.wke = self.classes.LineNavigation()
        self.wke.acl = self.make_dummy_acl()
        self.wke.legal = self.make_legal()
        self.wke.id = self.make_entity_reference()
        self.wke.ancestry = self.make_dummy_ancestry(list())
        self.wke.data = self.classes.LineNavigationData()
        self.__create_meta()
        self.populate_entity_examples()
        self.populate_data_with_examples()
        self.__create_original_geometry()
        self.__create_wgs84_geometry()
        rel = self.classes.Relationships()
        rel.parentEntity = self.classes.ToOneRelationship(id=self.make_entity_reference(other_key='ln_parent',
                                                                                        entity='collection'))
        self.wke.data.relationships = rel
        v_d = self.make_value_with_unit(unit_key='m', value=0.0)
        v_v = self.make_value_with_unit(unit_key='m/s', value=4800)
        self.wke.data.elevationReferenceTime = self.classes.TimeElevationReference(elevationFromMsl=v_d, name='SRD',
                                                                                   replacementVelocity=v_v)
        self.wke.data.elevationReferenceDepth = self.classes.SimpleElevationReference(elevationFromMsl=v_d, name='MSL')
        self.populate_meta()
        pass

    def __create_original_geometry(self):
        fes = list()
        coordinates = [[167438.06, 7391101.72, 59], [167425.99, 7391104.87, 59], [167413.91, 7391108.03, 59],
                       [167401.84, 7391111.18, 59], [167389.76, 7391114.33, 59], [167377.69, 7391117.49, 59],
                       [167365.61, 7391120.64, 59], [167353.54, 7391123.79, 59], [167341.46, 7391126.95, 59],
                       [167329.39, 7391130.1, 59], [167317.31, 7391133.25, 59], [167305.24, 7391136.4, 59],
                       [167293.16, 7391139.56, 59], [167281.09, 7391142.71, 59], [167269.02, 7391145.86, 59],
                       [167256.94, 7391149.02, 59], [167244.87, 7391152.17, 59], [167232.79, 7391155.32, 59],
                       [167220.72, 7391158.48, 59], [167208.64, 7391161.63, 59], [167196.57, 7391164.78, 59],
                       [167184.49, 7391167.94, 59], [167172.42, 7391171.09, 59], [167160.34, 7391174.24, 59]]
        ls = self.classes.AnyCrsGeoJsonLineString(type='AnyCrsLineString', coordinates=coordinates)
        fe = self.classes.AnyCrsGeoJsonFeature(type='AnyCrsFeature', geometry=ls)
        fe.properties = {
            "cdpNumbers": [2597, 2598, 2599, 2600, 2601, 2602, 2603, 2604, 2605, 2606, 2607, 2608, 2609, 2610, 2611,
                           2612, 2613, 2614, 2615, 2616, 2617, 2618, 2619, 2620],
            "shotPointNumbers": [635.8, 636.05, 636.3, 636.55, 636.8, 637.05, 637.3, 637.55, 637.8, 638.05, 638.3,
                                 638.55, 638.8, 639.05, 639.3, 639.55, 639.8, 640.05, 640.3, 640.55, 640.8, 641.05,
                                 641.3, 641.55],
            "traceIndexNumbers": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22,
                                  23]}
        fes.append(fe)
        coordinates = [[166991.3, 7391218.39, 59], [166979.22, 7391221.54, 59], [166967.15, 7391224.69, 59],
                       [166955.07, 7391227.85, 59], [166943, 7391231, 59], [166930.97, 7391234.39, 59],
                       [166918.93, 7391237.77, 59], [166906.89, 7391241.16, 59], [166894.86, 7391244.54, 59],
                       [166882.83, 7391247.93, 59], [166870.79, 7391251.31, 59], [166858.76, 7391254.7, 59],
                       [166846.72, 7391258.08, 59], [166834.69, 7391261.47, 59], [166822.65, 7391264.85, 59],
                       [166810.62, 7391268.24, 59], [166798.58, 7391271.62, 59], [166786.55, 7391275.01, 59],
                       [166774.51, 7391278.39, 59], [166762.48, 7391281.78, 59], [166750.44, 7391285.16, 59],
                       [166738.41, 7391288.55, 59], [166726.37, 7391291.93, 59], [166714.34, 7391295.32, 59]]
        ls = self.classes.AnyCrsGeoJsonLineString(type='AnyCrsLineString', coordinates=coordinates)
        fe = self.classes.AnyCrsGeoJsonFeature(type='AnyCrsFeature', geometry=ls)
        fe.properties = {
            "cdpNumbers": [2634, 2635, 2636, 2637, 2638, 2639, 2640, 2641, 2642, 2643, 2644, 2645, 2646, 2647, 2648,
                           2649, 2650, 2651, 2652, 2653, 2654, 2655, 2656, 2657],
            "shotPointNumbers": [645.05, 645.3, 645.55, 645.8, 646.05, 646.3, 646.55, 646.8, 647.05, 647.3, 647.55,
                                 647.8, 648.05, 648.3, 648.55, 648.8, 649.05, 649.3, 649.55, 649.8, 650.05, 650.3,
                                 650.55, 650.8],
            "traceIndexNumbers": [24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44,
                                  45, 46, 47]}
        fes.append(fe)
        fe = self.classes.AnyCrsGeoJsonFeatureCollection(type='AnyCrsFeatureCollection', features=fes,
                                                         persistableReferenceCrs=Constants.PROJCS_23032,
                                                         persistableReferenceUnitZ=Constants.M)
        self.wke.data.originalGeometry = fe

    def __create_wgs84_geometry(self):
        fes = list()
        coordinates = [[1.5224313018091968, 66.45795639282643, 59], [1.516059195220321, 66.45830406883344, 59]]
        ls = self.classes.GeoJsonLineString(type='LineString', coordinates=coordinates)
        fe = self.classes.GeoJsonFeature(type='Feature', geometry=ls)
        fe.properties = {
            "cdpNumbers": [2597, 2620],
            "shotPointNumbers": [635.8, 641.55],
            "traceIndexNumbers": [0, 23]}
        fes.append(fe)
        coordinates = [[1.5121805765965588, 66.45851564258638, 59], [1.5058132826697297, 66.4589029364728, 59]]
        ls = self.classes.GeoJsonLineString(type='LineString', coordinates=coordinates)
        fe = self.classes.GeoJsonFeature(type='Feature', geometry=ls)
        fe.properties = {
            "cdpNumbers": [2634, 2657],
            "shotPointNumbers": [645.05, 650.8],
            "traceIndexNumbers": [24, 47]}
        fes.append(fe)
        fc = self.classes.GeoJsonFeatureCollection(type='FeatureCollection', features=fes)
        self.wke.data.locationWGS84 = fc

    def __create_meta(self):
        m = self.make_meta_item()
        m.name = 'WGS 84 [4326]'
        m.kind = Constants.CRS_KIND
        m.persistableReference = Constants.WGS84
        m.uncertainty = 0.000002
        self.meta_dict[self.WGS] = m

        m = self.make_meta_item()
        m.name = 'm/s'
        m.kind = Constants.UNIT_KIND
        m.persistableReference = Constants.M_P_S
        self.meta_dict[m.name] = m

        m = self.make_meta_item()
        m.name = 'm'
        m.kind = Constants.UNIT_KIND
        m.persistableReference = Constants.M
        self.meta_dict[m.name] = m



class CreateLineNavigation(object):
    def __init__(self, args):
        entity = LineNavigation()
        if args.s:
            entity.create_schema_doc(entity.schema_md)
        if args.e:
            entity.to_json(entity.schema_example)
        if args.d:
            entity.translate_to_de_schema(entity.schema_search)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Validate lineNavigation json schema")
    parser.add_argument('-s', action='store_true', help='create a schema documentation', default=True)
    parser.add_argument('-e', action='store_true', help='create a line navigation example', default=True)
    parser.add_argument('-d', action='store_true', help='translate to a DE schema', default=True)
    CreateLineNavigation(parser.parse_args())
