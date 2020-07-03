import json
from OsduSchemaComposer import Utility
from urllib import parse
import math
import os
import datetime
import openpyxl
from ExtractPropertyList import ReferenceValueProposalWorkbook as Rvp_Wb


class UoMManifests(object):
    NAMESPACE = '$$NAMESPACE$$'
    ACL = {'Owners': ['$$DATA_OWNERS_GROUP$$'], 'Viewers': ['$$DATA_VIEWERS_GROUP$$']}
    LEGAL = {'LegalTags': ['$$LEGAL_TAG$$'], 'OtherRelevantDataCountries': ['$$ISO_3166_ALPHA_2_CODE$$']}
    TYPE_FMT = 'srn:$$NAMESPACE$$:reference-data/{}:'

    def __init__(self):
        repo = 'C:\\Users\\gehrmann\\git_repos\\PyCharm\\osdu-ref-values'
        catalog_path = os.path.join(repo, 'Resources', 'Energistics', 'EnergisticsUoM.json')
        u_manifest_path = os.path.join(repo, 'Manifests', 'reference-data', 'UnitOfMeasure.1.0.0.manifests.json')
        m_manifest_path = os.path.join(repo, 'Manifests', 'reference-data', 'UnitQuantity.1.0.0.manifests.json')
        u_authoring_path = os.path.join(repo, 'Authoring', 'UnitOfMeasure.1.0.0.xlsx')
        m_authoring_path = os.path.join(repo, 'Authoring', 'UnitQuantity.1.0.0.xlsx')
        self.units = list()
        self.measurements = dict()
        catalog = Catalog(Utility.load_json(catalog_path))
        for item in catalog.get_units():
            self.units.append(Unit(item, catalog).to_dict())
        u_manifest = list()
        for item in self.units:
            manifest = self.__create_manifest('UnitOfMeasure', 'osdu:osdu:UnitOfMeasure:1.0.0', item)
            u_manifest.append(manifest)
        Utility.save_json(u_manifest, u_manifest_path)
        ExcelReferenceValues(u_authoring_path, self.units)
        m_manifest = list()
        for m in catalog.get_dimensions():
            Measurement(self.measurements, m, True)
            Measurement(self.measurements, m, False)
        for m in catalog.get_quantities():
            Measurement(self.measurements, m, False)

        for m in self.measurements.values():
            manifest = self.__create_manifest('UnitQuantity', 'osdu:osdu:UnitQuantity:1.0.0', m)
            m_manifest.append(manifest)
        Utility.save_json(m_manifest, m_manifest_path)
        ExcelReferenceValues(m_authoring_path, self.measurements.values())

    @staticmethod
    def __create_manifest(entity, kind, item):
        t = datetime.datetime.utcnow().replace(microsecond=0).isoformat() + 'Z'
        manifest = dict()
        identity = item['ID']
        manifest['ResourceTypeID'] = UoMManifests.TYPE_FMT.format(entity)
        manifest['Manifest'] = {
            'ID': "srn:reference-data/UnitQuantity:{}:".format(identity),
            'Kind': kind,
            'GroupType': 'reference-data',
            'Version': 1,
            'ACL': UoMManifests.ACL,
            'Legal': UoMManifests.LEGAL,
            'ResourceObjectCreationDateTime': t,
            'ResourceVersionCreationDateTime': t,
            'Data': item
        }
        return manifest


class ExcelReferenceValues(object):
    def __init__(self, path, catalog):
        self.wb = openpyxl.load_workbook(filename=path, data_only=True)
        row = self.wb.active[1]
        look_up = dict()
        for cell in row:
            if cell.value is not None:
                value = cell.value
                if value in Rvp_Wb.DEFAULT_HDR:
                    i = Rvp_Wb.DEFAULT_HDR.index(cell.value)
                    value = Rvp_Wb.DEFAULT_PRP[i]
                look_up[value] = cell.column
        row_no = 2
        for item in catalog:
            for key, value in item.items():
                if key in look_up:
                    col = look_up[key]
                    self.wb.active.cell(row=row_no, column=col, value=value)
            row_no += 1
        try:
            self.wb.save(path)
        except PermissionError:
            print('Error: no permission to write {} - file opened in Excel?'.format(path))


