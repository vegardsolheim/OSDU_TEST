# coding: utf-8
"""Validate json schema and create example json data for seismic 2d"""

import argparse

import python_jsonschema_objects

from wke_base import WkeBase
from wke_constants import Constants
from seismic3d import Seismic3D


class Seismic2d(WkeBase):
    """Class representing an seismic 2d"""
    WGS = "WGS84"

    def __init__(self):
        super(Seismic2d, self).__init__()
        self.init_file_paths('geophysics', 'slb_wke_seismic2d')
        self.merge_json(self.schema_template, self.schema_json)
        self.builder = python_jsonschema_objects.ObjectBuilder(self.schema_json)
        self.classes = self.builder.build_classes(
            strict=False)  # strict=True requires setting mandatory properties in constructor
        self._make_schema_dictionary()
        self.wke = None
        self.__make_empty_entity()

    def __make_empty_entity(self):
        self.wke = self.classes.Seismic2d()
        self.wke.acl = self.make_dummy_acl()
        self.wke.legal = self.make_legal()
        self.wke.id = self.make_entity_reference()
        self.wke.ancestry = self.make_dummy_ancestry(list())
        self.wke.data = self.classes.Seismic2dData()
        self.__create_meta()
        self.populate_entity_examples()
        self.populate_data_with_examples()
        self.__create_original_geometry()
        self.__create_wgs84_geometry()
        self.wke.data.textualFileHeader = [Seismic3D.make_ebcdic()]
        self.wke.data.originalBulk = self.classes.BulkReference(type="SEGY", url="sd://SNTC/colors/line2d.segy")
        derived = list()
        derived.append(self.classes.BulkReference(type="OpenVDS", url="sd://SNTC/colors/line2d.ovds"))
        derived.append(self.classes.BulkReference(type="DIO", url="sd://SNTC/colors/line2d.DIO"))
        self.wke.data.derivedBulk = derived

        rel = self.classes.Relationships(lineNavigation=self.classes.ToOneRelationship(
            id='slb:wke:lineNavigation-8a31a74a-b27e-5380-9da2-e65c07344636'))
        rel.parentEntity = self.classes.ToOneRelationship(id=self.make_entity_reference(other_key='ln_parent',
                                                                                        entity='collection'))
        rel.seismicSurvey = self.classes.ToOneRelationship(id=self.make_entity_reference(other_key='ln_survey',
                                                                                         entity='seismicSurvey2d'),
                                                           name='ST2009-2D')
        self.wke.data.relationships = rel
        v_d = self.make_value_with_unit(unit_key='m', value=0.0)
        v_v = self.make_value_with_unit(unit_key='m/s', value=4800)
        self.wke.data.elevationReferenceTime = self.classes.TimeElevationReference(elevationFromMsl=v_d, name='SRD',
                                                                                   replacementVelocity=v_v)
        self.wke.data.elevationReferenceDepth = self.classes.SimpleElevationReference(elevationFromMsl=v_d, name='MSL')
        self.register_property_name_with_meta('m', 'originalGeometry.features.[].geometries.coordinates.[..][2]')
        self.register_property_name_with_meta('seismicProperty', 'seismicProperty')
        self.register_property_name_with_meta('ShortTime', 'ShortTime')
        self.populate_meta()
        pass

    def __create_original_geometry(self):
        fes = list()
        coordinates = [[167438.06, 7391101.72, 59], [167160.34, 7391174.24, 59]]
        ls = self.classes.AnyCrsGeoJsonLineString(type='AnyCrsLineString', coordinates=coordinates)
        fe = self.classes.AnyCrsGeoJsonFeature(type='AnyCrsFeature', geometry=ls)
        fe.properties = {
            "cdpNumbers": [2597, 2620],
            "shotPointNumbers": [635.8, 641.55],
            "traceIndexNumbers": [0, 23]}
        fes.append(fe)
        coordinates = [[166991.3, 7391218.39, 59],  [166714.34, 7391295.32, 59]]
        ls = self.classes.AnyCrsGeoJsonLineString(type='AnyCrsLineString', coordinates=coordinates)
        fe = self.classes.AnyCrsGeoJsonFeature(type='AnyCrsFeature', geometry=ls)
        fe.properties = {
            "cdpNumbers": [2634, 2657],
            "shotPointNumbers": [645.05, 650.8],
            "traceIndexNumbers": [24, 47]}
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
        m.name = 'm'
        m.kind = Constants.UNIT_KIND
        m.persistableReference = Constants.M
        self.meta_dict['m'] = m

        m = self.make_meta_item()
        m.name = 'ms'
        m.kind = Constants.UNIT_KIND
        m.persistableReference = Constants.MS
        self.meta_dict['ms'] = m

        m = self.make_meta_item()
        m.name = 'ftUS'
        m.kind = Constants.UNIT_KIND
        m.persistableReference = Constants.FTUS
        self.meta_dict[m.name] = m

        m = self.make_meta_item()
        m.name = 'deg'
        m.kind = Constants.UNIT_KIND
        m.persistableReference = Constants.DEGA
        self.meta_dict[m.name] = m

        m = self.make_meta_item()
        m.name = 'm/s'
        m.kind = Constants.UNIT_KIND
        m.persistableReference = Constants.M_P_S
        self.meta_dict[m.name] = m

        m = self.make_meta_item()
        m.name = 'seismicProperty'
        m.kind = Constants.MEASUREMENT_KIND
        m.persistableReference = Constants.INSTANTANEOUS_AMPLITUDE
        self.meta_dict['seismicProperty'] = m

        m = self.make_meta_item()
        m.name = 'ShortTime'
        m.kind = Constants.MEASUREMENT_KIND
        m.persistableReference = Constants.SHORT_TIME
        self.meta_dict['ShortTime'] = m

        m = self.make_meta_item()
        m.name = 'amplitude'
        m.kind = Constants.UNIT_KIND
        m.persistableReference = Constants.NONE
        self.meta_dict['amplitude'] = m


class CreateSeismic2d(object):
    def __init__(self, args):
        entity = Seismic2d()
        if args.s:
            entity.create_schema_doc(entity.schema_md)
        if args.e:
            entity.to_json(entity.schema_example)
        if args.d:
            entity.translate_to_de_schema(entity.schema_search)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Validate seismic2d json schema")
    parser.add_argument('-s', action='store_true', help='create a schema documentation', default=True)
    parser.add_argument('-e', action='store_true', help='create a seismic 2d example', default=True)
    parser.add_argument('-d', action='store_true', help='translate to a DE schema', default=True)
    CreateSeismic2d(parser.parse_args())
