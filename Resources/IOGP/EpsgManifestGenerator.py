import datetime
import json
import os
import requests
import argparse
from typing import Union
import sys
from EPSG import CoordinateReferenceSystem
from EPSG import PersistableReference
from EPSG import EsriWkt

# this is needed because we borrow the Constants from the general ManifestGenerator
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from ManifestGenerator import Constants


class Logger(object):
    ERRORS = list()

    def __init__(self):
        """Static class, no init required"""
        pass

    @staticmethod
    def log_error_or_warning(text: str):
        print(text)
        Logger.ERRORS.append(text)

    @staticmethod
    def report():
        print('\n')
        if len(Logger.ERRORS) > 0:
            print('\nErrors and warnings (summary):')
            print('\n'.join(Logger.ERRORS))
        else:
            print('Success: No Errors or Warnings.')

    @staticmethod
    def error_abort(error_message: str):
        Logger.log_error_or_warning(error_message)
        Logger.report()
        exit(-1)


class Cleaner(object):
    def __init__(self):
        # static
        pass

    @staticmethod
    def clean_nones(value):
        """
        Recursively remove all None values from dictionaries and lists, and returns
        the result as a new dictionary or list.
        """
        if isinstance(value, list):
            return [Cleaner.clean_nones(x) for x in value if x is not None]
        elif isinstance(value, dict):
            return {
                key: Cleaner.clean_nones(val)
                for key, val in value.items()
                if val is not None
            }
        else:
            return value


class GeoRepository(object):
    GEO_REPOSITORY_URL = 'https://apps.epsg.org/api/v1/{}/{}'
    LOCAL_CACHE = os.path.join(os.path.dirname(__file__), '.http_cache')
    CRS = 'CoordRefSystem'
    TRF = 'Transformation'
    GENERIC = [CRS, TRF]
    UTF8 = 'utf-8'
    HEADERS = {
        'Accept': 'application/json'
    }
    TYPE_LOOKUP = {'projected': 'ProjectedCoordRefSystem',
                   'geographic 2D': 'GeodeticCoordRefSystem',
                   'geographic 3D': 'GeodeticCoordRefSystem'}
    ENUM_LOOKUP = {'projected': CoordinateReferenceSystem.CRSType.PROJECTED_CRS,
                   'geographic 2D': CoordinateReferenceSystem.CRSType.GEODETIC_CRS,
                   'geographic 3D': CoordinateReferenceSystem.CRSType.GEODETIC_CRS}

    @staticmethod
    def create_path(geo_repository_type: str, code: str) -> str:
        path = os.path.join(GeoRepository.LOCAL_CACHE, geo_repository_type, '{}.json'.format(code))
        return path

    @staticmethod
    def create_url(geo_repository_type: str, code: str) -> str:
        if geo_repository_type in GeoRepository.GENERIC:
            url = GeoRepository.GEO_REPOSITORY_URL.format(geo_repository_type,
                                                          '?keywords={}&page=0&pageSize=1'
                                                          '&includeDeprecated=true&includeWorld=true'.format(code))
        else:
            url = GeoRepository.GEO_REPOSITORY_URL.format(geo_repository_type, code)
        return url

    @staticmethod
    def get_item(geo_repository_type: str, code: str) -> dict:
        path = GeoRepository.create_path(geo_repository_type, code)
        if os.path.isfile(path):
            try:
                with open(path, "r", encoding=GeoRepository.UTF8) as text_file:
                    j_obj = json.load(text_file)
                return j_obj
            except json.decoder.JSONDecodeError as err:
                Logger.error_abort('Error loading JSON {}: {}.'.format(path, str(err)))
        else:
            url = GeoRepository.create_url(geo_repository_type, code)
            try:
                response = requests.request("GET", url, headers=GeoRepository.HEADERS)
                if response.status_code in range(200, 300):
                    j_obj = json.loads(response.text, encoding=GeoRepository.UTF8)
                    count = j_obj.get('Count', 0)
                    if count > 0:
                        os.makedirs(os.path.dirname(path), exist_ok=True)
                        with open(path, "w", encoding=GeoRepository.UTF8) as text_file:
                            json.dump(j_obj, text_file, indent=2)
                    return j_obj
            except requests.exceptions.RequestException as err:
                Logger.error_abort('Error on request {}: {}.'.format(url, str(err)))
            except json.decoder.JSONDecodeError as err:
                Logger.error_abort('Error decoding JSON {}: {}.'.format(url, str(err)))

    @staticmethod
    def get_crs(code: str) -> dict:
        generic = GeoRepository.get_item(GeoRepository.CRS, code)
        results = generic.get("Results", [])
        if len(results) > 0 and isinstance(results[0], dict):
            t = results[0].get('Type', None)
            if t in GeoRepository.TYPE_LOOKUP:
                t = GeoRepository.TYPE_LOOKUP[t]
                specific = GeoRepository.get_item(t, code)
                return specific
        return dict()


