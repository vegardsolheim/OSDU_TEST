# The EsriWktDynamicGenerator.py class is used for dynamically generating the WKT for the persistent reference string
# for custom CRS and CT by substitution of OGC WKT GeoRepository output returned by a GeoRepository API.
# It is an independent simple implementation for a subset of methods. This class will be integrated with the
# EpsgManifestGenerator.py class for generating the Esri Wkt for the persistent reference string where there is
# no lookup found for a given CRS or CT code.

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
    ROOT_PROJ_CRS   = 'PROJCS'
    ROOT_GEOGCS_CRS = 'GEOGCS'
    PROJECTION      = 'PROJECTION'
    PARAMETER       = 'PARAMETER'
    AUTHORITY       = 'AUTHORITY'
    WKT1_ESRI       = 'WKT1_ESRI'
    LAMBERT_CONIC_CONFORMAL_1SP       = 'Lambert Conic Conformal (1SP)'
    TRANSVERSE_MERCATOR               = 'Transverse Mercator'
    MERCATOR_VARIANT_A                = 'Mercator (variant A)'
    LAMBERT_CONIC_CONFORMAL_2SP       = 'Lambert Conic Conformal (2SP)'
    HOTINE_OBLIQUE_MERCATOR_VARIANT_B = 'Hotine Oblique Mercator (variant B)'
    ALBERS_EQUAL_AREA                 = 'Albers Equal Area'
    LAMBERT_CYLINDRICAL_EQUAL_AREA    = 'Lambert Cylindrical Equal Area'
    ANGLE_FROM_RECTIFIED_TO_SKEW_GRID = 'Angle from Rectified to Skew Grid'

    # The method is used to get the ogc wkt output for the crs or ct code from the passed base url.
    @staticmethod
    def get_wkt_from_url(token: str, key: str, url: str, code_value: str):
        crs_url = url + "CoordRefSystem/{}/export/?format=wkt&formatVersion=1".format(
            code_value)
        ct_url = url + "Transformation/{}/export/?format=wkt&formatVersion=1".format(
            code_value)
        request_url = ''
        try:
            if key == EsriWktDynamicGenerator.CRS:
                if not token is None:
                    response = requests.request("GET", crs_url, headers=token, verify=True,
                                                timeout=30)
                else:
                    response = requests.request("GET", crs_url, verify=False, headers={'Accept': 'application/json'}, 
                                                timeout=None)
                request_url = crs_url
            else:
                if not token is None:
                    response = requests.request("GET", ct_url,headers=token, verify=True,
                            timeout=30)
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

    #  The method is used for checking the accepted projection methods and doing the wkt string conversion from
    # ogc to esri format for crs code.
    @staticmethod
    def generate_esri_wkt_formatted_output_crs(ogc_wkt_output: str,code_value: str):
        # getting the root name for the ogc wkt output
        root_name = ogc_wkt_output.split(',')[0].split('[')[0]
        if root_name == EsriWktDynamicGenerator.ROOT_PROJ_CRS:
            # Fetching the method name for the Projection CRS
            method_name = ogc_wkt_output.split(EsriWktDynamicGenerator.PROJECTION)[1].split(',')[0]. \
                replace('[', '').replace('"', '')
            # Checking if the projection method name is valid for esri wkt generation
            if (not ((EsriWktDynamicGenerator.LAMBERT_CONIC_CONFORMAL_1SP in ogc_wkt_output) or
                     (EsriWktDynamicGenerator.TRANSVERSE_MERCATOR in ogc_wkt_output) or
                     (EsriWktDynamicGenerator.MERCATOR_VARIANT_A in ogc_wkt_output) or
                     (EsriWktDynamicGenerator.LAMBERT_CONIC_CONFORMAL_2SP in ogc_wkt_output) or
                     (EsriWktDynamicGenerator.HOTINE_OBLIQUE_MERCATOR_VARIANT_B in ogc_wkt_output) or
                     (EsriWktDynamicGenerator.ALBERS_EQUAL_AREA in ogc_wkt_output) or
                     (EsriWktDynamicGenerator.LAMBERT_CYLINDRICAL_EQUAL_AREA in ogc_wkt_output)) and                          
                    root_name == EsriWktDynamicGenerator.ROOT_PROJ_CRS):
                Logger.log_error_or_warning(
                    'No WKT generated: Projection method not supported: ' + method_name)
                return
            else:
                converted_crs = CRS.from_wkt(ogc_wkt_output)
                esri_wkt_output = converted_crs.to_wkt(version=EsriWktDynamicGenerator.WKT1_ESRI)

                # EPSG method 'Hotine Oblique Mercator (Variant B)' has 7 parameters. However, the ESRI method
                # "Hotine_Oblique_Mercator_Azimuth_Center" which is mapped by pyproj only has 6. These methods are
                # equivalent if the parameter "angle from rectified to skew grid" ("XY_Plane_Rotation" in ESRI) is
                # equal to the "azimuth of initial line" ("Azimuth" in ESRI). If not, then ESRI method
                # 'Rectified_Skew_Orthomorphic_Center' should be used, which has these 7 parameters. The following
                # block of code changes the method name and inserts the missing (7th) parameter.

                if method_name == EsriWktDynamicGenerator.HOTINE_OBLIQUE_MERCATOR_VARIANT_B:
                    esri_wkt_output = re.sub('Hotine_Oblique_Mercator_Azimuth_Center',
                                             'Rectified_Skew_Orthomorphic_Center',
                                             esri_wkt_output, flags=re.IGNORECASE)
                    check_xy_rotation_param = 0
                    ogc_parameters = ogc_wkt_output.split(EsriWktDynamicGenerator.PARAMETER)
                    for parameter in ogc_parameters:
                        if EsriWktDynamicGenerator.ANGLE_FROM_RECTIFIED_TO_SKEW_GRID in parameter:
                            check_xy_rotation_param += 1
                            xy_plain_rotation_parameter = parameter.split(',')[1]
                            esri_wkt_output = esri_wkt_output.split(EsriWktDynamicGenerator.PARAMETER)
                            esri_wkt_output.insert(-3, '["XY_Plane_Rotation",{}], '.format(xy_plain_rotation_parameter))
                            esri_wkt_output = EsriWktDynamicGenerator.PARAMETER.join(esri_wkt_output)
                    if check_xy_rotation_param == 1:
                        Logger.log_error_or_warning('Successfull change method '
                                                    'Hotine_Oblique_Mercator_Azimuth_Center to '
                                                    'Rectified_Skew_Orthomorphic_Center')
                    else:
                        Logger.log_error_or_warning('Something went wrong changing method '
                                                    'Hotine_Oblique_Mercator_Azimuth_Center to '
                                                    'Rectified_Skew_Orthomorphic_Center for CODE ' + code_value)

                # EPSG method 'Lambert_Conformal_Conic (1SP)' has 5 parameters.
                # It gets translated by pyproj to 'Lambert_Conformal_Conic' which has 6 (or 7 overloaded) parameters in
                # ESRI, with a repeated parameter 'Standard_Parallel_1'.
                # This works in the Esri projection engine (pe.dll) but not in Apache SIS used in OSDU.
                # Therefore, in SIS and ESRI we should use the method 'Lambert_Conformal_Conic_1SP' which has the
                # 5 EPSG parameters.The following code changes the projection method name and removes the superfluous
                # parameter 'Standard_Parallel_1'

                if method_name == EsriWktDynamicGenerator.LAMBERT_CONIC_CONFORMAL_1SP:
                    esri_wkt_output = re.sub('Lambert_Conformal_Conic', 'Lambert_Conformal_Conic_1SP',
                                             esri_wkt_output, flags=re.IGNORECASE)
                    esri_wkt_output_split_by_parameter = esri_wkt_output.split(EsriWktDynamicGenerator.PARAMETER)
                    esri_wkt_output_array = []
                    for split_value in esri_wkt_output_split_by_parameter:
                        if not 'Standard_Parallel_1' in split_value:
                            esri_wkt_output_array.append(split_value)
                    # Put the string back together with the field removed
                    esri_wkt_output_parameter_removed = EsriWktDynamicGenerator.PARAMETER.join(esri_wkt_output_array)
                    # But... if the parameter was the last in the list then too much got removed and we need to
                    # put that back.This relies on '],' after the PARAMETER (without a space before the comma).
                    if 'Standard_Parallel_1' in split_value:
                        esri_wkt_output_parameter_removed += '],'.join(split_value.split('],')[1:])
                    esri_wkt_output = esri_wkt_output_parameter_removed

                # EPSG method 'Lambert Cylindrical Equal Area' is called 'Cylindrical_Equal_Area' in ESRI:
                if method_name == EsriWktDynamicGenerator.LAMBERT_CYLINDRICAL_EQUAL_AREA:
                    esri_wkt_output = re.sub('Cylindrical_Equal_Area', 'Lambert Cylindrical Equal Area',
                                             esri_wkt_output, flags=re.IGNORECASE)

                # Append the WKT AUTHORITY to ESRI WKT by extracting it from the OGC string:
                authority_value = ','.join(ogc_wkt_output.split(',')[-2:])
                if EsriWktDynamicGenerator.AUTHORITY in authority_value: esri_wkt_output = ','.join(
                    [esri_wkt_output[:-1], authority_value])
                return esri_wkt_output

        else:
            print('No WKT generated: Not a projected CRS:'+code_value)
            return                                                   

    # The method is used for doing the wkt string conversion from ogc to esri format for ct code.
    @staticmethod
    def generate_esri_wkt_formatted_output_ct(ogc_wkt_output: str,code_value: str):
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
        esri_wkt_output = re.sub('Geographic2D_offsets', 'Geographic_2D_Offset', esri_wkt_output, flags=re.IGNORECASE)
        return esri_wkt_output

    @staticmethod
    def get_esri_for_crs(token:str, key: str, url: str, code_value: str):                          
        ogc_wkt_crs_output = EsriWktDynamicGenerator.get_wkt_from_url(token, key, url, code_value) 
        if ogc_wkt_crs_output is not None:
            return EsriWktDynamicGenerator.generate_esri_wkt_formatted_output_crs(ogc_wkt_crs_output,code_value)
        else:
            Logger.log_error_or_warning("No Coordinate Reference System can be found for code:" + code_value)
            return None

    @staticmethod
    def get_esri_for_ct(token:str, key: str, url: str, code_value: str):
        ogc_wkt_ct_output = EsriWktDynamicGenerator.get_wkt_from_url(token, key, url, code_value)
        if ogc_wkt_ct_output is not None:
            return EsriWktDynamicGenerator.generate_esri_wkt_formatted_output_ct(ogc_wkt_ct_output,code_value)
        else:
            Logger.log_error_or_warning("No Coordinate Transformation can be found for code:" + code_value)
            return None


if __name__ == '__main__':
    EsriWktDynamicGenerator()
