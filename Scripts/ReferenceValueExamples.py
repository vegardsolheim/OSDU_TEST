import os

from Scripts.Constants import Constants
from Scripts.Utility import Utility


class ReferenceValueExamples(object):
    INITIALIZED = False
    EXAMPLE = dict()
    UOM = dict()
    ALL_UNITS = dict()
    ALL_UNIT_QUANTITIES = dict()
    SPECIALS = {'frequency': 'Hz',
                'length': 'm',
                'plane angle': 'dega',
                'pressure': 'psi',
                'time': 's',
                'volume': 'bbl',
                'volume per time': 'bbl/d',
                'volume per volume': '%[vol]'}

    def __init__(self):
        pass  # static

    @staticmethod
    def initialize():
        if not ReferenceValueExamples.INITIALIZED and Constants.REFERENCE_VALUES_REPO:
            folder = 'Manifests/reference-data'.split('/')
            path = os.path.join(Constants.REFERENCE_VALUES_REPO, *folder)
            files = Utility.find_files(directory_parts=None, root=path, search_expression='*.json')
            for file in files:
                ReferenceValueExamples.__parse_one_file(file)
        ReferenceValueExamples.INITIALIZED = True

    @staticmethod
    def __parse_one_file(file: str):
        et = os.path.basename(file).split('.')[0]
        manifest = Utility.load_json(file)
        if manifest:
            items = manifest.get(Constants.MANIFEST_REF_DATA, list())
            if et == 'UnitOfMeasure':
                ReferenceValueExamples.ALL_UNITS = items
                ReferenceValueExamples.__built_uom_references()
            else:
                if et == 'UnitQuantity':
                    ReferenceValueExamples.ALL_UNIT_QUANTITIES = items
                    ReferenceValueExamples.__built_uom_references()
                for item in items:
                    iid = item.get(Constants.SYS_ID).replace(Constants.MANIFEST_SRN_NAMESPACE,
                                                             Constants.SRN_NAMESPACE_PREFIX)
                    if et not in ReferenceValueExamples.EXAMPLE:
                        ReferenceValueExamples.EXAMPLE[et] = dict()
                        ReferenceValueExamples.EXAMPLE[et]['default'] = iid
                        break

    @staticmethod
    def __built_uom_references():
        et = 'UnitOfMeasure'
        lut = dict()
        if len(ReferenceValueExamples.ALL_UNITS) > 0 and len(ReferenceValueExamples.ALL_UNIT_QUANTITIES) > 0:
            for uom in ReferenceValueExamples.ALL_UNITS:
                uc = uom.get(Constants.SYS_DATA, dict()).get('Code')
                if uc is not None:
                    data = uom.get(Constants.SYS_DATA, dict())
                    lut[uc] = {
                        'id': uom.get(Constants.SYS_ID, 'Error ID'),
                        'PersistableReference': data.get('PersistableReference', 'Error'),
                        'Code': data.get('Code', 'Error')
                    }
            for uq in ReferenceValueExamples.ALL_UNIT_QUANTITIES:
                uqc = uq.get(Constants.SYS_DATA, dict()).get('Code')
                units = uq.get(Constants.SYS_DATA, dict()).get('MemberUnits')
                if units is not None:
                    one_unit = ReferenceValueExamples.__get_default_unit(uqc, units, lut)
                    if one_unit is None:
                        continue
                    iid = one_unit.get(Constants.SYS_ID)
                    pr = one_unit.get('PersistableReference')
                    if iid and pr:
                        iid = iid.replace(Constants.MANIFEST_SRN_NAMESPACE,
                                          Constants.SRN_NAMESPACE_PREFIX)
                        uc = one_unit.get('Code')
                        ReferenceValueExamples.UOM[uqc] = {Constants.SYS_ID: iid,
                                                           'persistableReference': pr,
                                                           'name': uc}
                        if et not in ReferenceValueExamples.EXAMPLE:
                            ReferenceValueExamples.EXAMPLE[et] = dict()
                        if 'default' not in ReferenceValueExamples.EXAMPLE[et] and uqc == 'length':
                            ReferenceValueExamples.EXAMPLE[et]['default'] = iid

    @staticmethod
    def __get_default_unit(unit_quantity: str, units: list, lut: dict):
        if unit_quantity in ReferenceValueExamples.SPECIALS:
            ouc = ReferenceValueExamples.SPECIALS[unit_quantity]
        else:
            ouc = units[int(len(units) / 2)]
        one_unit = lut.get(ouc)
        return one_unit
