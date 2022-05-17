# The EsriWktDynamicGenerator.py class is used for dynamically generating the WKT for the persistent reference string
# for Shell custom CRS and CT for OSDU by substitution of OGC WKT GeoRepository output.
# It is an independent simple implementation for a subset of methods.This class will be integrated with the
# EpsgManifestGenerator.py class for generating the Esri Wkt for the persistent reference string where there is
# no lookup found for the CRS and CT codes.

import re
import requests
import json
from pyproj import CRS


class Logger(object):
    ERRORS = list()

    def __init__(self):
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


class EsriWktDynamicGenerator(object):
    CRS = 'crs'
    ROOT_CRS = 'PROJCS'
    AUTHORITY = 'AUTHORITY'
    WKT1_ESRI = 'WKT1_ESRI'
    LAMBERT_CONIC_CONFORMAL_1SP = 'Lambert Conic Conformal (1SP)'
    TRANSVERSE_MERCATOR = 'Transverse Mercator'
    MERCATOR_VARIANT_A = 'Mercator (variant A)'
    LAMBERT_CONIC_CONFORMAL_2SP = 'Lambert Conic Conformal (2SP)'
    HOTLINE_OBLIQUE_MERCATOR_VARIANT_B = 'Hotine Oblique Mercator (variant B)'
    ALBERS_EQUAL_AREA = 'Albers Equal Area'

    # The method is used to get the ogc wkt output for the crs or ct code from the passed base url.
    @staticmethod
    def get_wkt_from_url(key: str, url: str, code_value: str):
        crs_url = url + "CoordRefSystem/{}/export/?format=wkt&formatVersion=1".format(
            code_value)
        ct_url = url + "Transformation/{}/export/?format=wkt&formatVersion=1".format(
            code_value)
        request_url = ''
        try:
            if key == EsriWktDynamicGenerator.CRS:
                response = requests.request("GET", crs_url, verify=False, headers={'Accept': 'application/json'},
                                            timeout=None)
                request_url = crs_url
            else:
                response = requests.request("GET", ct_url, verify=False, headers={'Accept': 'application/json'},
                                            timeout=None)
                request_url = ct_url
            if response.status_code in range(200, 300):
                return response.text

            return None
        except requests.exceptions.RequestException as err:
            Logger.error_abort('Error on request {}: {}.'.format(request_url, str(err)))
        except json.decoder.JSONDecodeError as err:
            Logger.error_abort('Error decoding JSON {}: {}.'.format(request_url, str(err)))

    # The method is used for checking the accepted projection methods and doing the wkt string conversion from
    # ogc to esri format for crs code.
    @staticmethod
    def generate_esri_wkt_formatted_output_crs(ogc_wkt_output: str):
        method_name = ogc_wkt_output.split(',')[24].split('"')[1]
        root_name = ogc_wkt_output.split(',')[0].split('[')[0]
        if (not ((EsriWktDynamicGenerator.LAMBERT_CONIC_CONFORMAL_1SP in ogc_wkt_output) or
                 (EsriWktDynamicGenerator.TRANSVERSE_MERCATOR in ogc_wkt_output) or
                 (EsriWktDynamicGenerator.MERCATOR_VARIANT_A in ogc_wkt_output) or
                 (EsriWktDynamicGenerator.LAMBERT_CONIC_CONFORMAL_2SP in ogc_wkt_output) or
                 (EsriWktDynamicGenerator.HOTLINE_OBLIQUE_MERCATOR_VARIANT_B in ogc_wkt_output) or
                 (EsriWktDynamicGenerator.ALBERS_EQUAL_AREA in ogc_wkt_output)) and root_name ==
                EsriWktDynamicGenerator.ROOT_CRS):
            Logger.log_error_or_warning(
                'Not a valid Projection Method !!! ' + method_name)
            return

        else:
            converted_crs = CRS.from_wkt(ogc_wkt_output)
            esri_wkt_output = converted_crs.to_wkt(version=EsriWktDynamicGenerator.WKT1_ESRI)
            if method_name == EsriWktDynamicGenerator.HOTLINE_OBLIQUE_MERCATOR_VARIANT_B:
                esri_wkt_output = re.sub('Hotine_Oblique_Mercator_Azimuth_Center', 'Rectified_Skew_Orthomorphic_Center',
                                         esri_wkt_output, flags=re.IGNORECASE)
                xy_plain_rotation_parameter = ogc_wkt_output.split(',')[39].split('"')[1]
                if xy_plain_rotation_parameter == 'Angle from Rectified to Skew Grid':
                    xy_plain_rotation_parameter = '"XY_Plane_Rotation"'
                    xy_plain_rotation = ogc_wkt_output.split(',')[40].split('"')[0]
                    modified_xy_plain_rotation = xy_plain_rotation_parameter + ',' + xy_plain_rotation
                    final_xy_plain_rotation = 'PARAMETER[' + modified_xy_plain_rotation + ']]'
                    esri_wkt_output = ','.join([esri_wkt_output[:-1], final_xy_plain_rotation])

            if method_name == EsriWktDynamicGenerator.LAMBERT_CONIC_CONFORMAL_1SP:
                esri_wkt_output = re.sub('Lambert_Conformal_Conic', 'Lambert_Conformal_Conic_1SP',
                                         esri_wkt_output, flags=re.IGNORECASE)
                esri_wkt_output = esri_wkt_output.replace('PARAMETER["Standard_Parallel_1",28.5000000000003],', '')

            authority_value = ','.join(ogc_wkt_output.split(',')[-2:])
            if EsriWktDynamicGenerator.AUTHORITY in authority_value: esri_wkt_output = ','.join(
                [esri_wkt_output[:-1], authority_value])
            print('final esri_wkt_output value after applying conversion', esri_wkt_output)
            return esri_wkt_output

    # The method is used for doing the wkt string conversion from ogc to esri format for ct code.
    @staticmethod
    def generate_esri_wkt_formatted_output_ct(ogc_wkt_output: str):
        print('original ogc_wkt_output' + ogc_wkt_output)
        esri_wkt_output = ogc_wkt_output
        esri_wkt_output = esri_wkt_output.replace(' ', '_')
        esri_wkt_output = esri_wkt_output.replace('/', '')
        esri_wkt_output = esri_wkt_output.replace('(', '')
        esri_wkt_output = esri_wkt_output.replace(')', '')
        esri_wkt_output = re.sub('Geocentric_translations_geog2D_domain', 'Geocentric_Translation', esri_wkt_output,
                                 flags=re.IGNORECASE)
        esri_wkt_output = re.sub('Position_Vector_transformation_geog2D_domain', 'Position_Vector', esri_wkt_output,
                                 flags=re.IGNORECASE)
        esri_wkt_output = re.sub('Coordinate_Frame_rotation_geog2D_domain', 'Coordinate_Frame', esri_wkt_output,
                                 flags=re.IGNORECASE)
        esri_wkt_output = re.sub('-Axis', '_Axis', esri_wkt_output, flags=re.IGNORECASE)

        authority_value = ','.join(esri_wkt_output.split(',')[-2:])
        if EsriWktDynamicGenerator.AUTHORITY in authority_value: esri_wkt_output = ','.join(
            [esri_wkt_output[:-1], authority_value])
        print('final esri_wkt_output value after applying conversion', esri_wkt_output)
        return esri_wkt_output

    @staticmethod
    def get_esri_for_crs(key: str, url: str, code_value: str):
        ogc_wkt_crs_output = EsriWktDynamicGenerator.get_wkt_from_url(key, url, code_value)
        if ogc_wkt_crs_output is not None:
            return EsriWktDynamicGenerator.generate_esri_wkt_formatted_output_crs(ogc_wkt_crs_output)
        else:
            Logger.log_error_or_warning("No Coordinate Reference System can be found for code:" + code_value)
            return None

    @staticmethod
    def get_esri_for_ct(key: str, url: str, code_value: str):
        ogc_wkt_ct_output = EsriWktDynamicGenerator.get_wkt_from_url(key, url, code_value)
        if ogc_wkt_ct_output is not None:
            return EsriWktDynamicGenerator.generate_esri_wkt_formatted_output_ct(ogc_wkt_ct_output)
        else:
            Logger.log_error_or_warning("No Coordinate Transformation System can be found for code:" + code_value)
            return None


if __name__ == '__main__':
    EsriWktDynamicGenerator()