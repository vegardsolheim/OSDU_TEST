# coding: utf-8
"""Validate json schema and create example json data for bin grids"""

import argparse
import datetime
from random import randint

import python_jsonschema_objects

from wke_base import WkeBase
from wke_constants import Constants


class BinGrid(WkeBase):
    """Class representing a bin grid"""
    ANN = 'Annotation'
    PRJ = "NativeProjectedCrs"
    GEO = "NativeGeographicCrs"
    WGS = "WGS84"
    EXTERNAL_IDs = [
        "Petrel:tenant1/ProjectLouisiana/1763349/a9b46fc4-1840-450a-ac01-d15bdaa086ba:0e55aefc-9bcb-4c66-7aa2-f27279df87a1"
    ]

    def __init__(self):
        super(BinGrid, self).__init__()
        self.bin_grid = None
        self.init_file_paths('geophysics', 'slb_wke_binGrid')
        self.merge_json(self.schema_template, self.schema_json)
        self.builder = python_jsonschema_objects.ObjectBuilder(self.schema_json)
        self.classes = self.builder.build_classes(
            strict=False)  # strict=True requires setting mandatory properties in constructor
        self._make_schema_dictionary()
        self.wke = None
        self.__make_bin_grid()

    def __make_bin_grid(self):
        self.wke = self.classes.BinGrid()
        self.__create_meta()
        self.wke.acl = self.make_dummy_acl()
        self.wke.legal = self.make_legal()
        self.wke.version = 1539161040831285
        self.wke.id = self.make_entity_reference()
        self.wke.ancestry = self.make_dummy_ancestry([['BP','wg']])
        self.wke.data = self.classes.BinGridData()
        self.wke.data.externalIds = self.EXTERNAL_IDs
        self.populate_entity_examples()
        self.populate_data_with_examples()
        self.__set_bin_grid_definition()
        self.__make_example_points()
        relationships = self.classes.Relationships()
        relationships.seismicSurvey = self.classes.ToOneRelationship(id="slb:petrel:survey_52933835937763",
                                                                     name="ST2013-L")
        relationships.parentEntity = self.classes.ToOneRelationship(id=self.make_entity_reference(other_key='bg_parent',
                                                                                                  entity='collection'))
        self.wke.data.relationships = relationships

        self.populate_meta()
        pass

    def __set_bin_grid_definition(self):
        bgo = self.classes.BinGridOperation()
        bgo.binGridOriginI = 1.0
        bgo.binGridOriginJ = 1.0
        bgo.binGridOriginEasting = 1276435.3032765291
        bgo.binGridOriginNorthing = 242030.60606052607
        bgo.binGridScaleFactor = 1.0
        bgo.binWidthI = 83.399917322118981
        bgo.binWidthJ = 91.7724245381447
        bgo.mapGridBearingJ = 206.58367335226012
        bgo.binNodeIncrementI= 1.0
        bgo.binNodeIncrementJ= 1.0
        bgo.transformationMethodNumber= 1049
        bgo.crsKey = self.PRJ
        self.wke.data.binGridOperation = bgo

    def __make_example_points(self):
        ann = [[1, 1], [67, 1], [67, 34], [1, 34]]
        prj = [[1276435.30327653, 242030.606060526], [1281357.78308799, 239567.365959832],
               [1280002.52085561, 236859.042489362], [1275080.04104415, 239322.282590056]]
        geo = [[-93.6037026271828, 29.3125129260562], [-93.5881090225113, 29.3060076035843],
               [-93.5921926370835, 29.2984877614165], [-93.6077853387376, 29.3049925939912]]
        wgs = [[-93.6038651382314, 29.312752098181], [-93.5882713360104, 29.3062471749063],
               [-93.5923550518139, 29.2987274982437], [-93.6079479522651, 29.3052319347273]]
        properties = {"ijNumbers": ann}
        self.wke.data.binNodePositions = list()
        mps = self.classes.AnyCrsGeoJsonMultiPoint(type='AnyCrsMultiPoint', coordinates=prj)
        fe = self.classes.AnyCrsGeoJsonFeature(type='AnyCrsFeature', geometry=mps)
        fe.properties = properties
        fc = self.classes.AnyCrsGeoJsonFeatureCollection(type='AnyCrsFeatureCollection', features=[fe],
                                                         persistableReferenceCrs=self.meta_dict[
                                                             self.PRJ].persistableReference)
        self.wke.data.binNodePositions.append(fc)
        mps = self.classes.AnyCrsGeoJsonMultiPoint(type='AnyCrsMultiPoint', coordinates=geo)
        fe = self.classes.AnyCrsGeoJsonFeature(type='AnyCrsFeature', geometry=mps)
        fe.properties = properties
        fc = self.classes.AnyCrsGeoJsonFeatureCollection(type='AnyCrsFeatureCollection', features=[fe],
                                                         persistableReferenceCrs=self.meta_dict[
                                                             self.GEO].persistableReference)
        self.wke.data.binNodePositions.append(fc)
        mps = self.classes.AnyCrsGeoJsonMultiPoint(type='AnyCrsMultiPoint', coordinates=wgs)
        fe = self.classes.AnyCrsGeoJsonFeature(type='AnyCrsFeature', geometry=mps)
        fe.properties = properties
        fc = self.classes.AnyCrsGeoJsonFeatureCollection(type='AnyCrsFeatureCollection', features=[fe],
                                                         persistableReferenceCrs=self.meta_dict[
                                                             self.WGS].persistableReference)
        self.wke.data.binNodePositions.append(fc)
        # close to make polygons
        ann.append([1, 1])
        prj.append([1276435.30327653, 242030.606060526])
        geo.append([-93.6037026271828, 29.3125129260562])
        wgs.append([-93.6038651382314, 29.312752098181])
        ps = self.classes.Polygon(type='Polygon', coordinates=[wgs])
        fe = self.classes.GeoJsonFeature(type='Feature', geometry=ps, properties={"name": str(self.wke.data.name)})
        fc = self.classes.GeoJsonFeatureCollection(type='FeatureCollection', features=[fe])
        self.wke.data.locationWGS84 = fc
        #
        # add perimeters
        self.wke.data.perimeters = list()
        properties = {"perimeterType": "Full Fold Coverage", "ijNumbers": ann}
        ps = self.classes.AnyCrsGeoJsonPolygon(type='AnyCrsPolygon', coordinates=[prj])
        fe = self.classes.AnyCrsGeoJsonFeature(type='AnyCrsFeature', geometry=ps, properties=properties)
        fc = self.classes.AnyCrsGeoJsonFeatureCollection(type='AnyCrsFeatureCollection', features=[fe],
                                                         persistableReferenceCrs=self.meta_dict[
                                                             self.PRJ].persistableReference)
        self.wke.data.perimeters.append(fc)
        ps = self.classes.AnyCrsGeoJsonPolygon(type='AnyCrsPolygon', coordinates=[geo])
        fe = self.classes.AnyCrsGeoJsonFeature(type='AnyCrsFeature', geometry=ps, properties=properties)
        fc = self.classes.AnyCrsGeoJsonFeatureCollection(type='AnyCrsFeatureCollection', features=[fe],
                                                         persistableReferenceCrs=self.meta_dict[
                                                             self.GEO].persistableReference)
        self.wke.data.perimeters.append(fc)

    def __create_meta(self):
        m = self.make_meta_item()
        m.name = 'NAD27 * OGP-Usa Conus / Louisiana South [26782,15851]'
        m.kind = Constants.CRS_KIND
        m.persistableReference = Constants.PROJCS_26782
        m.uncertainty = 0.5
        self.meta_dict[self.PRJ] = m

        m = self.make_meta_item()
        m.name = 'NAD27 * OGP-Usa Conus [4267,15851]'
        m.kind = Constants.CRS_KIND
        m.persistableReference = Constants.GEOGCS_4267
        m.uncertainty = 0.000002
        self.meta_dict[self.GEO] = m

        m = self.make_meta_item()
        m.name = 'WGS 84 [4326]'
        m.kind = Constants.CRS_KIND
        m.persistableReference = Constants.WGS84
        m.uncertainty = 0.000002
        self.meta_dict[self.WGS] = m

        m = self.make_meta_item()
        m.name = 'dega'
        m.kind = Constants.UNIT_KIND
        m.persistableReference = Constants.DEGA
        self.meta_dict['dega'] = m

        m = self.make_meta_item()
        m.name = 'ftUS'
        m.kind = Constants.UNIT_KIND
        m.persistableReference = Constants.FTUS
        self.meta_dict['ftUS'] = m

        m = self.make_meta_item()
        m.name = self.ANN
        m.kind = Constants.UNIT_KIND
        m.persistableReference = Constants.NONE
        self.meta_dict[self.ANN] = m


class CreateBinGrid(object):
    def __init__(self, args):
        entity = BinGrid()
        if args.e:
            entity.to_json(entity.schema_example)
        if args.s:
            entity.create_schema_doc(entity.schema_md)
        if args.d:
            entity.translate_to_de_schema(entity.schema_search)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Validate bin grid json schema")
    parser.add_argument('-s', action='store_true', help='create a schema documentation', default=True)
    parser.add_argument('-e', action='store_true', help='create a bin grid example', default=True)
    parser.add_argument('-d', action='store_true', help='translate to a DE schema', default=True)
    CreateBinGrid(parser.parse_args())