class Catalog(object):
    def __init__(self, catalog: dict):
        self.the_catalog = catalog

    def get_dimension(self, dimension_code):
        for dim in self.get_dimensions():
            if dim['dimension'] == dimension_code:
                return dim
        return None

    def get_units(self):
        return self.the_catalog['uomDictionary']['unitSet']['unit']

    def get_dimensions(self):
        return self.the_catalog['uomDictionary']['unitDimensionSet']['unitDimension']

    def get_quantities(self):
        return self.the_catalog['uomDictionary']['quantityClassSet']['quantityClass']


class Unit(object):
    def __init__(self, energistics_unit: dict, catalog: Catalog):
        prp = dict()
        sym = energistics_unit['symbol']
        prp['ID'] = parse.quote_plus(sym)
        prp['InactiveIndicator'] = False
        description = energistics_unit.get('description', None)
        if description:
            prp['Description'] = description
        prp['Code'] = sym
        prp['UnitQuantityID'] = 'srn:$$NAMESPACE$$:reference-data/UnitQuantity:{}:'.format(
            parse.quote_plus(energistics_unit['dimension']))
        prp['UnitOfMeasureSymbol'] = sym
        prp['UnitDimensionCode'] = energistics_unit['dimension']
        prp['Name'] = energistics_unit['name']
        prp['IsBaseUnit'] = 'isBase' in energistics_unit
        dim = catalog.get_dimension(energistics_unit['dimension'])
        prp['UnitDimensionName'] = dim['name']
        a = self.__get_number(energistics_unit, 'A')
        b = self.__get_number(energistics_unit, 'B')
        c = self.__get_number(energistics_unit, 'C')
        d = self.__get_number(energistics_unit, 'D')
        prp['CoefficientA'] = a
        prp['CoefficientB'] = b
        prp['CoefficientC'] = c
        prp['CoefficientD'] = d
        prp['PersistableReference'] = self.__pr(prp)
        self.properties = prp

    @staticmethod
    def __pr(prp: dict):
        pr = {'abcd': {'a': prp['CoefficientA'], 'b': prp['CoefficientB'],
                       'c': prp['CoefficientC'], 'd': prp['CoefficientD']},
              'symbol': prp['Code'],
              'baseMeasurement': {'ancestry': prp['UnitDimensionCode'],
                                  'type': 'UM'},
              'type': 'UAD'
              }
        return json.dumps(pr, separators=(',', ':'))

    @staticmethod
    def __get_number(energistics_unit: dict, coefficient: str):
        default = '0'
        if coefficient in ['B', 'C']:
            default = '1'
        c = energistics_unit.get(coefficient, default)
        if 'PI' in c:
            v = 1.0
            for fac in c.split('*'):
                if fac == 'PI':
                    v *= math.pi
                else:
                    v *= float(fac)
            return v
        else:
            return float(c)

    def to_dict(self):
        return self.properties


class Measurement(object):
    def __init__(self, measurements: dict, energistics_um: dict, is_dim):
        code = energistics_um['name']
        name = code
        dim = energistics_um['dimension']
        member_units = None
        ancestry = '.'.join([dim, code])
        if 'memberUnit' in energistics_um:  # this is a unit quantity
            member_units = energistics_um['memberUnit']
        else:  # this is a dimension
            if is_dim:
                code = dim
                ancestry = code
        if code not in measurements:
            measurements[code] = dict()
        prp = measurements[code]
        prp['ID'] = parse.quote_plus(code)
        prp['InactiveIndicator'] = False
        prp['Code'] = code
        prp['UnitDimension'] = dim
        prp['Name'] = name
        prp['BaseForConversion'] = energistics_um['baseForConversion']

        if member_units:
            prp['MemberUnits'] = member_units

        prp['ParentUnitQuantity'] = dim
        prp['PersistableReference'] = self.__pr(ancestry)

    @staticmethod
    def __pr(ancestry: str):
        pr = {'ancestry': ancestry, 'type': 'UM'}
        return json.dumps(pr, separators=(',', ':'))


if __name__ == '__main__':
    UoMManifests()
