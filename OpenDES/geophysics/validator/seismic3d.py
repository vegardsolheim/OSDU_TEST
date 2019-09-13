# coding: utf-8
"""Validate json schema and create example json data for seismic 3d"""

import argparse
import datetime
from random import randint

import python_jsonschema_objects

from wke_base import WkeBase
from wke_constants import Constants


class Seismic3D(WkeBase):
    """Class representing a seismic 3d"""
    ANN = 'Annotation'
    PRJ = "NativeProjectedCrs"
    GEO = "NativeGeographicCrs"
    WGS = "WGS84"
    EXTERNAL_IDs = [
        "Petrel:tenant1/ProjectLouisiana/3491763/a9b46fc4-1840-450a-ac01-d15bdaa086ba:aef0e55c-4fcb-4546-a7a2-9df8f27277a1"
    ]
    EBCDIC = ["C 1 CLIENT COMPANY CREW NO",
              "C 2 LINE line1dS AREA MAP ID",
              "C 3 REEL NO DAY-START OF REEL YEAR OBSERVER",
              "C 4 INSTRUMENT: DELPH MODEL xx SERIAL NO",
              "C 5 DATA TRACES/RECORD 1 AUXILIARY TRACES/RECORD 0 CDP FOLD",
              "C 6 SAMPLE INTERVAL 333 SAMPLES/TRACE 1496 BITS/IN 16 BYTES/SAMPLE 2",
              "C 7 RECORDING FORMAT FORMAT THIS REEL MEASUREMENT SYSTEM",
              "C 8 SAMPLE CODE: FIXED PT",
              "C 9 GAIN TYPE: FIXED",
              "C10 FILTERS: ALIAS 1500HZ NOTCH HZ BAND - HZ SLOPE - DB/OCT",
              "C11 SOURCE: TYPE NUMBER/POINT POINT INTERVAL",
              "C12 PATTERN: LENGTH WIDTH",
              "C13 SWEEP: START HZ END HZ LENGTH MS CHANEL NO TYPE",
              "C14 TAPER: START LENGTH MS END LENGTH MS TYPE",
              "C15 SPREAD: OFFSET MAX DISTANCE GROUP INTERVAL",
              "C16 GEOPHONES: PER GROUP SPACING FREQUENCY MFG MODEL",
              "C17 PATTERN: LENGTH WIDTH",
              "C18 TRACES SORTED BY: RECORD",
              "C19 AMPLITUDE RECOVERY: NONE",
              "C20 MAP PROJECTION ZONE ID COORDINATE UNITS",
              "C21 PROCESSING:",
              "C22 PROCESSING:",
              "C23 ",
              "C24 ",
              "C25 ",
              "C26 ",
              "C27 ",
              "C28 ",
              "C29 ",
              "C30 ",
              "C31 ",
              "C32 ",
              "C33 ",
              "C34 ",
              "C35 ",
              "C36 ",
              "C37 ",
              "C38 ",
              "C39 ",
              "C40 END EBCDIC "]

    def __init__(self):
        super(Seismic3D, self).__init__()
        self.seismic_3d = None
        self.init_file_paths('geophysics', 'slb_wke_seismic3d')
        self.merge_json(self.schema_template, self.schema_json)
        self.builder = python_jsonschema_objects.ObjectBuilder(self.schema_json)
        self.classes = self.builder.build_classes(
            strict=False)  # strict=True requires setting mandatory properties in constructor
        self._make_schema_dictionary()
        self.wke = None
        self.__make_seismic_3d()

    def __make_seismic_3d(self):
        self.wke = self.classes.Seismic3d()
        self.wke.acl = self.make_dummy_acl()
        self.wke.legal = self.make_legal()
        self.wke.ancestry = self.make_dummy_ancestry([['slb', 'petrel']])
        self.wke.data = self.classes.Seismic3dData()
        self.__create_meta()
        self.populate_entity_examples()
        self.populate_data_with_examples()
        self.__set_bin_grid_definition()
        self.__make_example_points()
        self.wke.data.originalBulk = self.classes.BulkReference(type="SEGY", url="sd://SNTC/colors/test.segy",
                                                                size=2873437400)
        derived = list()
        derived.append(self.classes.BulkReference(type="ZGY", url="sd://SNTC/colors/test.zgy", size=1223488818))
        derived.append(self.classes.BulkReference(type="DIO", url="sd://SNTC/colors/test.DIO", size=2653649950))
        self.wke.data.derivedBulk = derived
        relationships = self.classes.Relationships()
        relationships.binGrid = self.classes.ToOneRelationship(id="slb:wke:binGrid-5067af51fe6542968ce8868c01af6cb7")
        relationships.seismicSurvey = self.classes.ToOneRelationship(id="slb:wke:seismicSurvey3d-62d8fe58-c044-537a-b354-7f3f8e860421",
                                                                     name="ST2013-L")
        self.wke.data.relationships = relationships
        self.wke.data.externalIds = self.EXTERNAL_IDs
        self.wke.data.textualFileHeader = [self.make_ebcdic()]
        self.__make_additional_metadata()
        self.register_property_name_with_meta('seismicProperty', 'seismicProperty')
        self.register_property_name_with_meta('ShortTime', 'verticalDomain')
        self.populate_meta()
        pass

    def __make_additional_metadata(self):
        mis = list()
        mis.append(self.classes.AdditionalMetaItem(name='SOURCE BARCODE', value=3843967263, valueAsString='3843967263'))
        mis.append(self.classes.AdditionalMetaItem(name='ORIGINAL FILE NAME', value='1_67_Srv3D_1_8_Original.sgy',
                                                   valueAsString='1_67_Srv3D_1_8_Original.sgy'))
        mis.append(self.classes.AdditionalMetaItem(name='BIN SPACING', value=90, valueAsString='90'))
        self.wke.data.additionalMetaData = mis

    @staticmethod
    def make_ebcdic():
        result = ""
        for card in Seismic3D.EBCDIC:
            result += card.ljust(80)
        return result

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
        bgo.binNodeIncrementI = 1.0
        bgo.binNodeIncrementJ = 1.0
        bgo.transformationMethodNumber = 1049
        self.wke.data.binGridOperation = bgo
        coo = [float(bgo.binGridOriginEasting), float(bgo.binGridOriginNorthing), -1234.0]
        mps = self.classes.AnyCrsGeoJsonPoint(type='AnyCrsPoint', coordinates=coo)
        fe = self.classes.AnyCrsGeoJsonFeature(type='AnyCrsFeature', geometry=mps)
        fc = self.classes.AnyCrsGeoJsonFeatureCollection(type='AnyCrsFeatureCollection', features=[fe],
                                                         persistableReferenceCrs=self.meta_dict[
                                                             self.PRJ].persistableReference,
                                                         persistableReferenceUnitZ=self.meta_dict[
                                                             'ms'].persistableReference
                                                         )
        self.wke.data.locationAtIndexZero = fc
        # idx_zero = self.classes.Point3dNonGeoJson(coordinates=coo, crsKey='NativeProjectedCrs', unitKey='ms')
        # self.wke.data.locationAtIndexZero = idx_zero
        self.wke.data.elevationReferenceTime = self.__elevation_reference()

    def __elevation_reference(self):
        v_d = self.make_value_with_unit(unit_key='ft', value=0.0)
        v_v = self.make_value_with_unit(unit_key='ft/s', value=4800)
        return self.classes.ElevationReference(elevationFromMsl=v_d, name='SRD', replacementVelocity=v_v)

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
        m.name = 'amplitude'
        m.kind = Constants.UNIT_KIND
        m.persistableReference = Constants.NONE
        self.meta_dict['amplitude'] = m

        m = self.make_meta_item()
        m.name = 'deg'
        m.kind = Constants.UNIT_KIND
        m.persistableReference = Constants.DEGA
        self.meta_dict['deg'] = m
        self.register_property_name_with_meta('deg', 'binGridOperation.mapGridBearingJ')

        m = self.make_meta_item()
        m.name = 'ms'
        m.kind = Constants.UNIT_KIND
        m.persistableReference = Constants.MS
        self.meta_dict['ms'] = m

        m = self.make_meta_item()
        m.name = 'ft/s'
        m.kind = Constants.UNIT_KIND
        m.persistableReference = Constants.FT_P_S
        self.meta_dict[m.name] = m

        m = self.make_meta_item()
        m.name = 'ShortTime'
        m.kind = Constants.MEASUREMENT_KIND
        m.persistableReference = Constants.SHORT_TIME
        self.meta_dict['ShortTime'] = m

        m = self.make_meta_item()
        m.name = 'seismicProperty'
        m.kind = Constants.MEASUREMENT_KIND
        m.persistableReference = Constants.INSTANTANEOUS_AMPLITUDE
        self.meta_dict['seismicProperty'] = m

        m = self.make_meta_item()
        m.name = 'ftUS'
        m.kind = Constants.UNIT_KIND
        m.persistableReference = Constants.FTUS
        self.meta_dict['ftUS'] = m

        m = self.make_meta_item()
        m.name = 'ft'
        m.kind = Constants.UNIT_KIND
        m.persistableReference = Constants.FT
        self.meta_dict['ft'] = m

        m = self.make_meta_item()
        m.name = self.ANN
        m.kind = Constants.UNIT_KIND
        m.persistableReference = Constants.NONE
        self.meta_dict[self.ANN] = m


class CreateSeismic3D(object):
    def __init__(self, args):
        entity = Seismic3D()
        if args.e:
            entity.to_json(entity.schema_example)
        if args.s:
            entity.create_schema_doc(entity.schema_md)
        if args.d:
            entity.translate_to_de_schema(entity.schema_search)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Validate seismic3d json schema")
    parser.add_argument('-s', action='store_true', help='create a schema documentation', default=True)
    parser.add_argument('-e', action='store_true', help='create a seismic3d example', default=True)
    parser.add_argument('-d', action='store_true', help='translate to a DE schema', default=True)
    CreateSeismic3D(parser.parse_args())
