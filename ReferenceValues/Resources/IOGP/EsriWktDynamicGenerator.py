# The EsriWktDynamicGenerator.py class is used for dynamically generating the WKT for the persistent reference string
# for custom CRS and CT by substitution of OGC WKT GeoRepository output returned by a GeoRepository API.
# It is an independent simple implementation for a subset of methods. This class will be integrated with the
# EpsgManifestGenerator.py class for generating the Esri Wkt for the persistent reference string where there is
# no lookup found for a given CRS or CT code. It's also possible for the user to force the EpsgManifestGenerator
# to dynamically generate Esri WKT for every CRS and CT by adding the "-dynamicWKT" as an argument when
# calling the script. No look up tables will be used, and the Esri WKT will be based on the definitions from the
# GeoRepository API.



import re
import requests
import json
from pyproj import CRS
import pandas as pd
import os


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
    PROJ_DIR        = os.path.abspath(os.path.dirname(__file__))
    UNITS_MAPPER_FILE_PATH            = os.path.join(PROJ_DIR,"Mapping_units_name_ogc_to_esri.csv")
    LAMBERT_CONIC_CONFORMAL_1SP       = 'Lambert Conic Conformal (1SP)'
    TRANSVERSE_MERCATOR               = 'Transverse Mercator'
    MERCATOR_VARIANT_A                = 'Mercator (variant A)'
    LAMBERT_CONIC_CONFORMAL_2SP       = 'Lambert Conic Conformal (2SP)'
    HOTINE_OBLIQUE_MERCATOR_VARIANT_B = 'Hotine Oblique Mercator (variant B)'
    ALBERS_EQUAL_AREA                 = 'Albers Equal Area'
    LAMBERT_CYLINDRICAL_EQUAL_AREA    = 'Lambert Cylindrical Equal Area'
    ANGLE_FROM_RECTIFIED_TO_SKEW_GRID = 'Angle from Rectified to Skew Grid'
    Polar_STEREOGRAPHIC_VARIANT_A     = 'Polar Stereographic (variant A)'
    Polar_STEREOGRAPHIC_VARIANT_B     = 'Polar Stereographic (variant B)'
    MERCATOR_VARIANT_C                = 'Mercator (variant C)'
    LAMBERT_AZIMUTHAL_EQUAL_AREA      = 'Lambert Azimuthal Equal Area'
    American_Polyconic                = 'American Polyconic'

    # The method is used to get the ogc wkt output for the crs or ct code from the passed base url.
    @staticmethod
    def get_wkt_from_url(headers: dict, key: str, url: str, code_value: str):
        crs_url = url + "CoordRefSystem/{}/export/?format=wkt&formatVersion=1".format(code_value)
        ct_url = url + "Transformation/{}/export/?format=wkt&formatVersion=1".format(code_value)
        request_url = ''
        try:
            if key == EsriWktDynamicGenerator.CRS:
                if headers is not None:
                    response = requests.request("GET", crs_url, headers=headers, timeout=30)
                else:
                    response = requests.request("GET", crs_url, headers={'Accept': 'application/json'}, timeout=None)
                request_url = crs_url
            else:
                if headers is not None:
                    response = requests.request("GET", ct_url, headers=headers, timeout=30)
                else:
                    response = requests.request("GET", ct_url, headers={'Accept': 'application/json'}, timeout=None)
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
    def generate_esri_wkt_formatted_output_crs(ogc_wkt_output: str, auth_code: str, token:str, url:str):
        # getting the root name for the ogc wkt output
        root_name = ogc_wkt_output.split(',')[0].split('[')[0]
        if root_name == EsriWktDynamicGenerator.ROOT_PROJ_CRS:
            # Fetching the method name for the Projection CRS
            method_name = ogc_wkt_output.split(EsriWktDynamicGenerator.PROJECTION)[1].split(',')[0]. \
                replace('[', '').replace('"', '')

            esri_wkt_output = EsriWktDynamicGenerator.initialize_crs_and_convert_to_esri(ogc_wkt_output, token, url, auth_code)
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
                                                'Rectified_Skew_Orthomorphic_Center for CODE ' + auth_code.code)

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
                esri_wkt_output = re.sub('Lambert Cylindrical Equal Area','Cylindrical_Equal_Area',
                                            esri_wkt_output, flags=re.IGNORECASE)

            # EPSG method 'Mercator Variant C' is called 'Mercator_Variant_C' in ESRI PE (pyproj calls it "Mercator_(variant_C)")
            # However, ESRI seems to use only "Mercator" in their own definitions, regardless of variant.
            # Petrel fails if the PE naming "Mercator_Variant_C" is used.
            # In addition, pyproj fails to convert the parameters to ESRI naming.
            # Ex "Latitude of 1st standard parallel" shall be "Standard_Parallel_1"
            if method_name == EsriWktDynamicGenerator.MERCATOR_VARIANT_C:
                replacements = {"Mercator_\(variant_C\)": "Mercator",
                                "Latitude of 1st standard parallel": "Standard_Parallel_1",
                                "Latitude of false origin": "Latitude_Of_Origin",
                                "Longitude of false origin": "Central_Meridian",
                                "Easting at false origin": "False_Easting",
                                "Northing at false origin": "False_Northing"}

                # Create the regular expression pattern
                for ogc_name, esri_name in replacements.items():
                    esri_wkt_output = re.sub(ogc_name,esri_name,esri_wkt_output, flags=re.IGNORECASE)


            # EPSG method 'Polar Stereographic (variant A)' is called 'Stereographic_North_Pole' in ESRI PE (pyproj calls it "Polar_Stereographic")
            if method_name == EsriWktDynamicGenerator.Polar_STEREOGRAPHIC_VARIANT_A:
                replacements = {"Polar_Stereographic": "Stereographic_North_Pole",
                                "latitude_of_origin": "Standard_Parallel_1",
                                "central_meridian": "Central_Meridian",
                                "false_easting": "False_Easting",
                                "false_northing": "False_Northing"}

                esri_wkt_output = EsriWktDynamicGenerator.remove_parameter_from_esri_wkt(esri_wkt_output, 'scale_factor')


                # Create the regular expression pattern
                for ogc_name, esri_name in replacements.items():
                    esri_wkt_output = re.sub(ogc_name,esri_name,esri_wkt_output, flags=re.IGNORECASE)

            # Just to ensure correct method if pyproj use something different
            if method_name == EsriWktDynamicGenerator.TRANSVERSE_MERCATOR:
                esri_wkt_output = re.sub(r'PROJECTION\["([^"]+)"','PROJECTION["Transverse_Mercator"',esri_wkt_output)



            # Append the WKT AUTHORITY to ESRI WKT by extracting it from the OGC string:
            if 'AUTHORITY' not in esri_wkt_output:
                esri_wkt_output = EsriWktDynamicGenerator.add_authority_to_CRS_wkt(esri_wkt_output, ogc_wkt_output)
            return esri_wkt_output


        elif ((root_name == 'GEOGCS') or
             (root_name == 'COMPD_CS') or
             (root_name == 'VERT_CS') or
             (root_name == 'WKT is not supported for vertical CRS derived in multiple steps.') or
             (root_name == 'ENGCRS')):

            esri_wkt_output = EsriWktDynamicGenerator.initialize_crs_and_convert_to_esri(ogc_wkt_output, token, url, auth_code)
            return esri_wkt_output

        else:
            print('No WKT generated for:'+auth_code.code)
            return


    @staticmethod
    def initialize_crs_and_convert_to_esri(ogc_wkt_output, token, url, auth_code):
        """
        Method that initialize a CRS object in Pyproj by Well Known Text (WKT)
        and exports the CRS definition in ESRI WKT. If it fails by using the already
        existing WKT_GDAL (WKT1), it will use WKT_2019 (WKT2) instead.
        """
        try:
            converted_crs = CRS.from_wkt(ogc_wkt_output)
            esri_wkt_output = converted_crs.to_wkt(version=EsriWktDynamicGenerator.WKT1_ESRI)
        except:
            crs_url2 = url + f"CoordRefSystem/{auth_code.code}/export/?format=wkt&formatVersion=2"
            crs_wkt2 = requests.request("GET", crs_url2, headers=token, verify=True, timeout=30).text
            converted_crs = CRS.from_wkt(crs_wkt2)
            esri_wkt_output = converted_crs.to_wkt(version=EsriWktDynamicGenerator.WKT1_ESRI)

        esri_wkt_output = EsriWktDynamicGenerator.add_authority_to_CRS_wkt(esri_wkt_output,ogc_wkt_output)
        esri_wkt_output = EsriWktDynamicGenerator.replace_ogc_naming_on_units_in_crs(esri_wkt_output)
        if 'EPSG' not in EsriWktDynamicGenerator.get_authority_from_ogc_wkt(ogc_wkt_output).upper(): # add "original" name (not modified by pyproj) if custom CRS
            esri_wkt_output = EsriWktDynamicGenerator.substitute_names_extracted_from_ogc_wkt(ogc_wkt_output, esri_wkt_output)
        return esri_wkt_output


    @staticmethod
    def extract_names_from_ogc_wkt(ogc_wkt, ogc_wkt_from_repo= None):
        """
        Extracts names from a Well-Known Text (WKT) string representing a Coordinate Reference System (CRS)
        or a Coordinate Transformation (CT).

        Input:
        ------
        ogc_wkt (str): The Well-Known Text (WKT) string representing the CRS or CT.

        Returns:
        --------
        dict: A dictionary containing the extracted values.
            - If the WKT represents a CRS:
                - 'name_proj_crs' (str): The name of the projected CRS.
                - 'name_geogcs' (str): The name of the GEOGCS.
                - 'name_datum' (str): The name of the datum.
            - If the WKT represents a CT:
                - 'name_ct' (str): The name of the coordinate transformation.
                - 'name_geogcs' (str): The name of the GEOGCS.
                - 'name_datum' (str): The name of the datum.

        """
        # Extract last AUTHORITY for each substring (PROJCS,GEOGCS,DATUM etc..)
        auth_projcs = EsriWktDynamicGenerator.get_last_authority(ogc_wkt_from_repo, 'PROJCS')
        auth_geogcs = EsriWktDynamicGenerator.get_last_authority(ogc_wkt_from_repo, 'GEOGCS')
        auth_datum = EsriWktDynamicGenerator.get_last_authority(ogc_wkt_from_repo, 'DATUM')
        auth_tran = EsriWktDynamicGenerator.get_last_authority(ogc_wkt_from_repo, 'GEOGTRAN')

        result = {}
        # Extract name of PROJCS
        name_match = re.search(r'PROJCS\["([^"]+)"', ogc_wkt)
        if name_match and 'EPSG' not in auth_projcs:
            result['name_proj_crs'] = name_match.group(1)

        # Extract name of GEOGCS
        geogcs_match = re.search(r'GEOGCS\["([^"]+)"', ogc_wkt)
        if geogcs_match and 'EPSG' not in auth_geogcs:
            result['name_geogcs'] = geogcs_match.group(1)

        # Extract name of DATUM
        datum_match = re.search(r'DATUM\["([^"]+)"', ogc_wkt)
        if datum_match and 'EPSG' not in auth_datum:
            result['name_datum'] = datum_match.group(1)

        # Extract name of CT
        name_match = re.search(r'GEOGTRAN\["([^"]+)"', ogc_wkt)
        if name_match and 'EPSG' not in auth_tran:
            result['name_ct'] = name_match.group(1)
        return result


    @staticmethod
    def get_last_authority(wkt_string, attribute_name):
        """
        A function that runs through a WKT-wkt_string and extracts the last
        AUTHORITY instance of a GEOGCS, PROJCS or DATUM string.

        Parameters
        ----------
        wkt_string : A WKT string in the WKT_GDAL dialect

        Returns
        -------
        authority_str : The last AUTHORITY instance of a part of WKT (ex: AUTHORITY["EPSG","23031"] )
        """
        if attribute_name not in wkt_string:
            return ''
        indexes = EsriWktDynamicGenerator.find_indices_of_attribute(wkt_string, attribute_name)
        idx_start, idx_stop = indexes[0]
        wkt_string =  wkt_string[idx_start:idx_stop]
        n_authority = wkt_string.count('AUTHORITY')
        authority_str = ""
        pattern = re.compile("AUTHORITY.*?\]")
        matches = re.findall(pattern, wkt_string)
        authority_str = matches[n_authority-1]

        return authority_str


    @staticmethod
    def substitute_names_extracted_from_ogc_wkt(ogc_wkt_output, esri_wkt_output):
        """
        Method that extracts name for CRS and datum from WKT and replaces the
        Pyproj naming with the naming from OGC. This method is only used for WKT
        that contains custom definitions to preserve the original naming.

        Ex:
        Original name: 'ST_ITRF2008(2013.8)_D1300002'
        pyproj name: D_ST_ITRF2008_2013_8_D1300002 (adding "D_" and removes parentheses)
        """
        pyproj_naming = EsriWktDynamicGenerator.extract_names_from_ogc_wkt(esri_wkt_output, ogc_wkt_from_repo= ogc_wkt_output)
        ogc_naming = EsriWktDynamicGenerator.extract_names_from_ogc_wkt(ogc_wkt_output, ogc_wkt_from_repo= ogc_wkt_output)
        if pyproj_naming and ogc_naming:
            for key in pyproj_naming:
                esri_wkt_output = esri_wkt_output.replace(pyproj_naming[key], ogc_naming[key])

        return esri_wkt_output



    @staticmethod
    def add_authority_to_CRS_wkt(esri_wkt_output, ogc_wkt_output):
        """
        Method that extracts authority from CRS object and adds it in end of
        the CRS ESRI WKT string.
        """
        auth = EsriWktDynamicGenerator.get_authority_from_ogc_wkt(ogc_wkt_output)
        if EsriWktDynamicGenerator.AUTHORITY in auth:
            esri_wkt_output = ','.join([esri_wkt_output[:-1], auth])
        return esri_wkt_output


    @staticmethod
    def get_authority_from_ogc_wkt(ogc_wkt_output):
        """
        Method that extracts authority from the end of a OGC WKT string.
        """
        authority = ','.join(ogc_wkt_output.split(',')[-2:]).split(',')
        authority = authority[0] +',' + authority[1].replace('"', '')
        return authority


    @staticmethod
    def remove_parameter_from_esri_wkt(wkt_string, param_to_remove):
        """
        A function that removes a specified parameter from an ESRI WKT string.
        Ex: "scale_factor"
        """
        pattern = rf"PARAMETER\[\"{param_to_remove}\",\s*([\d.-]+)\s*\],"
        wkt_string = re.sub(pattern, "", wkt_string, flags=re.IGNORECASE)
        return wkt_string


    @staticmethod
    def replace_ogc_naming_on_units_in_crs(esri_wkt_output):
        """
        Some of the units don't get converted to ESRI dialect by Pyproj.
        This function substitutes the OGC naming with ESRI based on a mapping
        CSV file that is created based on the EPSG database and ESRI Projection Engine.
        """
        df_mapper = pd.read_csv(EsriWktDynamicGenerator.UNITS_MAPPER_FILE_PATH)
        for _, name in df_mapper.iterrows():
            pattern = r'\b' + re.escape(name[1]) + r'\b'
            esri_wkt_output = re.sub(pattern, name[2], esri_wkt_output, flags=re.IGNORECASE)
        return esri_wkt_output

    @staticmethod
    def generate_esri_wkt_formatted_output_ct(ogc_wkt_output: str,code_value: str, token:str, url:str):
        """
        The main method for converting the transformation WKT from OGC to ESRI format.
        """
        esri_wkt_output = EsriWktDynamicGenerator.OGC_WKT_to_ESRI_WKT_trans(ogc_wkt_output,['AXIS','AUTHORITY'], token, url,code_value)
        esri_wkt_output = esri_wkt_output.replace(' ', '_')
        esri_wkt_output = esri_wkt_output.replace('/', '')
        esri_wkt_output = esri_wkt_output.replace('(', '')
        esri_wkt_output = esri_wkt_output.replace(')', '')
        esri_wkt_output = EsriWktDynamicGenerator.remove_quotationMarks_from_numbers_in_wkt(esri_wkt_output)
        ## -- Mapping transformation methods name from OGC to ESRI
        esri_wkt_output = re.sub('Geocentric_translations_geog2D_domain', 'Geocentric_Translation', esri_wkt_output, flags=re.IGNORECASE)
        esri_wkt_output = re.sub('Position_Vector_transformation_geog2D_domain', 'Position_Vector', esri_wkt_output, flags=re.IGNORECASE)
        esri_wkt_output = re.sub('Coordinate_Frame_rotation_geog2D_domain', 'Coordinate_Frame', esri_wkt_output, flags=re.IGNORECASE)
        esri_wkt_output = re.sub('Molodensky-Badekas_CF_geog2D_domain', 'Molodensky_Badekas', esri_wkt_output, flags=re.IGNORECASE)
        esri_wkt_output = re.sub('Geographic2D_offsets', 'Geographic_2D_Offset', esri_wkt_output, flags=re.IGNORECASE)
        esri_wkt_output = re.sub('Longitude_rotation', 'Longitude_Rotation', esri_wkt_output, flags=re.IGNORECASE)
        esri_wkt_output = re.sub('-Axis', '_Axis', esri_wkt_output, flags=re.IGNORECASE)
        esri_wkt_output = re.sub('translation', 'Translation', esri_wkt_output, flags=re.IGNORECASE)
        esri_wkt_output = re.sub('rotation', 'Rotation', esri_wkt_output, flags=re.IGNORECASE)
        esri_wkt_output = re.sub('difference', 'Difference', esri_wkt_output, flags=re.IGNORECASE)
        esri_wkt_output = re.sub('Ordinate_1_of_evaluation_point', 'X_Coordinate_of_Rotation_Origin', esri_wkt_output, flags=re.IGNORECASE)
        esri_wkt_output = re.sub('Ordinate_2_of_evaluation_point', 'Y_Coordinate_of_Rotation_Origin', esri_wkt_output, flags=re.IGNORECASE)
        esri_wkt_output = re.sub('Ordinate_3_of_evaluation_point', 'Z_Coordinate_of_Rotation_Origin', esri_wkt_output, flags=re.IGNORECASE)
        ## -- If custom definition add original name of CT extracted from the OGC WKT
        if 'EPSG' not in EsriWktDynamicGenerator.get_authority_from_ogc_wkt(ogc_wkt_output).upper(): # add "original" name (not modified by pyproj) if custom CRS
            esri_wkt_output = EsriWktDynamicGenerator.substitute_names_extracted_from_ogc_wkt(ogc_wkt_output, esri_wkt_output)
        return esri_wkt_output


    @staticmethod
    def strip_WKT_GDAL_to_ESRI_wkt(wkt_string, attributes_to_remove):
        """
        A function that runs through a WKT-wkt_string and removes the parts
        defined in the list "attributes_to_remove". To convert fra WKT_GDAL to
        WKT1_ESRI word_to_remove could be ["AXIS","AUTHORITY"]

        Parameters
        ----------
        wkt_string : A full WKT string for transformation on the WKT_GDAL dialect (WKT Version 1 in EGR)
        attributes_to_remove : List if words to remove from input WKT string. Ex: ["AXIS","AUTHORITY"]

        Returns
        -------
        wkt_string : A stripped down WKT string that contains only the attribute that the ESRI dialect shall contain
        """
        AUTHORITY_COUNT = 0
        n_authority = wkt_string.count('AUTHORITY')
        for word in attributes_to_remove:
            while word in wkt_string:
                pattern = re.compile(f"{word}.*?\]")
                match = re.search(pattern, wkt_string)
                ## -- If a match is found, get the start and end index of the match
                if match:
                    start_index = match.start() - 1
                    end_index = match.end()
                    if word == 'AUTHORITY':
                        AUTHORITY_COUNT +=1
                    if AUTHORITY_COUNT == n_authority: # prevents removing the last AUTHORITY since it contains EPSG code for crs_from
                        break
                    wkt_string = wkt_string[:start_index] + wkt_string[end_index:]
        return wkt_string

    @staticmethod
    def find_indices_of_attribute(trans_ogc_wkt_str, attribute_name):
        """
        Function that loops through the input string and finds the
        start index and end index of a defined attribute in the WKT-string. Ex: "GEOGCS"
        The function keeps track of the nested brackets to ensure that it finds
        the correct "]]" that closes the defined attribute. This function finds all indices for every occurency of attribute_name

        Parameters
        ----------
        trans_ogc_wkt_str : The transformation WKT-string in the OGC dialect
        attribute_name : The attribute to find the indexes for (ex:"GEOGCS")

        Returns
        -------
        indices = A list of tuples containing start and stop index for every occurency of attribute name
        """
        indices = []
        start_index = trans_ogc_wkt_str.find(f"{attribute_name}[")
        while start_index != -1:
            stack = [] # list for keeping track of the nested brackets
            for i, char in enumerate(trans_ogc_wkt_str[start_index:]):
                if char == "[":
                    stack.append(char)
                elif char == "]":
                    stack.pop()
                    if not stack:
                        end_index = start_index + i + 1
                        indices.append((start_index, end_index))
                        break
            start_index = trans_ogc_wkt_str.find(f"{attribute_name}[", end_index)
        return indices



    @staticmethod
    def extract_operation_accuracy(ogc_wkt_2019):
        """
        Method that takes in WKT2_2019 and extracts the operation accuracy attribute
        """
        start = ogc_wkt_2019.find("OPERATIONACCURACY[")
        end = ogc_wkt_2019.find("]", start) + 1
        return ogc_wkt_2019[start:end]

    @staticmethod
    def extract_crscode_from_transWKT(trans_WKT_ogc):
        """
        Function that extracts EPSG code from the two CRSs that are
        included in the transformation string. Returns a tuple. (ex:('4202', '4326'))
        """
        if not "ENGCRS" in trans_WKT_ogc:
            indices = EsriWktDynamicGenerator.find_indices_of_attribute(trans_WKT_ogc, 'GEOGCS')
            epsg_codes = []
            for i in range(len(indices)):
                geo_str = trans_WKT_ogc[indices[i][0]:indices[i][1]]
                idx = geo_str.rindex('AUTHORITY[')
                epsg_codes.append(re.findall('[0-9]+', geo_str[idx:-1])[0])
            return tuple(epsg_codes)
        else:
            return EsriWktDynamicGenerator.extract_crscode_from_engineering_transWKT(trans_WKT_ogc)


    @staticmethod
    def extract_crscode_from_engineering_transWKT(trans_WKT_ogc):
        """
        For engineering CRS only.
        Function that extracts authority code from the two CRSs that are
        included in the transformation string. Returns a tuple. (ex: ('4202', '4326'))
        """
        epsg_codes = []
        for attribute in ['ENGCRS', 'PROJCS']:
            indices = EsriWktDynamicGenerator.find_indices_of_attribute(trans_WKT_ogc, attribute)
            for start, end in indices:
                geo_str = trans_WKT_ogc[start:end]
                idx = geo_str.rindex('AUTHORITY[')
                epsg_code = re.findall('[0-9]+', geo_str[idx:-1])[0]
                epsg_codes.append(epsg_code)

        return tuple(epsg_codes)


    @staticmethod
    def add_operation_accuracy(esri_wkt_str, accuracy):
        return re.sub(r'(AUTHORITY\[.*?\])', r'{},\1'.format(accuracy), esri_wkt_str)

    @staticmethod
    def OGC_WKT_to_ESRI_WKT_trans(trans_WKT_ogc, words_to_remove,token, url,code_value):
        """
        Method that through others methods is converting a OGC WKT string to ESRI WKT (transformation WKT)

        Parameters
        ----------
        trans_WKT_ogc   : A full WKT string for transformation on the WKT_GDAL dialect (WKT Version 1 in EGR)
        words_to_remove : List if words to remove from input WKT string (["AXIS","AUTHORITY"])

        Returns
        -------
        ESRI_WKT_trans : A stripped down WKT string that contains only the attribute that the ESRI dialect shall contain
        """
        ## -- Extract EPSG codes for the CRS_from and CRS_to
        epsg_code_first, epsg_code_second = EsriWktDynamicGenerator.extract_crscode_from_transWKT(trans_WKT_ogc)
        ## -- Remove attributes that don't exists in ESRI_WKT
        modified_ogc_wkt = EsriWktDynamicGenerator.strip_WKT_GDAL_to_ESRI_wkt(trans_WKT_ogc, words_to_remove)
        ## -- Create ESRI_WKT by substituting OGC names with ESRI aliases
        try: ## add try/except for CRS that does not exist in PROJ (eg. ST_TAREF11_T3000023)
            indices = EsriWktDynamicGenerator.find_indices_of_attribute(modified_ogc_wkt, 'GEOGCS')
            first_GEOGCS_wkt  = CRS.from_epsg(epsg_code_first).to_wkt(version='WKT1_ESRI')  # create CRS object and extract WKT
            second_GEOGCS_wkt = CRS.from_epsg(epsg_code_second).to_wkt(version='WKT1_ESRI') # create CRS object and extract WKT
            ESRI_WKT_trans = modified_ogc_wkt.replace(modified_ogc_wkt[indices[0][0]:indices[0][1]],first_GEOGCS_wkt)\
                                            .replace(modified_ogc_wkt[indices[1][0]:indices[1][1]],second_GEOGCS_wkt)
        except:
            ESRI_WKT_trans = modified_ogc_wkt
        ## -- Extract OPERATIONACCURACY from the transformation WKT Version 2 and add to ESRI_WKT
        ct_url2 = url + "Transformation/{}/export/?format=wkt&formatVersion=2".format(code_value)
        response2 = requests.request("GET", ct_url2,headers=token, verify=True, timeout=30)
        operationAccuracy = EsriWktDynamicGenerator.extract_operation_accuracy(response2.text)
        ESRI_WKT_trans = EsriWktDynamicGenerator.add_operation_accuracy(ESRI_WKT_trans, operationAccuracy)

        ## -- Extract ESRI alias for the transformation and substitute OGC name with ESRI name
        try:
            ct_url_alias = url + "Transformation/{}/alias/".format(code_value)
            response_alias = requests.request("GET", ct_url_alias, headers=token, verify=True, timeout=30)
            esri_alias = [dict for dict in json.loads(response_alias.text) if dict['NamingSystem']['Name'] == 'ESRI'][0]['Alias']
            start = ESRI_WKT_trans.find("GEOGTRAN[") + len('GEOGTRAN[')
            end = ESRI_WKT_trans.find(",", start)
            org_name = ESRI_WKT_trans[start:end]
            ESRI_WKT_trans = ESRI_WKT_trans.replace(org_name,f'"{esri_alias}"')
        except:
            print("ESRI alias for this transformation does not exist, or extraction from repository failed. The name given in the original WKT is used.")
            pass


        return ESRI_WKT_trans


    @staticmethod
    def remove_quotationMarks_from_numbers_in_wkt(trans_wkt):
        """
        Method for removing quotation marks from numbers in WKT if found.
        Ex: AUTHORITY["EPSG","4230"]  --> AUTHORITY["EPSG",4230]
        """
        pattern_replace = '"(-?\\d+(?:\\.\\d+)?)\\b"'
        trans_wkt = re.sub(pattern_replace, lambda match: match.group(1).replace('"', ''), trans_wkt)
        return trans_wkt

    @staticmethod
    def get_esri_for_crs(token:str, key: str, url: str, auth_code):
        ogc_wkt_crs_output = EsriWktDynamicGenerator.get_wkt_from_url(token, key, url, auth_code.code)
        if ogc_wkt_crs_output is not None:
            return EsriWktDynamicGenerator.generate_esri_wkt_formatted_output_crs(ogc_wkt_crs_output,auth_code,token, url)
        else:
            Logger.log_error_or_warning("No Coordinate Reference System can be found for code:" + auth_code.code)
            return None

    @staticmethod
    def get_esri_for_ct(token:str, key: str, url: str, code_value: str):
        ogc_wkt_ct_output = EsriWktDynamicGenerator.get_wkt_from_url(token, key, url, code_value)
        if ogc_wkt_ct_output is not None:
            return EsriWktDynamicGenerator.generate_esri_wkt_formatted_output_ct(ogc_wkt_ct_output,code_value,token,url)
        else:
            Logger.log_error_or_warning("No Coordinate Transformation can be found for code:" + code_value)
            return None


if __name__ == '__main__':
    EsriWktDynamicGenerator()
