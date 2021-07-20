import os

from Scripts.Constants import Constants
from Scripts.Utility import Utility


class ReferenceValueExamples(object):
    INITIALIZED = False
    EXAMPLE = dict()
    UOM = dict()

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
            for item in items:
                iid = item.get(Constants.SYS_ID).replace(Constants.MANIFEST_SRN_NAMESPACE,
                                                         Constants.SRN_NAMESPACE_PREFIX)
                if et not in ReferenceValueExamples.EXAMPLE:
                    ReferenceValueExamples.EXAMPLE[et] = dict()
                if et != 'UnitOfMeasure':
                    ReferenceValueExamples.EXAMPLE[et]['default'] = iid
                    break
                else:
                    ReferenceValueExamples.__built_uom_references(et, item, iid)

    @staticmethod
    def __built_uom_references(et: str, item: dict, iid: str):
        um = item.get('data', dict()).get('UnitDimensionName')
        if um and um not in ReferenceValueExamples.EXAMPLE[et]:
            ReferenceValueExamples.EXAMPLE[et][um] = iid
            pr = item.get(Constants.SYS_DATA, dict()).get('PersistableReference')
            name = item.get(Constants.SYS_DATA, dict()).get('Code')
            ReferenceValueExamples.UOM[um] = {Constants.SYS_ID: iid,
                                              'persistableReference': pr,
                                              'name': name}
            if 'default' not in ReferenceValueExamples.EXAMPLE[et] and um == 'length':
                ReferenceValueExamples.EXAMPLE[et]['default'] = iid