class EpsgManifestGenerator(object):
    #  Avoid conflict with the workbook-generated manifests - for the moment
    ROOT = os.path.dirname(__file__)
    CRS_MANIFEST = [ROOT, 'Manifests', 'reference-data', 'CoordinateReferenceSystem.1.0.0.json']
    CODE_SPACE = 'EPSG'
    SCHEMA = 'CoordinateReferenceSystem:1.0.0'
    PR_VERSION = 'PE_10_3_1'
    # property names
    NAME = 'Name'
    CODE = 'Code'

    def __init__(self):
        parser = argparse.ArgumentParser(
            description="Given a an EPSG code or codes, create a late-bound CRS (only -crs defined) or "
                        "a transformation (only -trf defined) or an early-bound CRS, binding -trf to -crs.")
        parser.add_argument('-crs', type=str,
                            help='The EPSG code of the CRS',
                            default=None)
        parser.add_argument('-trf', help='The EPSG Code of the Transformation',
                            default=None)
        arguments = parser.parse_args()
        self.esri = EsriWkt.EsriWkt()
        self.catalog = self.__load_manifest()
        self.crs = arguments.crs
        self.trf = arguments.trf
        if self.crs is not None:
            lb_crs = self.__create_lb_crs(self.crs)
            print('Created {}'.format(self.__get_catalog_item_name(lb_crs)))
        self.__save_manifest()

    def __get_catalog_item_name(self, cat_id: str) -> str:
        result = 'error'
        if cat_id.startswith(Constants.SRN_NAMESPACE_PREFIX):
            cat_id = cat_id.split('reference-data/CoordinateReferenceSystem:')[-1]
            record = self.catalog.get(cat_id, dict()).get('data')
            if record is not None:
                return record.name
        return result

    @staticmethod
    def __load_manifest() -> dict:
        result = dict()
        path = os.path.join(*EpsgManifestGenerator.CRS_MANIFEST)
        if os.path.isfile(path):
            with open(path, "r", encoding=GeoRepository.UTF8) as text_file:
                j_obj = json.load(text_file)
            for item in j_obj:
                record = item
                crs = CoordinateReferenceSystem.coordinate_reference_system_from_dict(item['data'])
                record['data'] = crs
                result[crs.id] = record
        return result

    def __save_manifest(self):
        crs_list = list()
        keys = sorted(self.catalog.keys())
        for key in keys:
            record = self.catalog[key]
            crs = CoordinateReferenceSystem.coordinate_reference_system_to_dict(record['data'])
            record['data'] = crs
            crs_list.append(record)
        crs_list = Cleaner.clean_nones(crs_list)
        if len(crs_list) > 0:
            path = os.path.join(*EpsgManifestGenerator.CRS_MANIFEST)
            print(path)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding=GeoRepository.UTF8) as text_file:
                json.dump(crs_list, text_file, indent=2)

    @staticmethod
    def __create_manifest_record(kind, identity, data) -> dict:
        manifest = {
            'id': '{}:{}/{}:{}'.format(Constants.SRN_NAMESPACE_PREFIX, Constants.REF_DATA,
                                       EpsgManifestGenerator.SCHEMA.split(':')[0], identity),
            'kind': '{}:{}'.format(Constants.SCHEMA_AUTHORITY_SOURCE, kind),
            'acl': Constants.ACL,
            'legal': Constants.LEGAL,
            'data': data
        }
        return manifest

    def __create_lb_crs(self, code: str) -> str:
        item_id = ''
        crs = GeoRepository.get_crs(code)
        if len(crs) > 0:
            data = CoordinateReferenceSystem.coordinate_reference_system_from_dict(dict())
            data.code = code
            data.code_as_number = int(code)
            data.code_space = self.CODE_SPACE
            t = GeoRepository.ENUM_LOOKUP[crs['Kind']]
            data.coordinate_reference_system_type = t
            data.id = '{}.{}.{}'.format(t.value, self.CODE_SPACE, code)
            data.name = crs.get(EpsgManifestGenerator.NAME)
            data.datum = self.__extract_datum(crs.get('Datum'))
            data.kind = crs.get('Kind')
            data.code_as_number = crs.get('Code')
            data.base_crs = self.__extract_base_crs(crs.get('BaseCoordRefSystem'))
            data.projection = self.__extract_projection(crs.get('Projection'))
            rd = crs.get('RevisionDate')
            data.revision_date = datetime.datetime.fromisoformat(rd)
            data.description = crs.get('Remark')
            data.datum_ensemble = self.__extract_datum_ensemble(crs.get('DatumEnsemble'))
            if 'Usage' in crs:
                self.__extract_usage(crs, data)
            data.coordinate_system = self.__extract_coordinate_system(crs.get('CoordSys'))
            data.persistable_reference = self.__create_lb_pr(code)
            record = self.__create_manifest_record(self.SCHEMA, data.id, data)
            self.catalog[data.id] = record
            item_id = record.get('id')
        return item_id

    def __extract_base_crs(self, base_crs_in: Union[dict, None]) -> Union[CoordinateReferenceSystem.BaseCRS, None]:
        crs = None
        if base_crs_in is not None:
            crs = CoordinateReferenceSystem.BaseCRS()
            crs.authority_code = CoordinateReferenceSystem.BaseCRSAuthorityCode()
            code = base_crs_in.get(EpsgManifestGenerator.CODE)
            crs.authority_code.code = code
            crs.authority_code.authority = EpsgManifestGenerator.CODE_SPACE
            crs.name = base_crs_in.get(EpsgManifestGenerator.NAME)
            if code is not None:
                crs.base_crsid = self.__create_lb_crs(str(code))
        return crs

    @staticmethod
    def __extract_projection(prj_in: Union[dict, None]) -> Union[CoordinateReferenceSystem.Projection, None]:
        prj = None
        if prj_in is not None:
            prj = CoordinateReferenceSystem.Projection()
            prj.authority_code = CoordinateReferenceSystem.ProjectionOperationAuthorityCode()
            prj.authority_code.code = prj_in.get(EpsgManifestGenerator.CODE)
            prj.authority_code.authority = EpsgManifestGenerator.CODE_SPACE
            prj.name = prj_in.get(EpsgManifestGenerator.NAME)
        return prj

    def __extract_coordinate_system(self, cs: Union[dict, None]) -> \
            Union[CoordinateReferenceSystem.CoordinateSystem, None]:
        c_sys = None
        if cs is not None and len(cs) > 0:
            c_sys = CoordinateReferenceSystem.CoordinateSystem()
            c_sys.authority_code = CoordinateReferenceSystem.CoordinateSystemAuthorityCode()
            c_sys.authority_code.code = cs.get(EpsgManifestGenerator.CODE)
            c_sys.authority_code.authority = self.CODE_SPACE
            c_sys.name = cs.get(EpsgManifestGenerator.NAME)
        return c_sys

    def __extract_usage(self, crs, crs_obj):
        preferred = None
        usages = list()
        for u in crs.get('Usage', list()):
            usage = CoordinateReferenceSystem.Usage()
            usage.name = u.get(EpsgManifestGenerator.NAME)
            usage.authority_code = CoordinateReferenceSystem.UsageAuthorityCode()
            usage.authority_code.code = u.get(EpsgManifestGenerator.CODE)
            usage.authority_code.authority = self.CODE_SPACE
            usage.scope = CoordinateReferenceSystem.Scope()
            usage.scope.authority_code = CoordinateReferenceSystem.ScopeAuthorityCode()
            usage.scope.authority_code.code = u.get('Scope', dict()).get(EpsgManifestGenerator.CODE)
            usage.scope.authority_code.authority = self.CODE_SPACE
            usage.scope.name = u.get('Scope', dict()).get(EpsgManifestGenerator.NAME)
            usage.extent = self.__extract_extent(u.get('Extent'))
            if preferred is None:
                preferred = usage
            usages.append(usage)
        if len(usages) > 0:
            crs_obj.usages = usages
            crs_obj.preferred_usage = CoordinateReferenceSystem.PreferredUsage.from_dict(preferred.to_dict())

    def __extract_extent(self, xt: Union[dict, None]) -> Union[CoordinateReferenceSystem.Extent, None]:
        extent = None
        hrf = xt.get('href', '')
        parts = hrf.split('/')
        if len(parts) > 2:
            extent = CoordinateReferenceSystem.Extent()
            t = parts[-2]
            c = parts[-1]
            ext = GeoRepository.get_item(t, c)
            extent.bounding_box_east_bound_longitude = ext.get('BoundingBoxEastBoundLongitude')
            extent.bounding_box_west_bound_longitude = ext.get('BoundingBoxWestBoundLongitude')
            extent.bounding_box_south_bound_latitude = ext.get('BoundingBoxSouthBoundLatitude')
            extent.bounding_box_north_bound_latitude = ext.get('BoundingBoxNorthBoundLatitude')
            extent.name = ext.get(EpsgManifestGenerator.NAME)
            e_code = ext.get(EpsgManifestGenerator.CODE)
            if e_code is not None:
                extent.authority_code = CoordinateReferenceSystem.ExtentAuthorityCode()
                extent.authority_code.code = e_code
                extent.authority_code.authority = self.CODE_SPACE
        return extent

    def __extract_datum(self, datum_in: Union[dict, None]) -> Union[CoordinateReferenceSystem.Datum, None]:
        datum = CoordinateReferenceSystem.Datum()
        if datum_in is not None:
            datum.authority_code = CoordinateReferenceSystem.DatumAuthorityCode()
            datum.authority_code.code = datum_in[EpsgManifestGenerator.CODE]
            datum.authority_code.authority = self.CODE_SPACE
            datum.name = datum_in.get(EpsgManifestGenerator.NAME)
        return datum

    def __extract_datum_ensemble(self, ensemble_in: Union[dict, None]) -> \
            Union[CoordinateReferenceSystem.DatumEnsemble, None]:
        ensemble = None
        if ensemble_in is not None:
            ensemble = CoordinateReferenceSystem.DatumEnsemble()
            ensemble.name = ensemble_in.get(EpsgManifestGenerator.NAME)
            ac = ensemble_in.get('AuthorityCode')
            if ac is not None:
                ensemble.authority_code = CoordinateReferenceSystem.DatumEnsembleAuthorityCode()
                ensemble.authority_code.code = ac.get('Code')
                ensemble.authority_code.authority = self.CODE_SPACE
        return ensemble

    def __create_lb_pr(self, code: str) -> Union[str, None]:
        pr = None
        info = self.esri.LOOKUP_CRS.get(code)
        if info is not None:
            wkt = info.get('wkt')
            name = info.get('name')
            if wkt is not None and name is not None:
                auth_code = PersistableReference.AuthorityCode(self.CODE_SPACE, code)
                lb = PersistableReference.LateBoundCRS(name, PersistableReference.HorzLateBoundCRSType.LBC, wkt,
                                                       auth_code, self.PR_VERSION)
                pr = json.dumps(lb.to_dict(), sort_keys=True)
        return pr


if __name__ == '__main__':
    EpsgManifestGenerator()
