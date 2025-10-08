"""
Module for mapping a 10 parameter Molodensky-Badekas transformation to a 7 parameter Helmert transformation.

EPSG transformations that are using the 9636 method (Molodensky-Badekas (CF geog2D domain)) :
-----------------------------------------------------------------------------------------------
    - [1066, 1076, 1077, 1078, 1079, 1095, 1096, 1769, 1770, 1771, 1772, 1795, 4067, 4068, 4829, 4831, 5189, 5191, 5483, 5484, 7697, 8435, 8438, 9898, 9937, 15730, 15731, 15732, 15733, 15734, 15735, 15736, 15737, 15740, 61003]

EPSG transformations that are using the 1063 method (Molodensky-Badekas (Molodensky-Badekas (PV geog2D domain))) :
-----------------------------------------------------------------------------------------------
    - [6889, 7806]


"""
import re
from typing import Dict
from pyproj import CRS, Transformer


class EsriWktParser:
    """
    Parent class for paring a ESRI WKT string
    """
    def __init__(self, input_wkt):
        self.wkt = input_wkt
        self.entity_type = self.wkt.split("[")[0]

    def extract_geogtran_method(self):
        """Extract CT method from ESRI WKT"""
        ct_method = self.wkt.split('METHOD')[1].split(',')[0].replace('[', '').replace('"', '').replace(']','')
        return ct_method

    def extract_datum_from_esri_wkt(self):
        """Extract datum from ESRI WKT"""
        datum = self.wkt.split('DATUM')[1].split(',')[0].replace('[', '').replace('"', '').replace(']','')
        return datum

    def extract_entity_name_from_esri_wkt(self):
        pattern = rf'{self.entity_type}\["(.*?)",' # self.entity_type could be GEOGCS, GEOGTRAN, PROJCS etc
        match = re.search(pattern, self.wkt)
        parameter_name = match.group(1) if match else None
        return parameter_name

    def extract_unit_from_esri_wkt(self,wkt):
        """
        Extract unit from WKT.
        Should take in one entity like wkt for one GEOGCS at a time
        """
        pattern = r'UNIT\["(.*?)",'
        match = re.search(pattern, wkt)
        parameter_name = match.group(1) if match else None
        return parameter_name

    def extract_datum_code_from_pyproj_obj(self):
        """Extract the datum code from a pyproj CRS object"""
        crs_obj = CRS.from_wkt(self.wkt)
        return crs_obj.datum.to_json_dict()['id']['code']

    def extract_datum_code_from_datum_name(self):
        """Extract the datum code from datum Name"""
        datum = self.extract_datum_from_esri_wkt()
        pattern = r'D\d+'
        match = re.search(pattern, datum)
        datum_code = match.group()[1::] if match else None
        return datum_code

    def extract_primem_from_esri_wkt(self):
        """Extract prime meridian from ESRI WKT"""
        datum = self.wkt.split('PRIMEM')[1].split(',')[0].replace('[', '').replace('"', '').replace(']','')
        return datum

    def extract_authority_and_code_from_esri_wkt(self):
        auth = self.wkt.split('AUTHORITY')[1].split(',')[0].replace('[', '').replace('"', '').replace(']','')
        code = self.wkt.split('AUTHORITY')[1].split(',')[1].replace('[', '').replace('"', '').replace(']','')
        return auth, code

    def get_all_transformation_parameters(self) -> Dict[str, float]:
        """Extracts all parameters, both name and value, from esri WKT and stores them in a dict"""
        parameters = {}  # Initialize an empty dictionary to store extracted parameters
        param_indices = self.find_indices_of_attribute("PARAMETER", self.wkt)
        for start, end in param_indices:
            substring = self.wkt[start:end]  # Extract the substring based on indices
            para_name = EsriWktParser.extract_parameter_name(substring)
            param_value = EsriWktParser.extract_value_of_param_from_wkt(self.wkt, para_name)
            if 'Dataset' not in para_name:
                parameters[para_name] = float(param_value)  # Store the parameter in the dictionary as key-value pair
            else:
                para_name_dataset, _, param_value = para_name.partition('_')
                para_name_dataset += '_'
                parameters[para_name_dataset] = f'"{para_name}"'
        return parameters

    def find_indices_of_attribute(self, attribute_name, wkt_stripped=None):
        """
        Function that loops through the input string and finds the
        start index and end index of a defined attribute in the WKT-string. Ex: "GEOGCS"
        The function keeps track of the nested brackets to ensure that it finds
        the correct "]]" that closes the defined attribute. This function finds all indices for every occurency of attribute_name

        Parameters
        ----------
        trans_ogc_wkt_str : The transformation WKT-string in the OGC dialect
        attribute_name : The attribute to find the indexes for (ex:"GEOGCS")
        wkt_stripped : The input string to search within (optional, defaults to None)

        Returns
        -------
        indices = A list of tuples containing start and stop index for every occurency of attribute name
        """
        if wkt_stripped is None:
            wkt_stripped = self.wkt

        indices = []
        start_index = wkt_stripped.find(f"{attribute_name}[")
        while start_index != -1:
            stack = [] # list for keeping track of the nested brackets
            for i, char in enumerate(wkt_stripped[start_index:]):
                if char == "[":
                    stack.append(char)
                elif char == "]":
                    stack.pop()
                    if not stack:
                        end_index = start_index + i + 1
                        indices.append((start_index, end_index))
                        break
            start_index = wkt_stripped.find(f"{attribute_name}[", end_index)
        return indices

    @staticmethod
    def extract_value_of_param_from_wkt(wkt_string, param):
        """
        Method that extracts the value of the
        specified paramater from WKT. Ex: "Latitude_Of_Origin"
        """
        match = re.search(rf'PARAMETER\["{param}",([^]]+)', wkt_string)
        return match.group(1) if match is not None else None

    @staticmethod
    def extract_parameter_name(wkt):
        """Extract name of parameter"""
        pattern = r'PARAMETER\["(.*?)",(-?[\d\.]+(?:[Ee][-+]?\d+)?)\]'
        match = re.search(pattern, wkt)
        return match.group(1) if match is not None else None



class GEOGTRANparser(EsriWktParser):
    """
    Sub class
    """

    def __init__(self, input_wkt):
        super().__init__(input_wkt)

    def extract_geogcs_names_from_tran_wkt(self):
        indices = self.find_indices_of_attribute("GEOGCS")
        pattern = r'GEOGCS\["(.*?)",'
        geogcs_names = []
        for start,end in indices:
            match = re.search(pattern, self.wkt[start:end])
            geogcs_name = match.group(1) if match else None
            geogcs_names.append(geogcs_name)
        return geogcs_names

    def extract_operation_accuracy(self):
        """Extracts the value of "OPERATIONACCURACY" from ESRI WKT"""
        start = self.wkt.find("OPERATIONACCURACY[")
        end = self.wkt.find("]", start) + 1
        oper_acc = self.wkt[start:end]
        match = re.search(r"(\d+(?:\.\d+)?)",oper_acc)
        return match.group(0) if match is not None else None

    def get_esri_pe_parts_from_geogtran_wkt(self):
        """
        Extract code, geogtran_name , geogcs_names,
        geogtran_method, accuracy, parameters from WKT
        """
        self.auth, self.code = self.extract_authority_and_code_from_esri_wkt()
        self.ct_name = self.extract_entity_name_from_esri_wkt()
        self.geogcs_names = self.extract_geogcs_names_from_tran_wkt()
        self.ct_method = self.extract_geogtran_method()
        self.accuracy = self.extract_operation_accuracy()
        self.param = self.get_all_transformation_parameters()

        return self.auth, self.code, self.ct_name, self.geogcs_names, self.ct_method, self.accuracy, self.param


def get_ndecimals_for_each_param(value: float) -> int:
    """Get the number of decimal places in a float value"""
    str_value = f"{value}".rstrip("0")
    if "." in str_value:
        return len(str_value.split(".")[1])
    return 0


def mbadekas_10_param_to_helmert_7_param(ct_params: Dict[str, float],
                                           ct_method_code:int) -> Dict[str, float]:
    """
    Converts Molodensky-Badekas transformation parameters to Helmert parameters.

    Parameters:
    -----------
    ct_params: dict. Dict containing the 10 parameters of the Molodensky Badekas transformation.
    ct_method_code: int. The EPSG code for the transformation method.
                    Example codes:
                        - 9636: Molodensky-Badekas (CF geog2D domain)
                        - 1063: Molodensky-Badekas (PV geog2D domain)

    Returns:
    --------
    Dict[str, float]: A dictionary containing the modified \
                      7 Helmert transformation parameters.
    """

    # Extract transformation parameters from the dictionary
    x_translation = ct_params['X_Axis_Translation']
    y_translation = ct_params['Y_Axis_Translation']
    z_translation = ct_params['Z_Axis_Translation']
    x_rotation = ct_params['X_Axis_Rotation']
    y_rotation = ct_params['Y_Axis_Rotation']
    z_rotation = ct_params['Z_Axis_Rotation']
    scale_diff = ct_params['Scale_Difference']
    x_rotation_origin = ct_params['X_Coordinate_of_Rotation_Origin']
    y_rotation_origin = ct_params['Y_Coordinate_of_Rotation_Origin']
    z_rotation_origin = ct_params['Z_Coordinate_of_Rotation_Origin']

    # Build up pipeline to transform rotation origin
    pipeline = (
        "+proj=pipeline "
        "+step +proj=helmert +x=0 +y=0 +z=0 "
        "+rx={} +ry={} +rz={} +s={} "
        "+convention=coordinate_frame "
    ).format(x_rotation, y_rotation, z_rotation, scale_diff)

    # Transform using pyproj Transformer
    transformer = Transformer.from_pipeline(pipeline)
    x, y, z = transformer.transform(x_rotation_origin, y_rotation_origin, z_rotation_origin)

    # Compute new transformation parameters
    x = x_translation - x + x_rotation_origin
    y = y_translation - y + y_rotation_origin
    z = z_translation - z + z_rotation_origin


    # Flip the sign of the rotation parameters if method code is "Position Vector"
    if ct_method_code == 1063:
        x_rotation, y_rotation, z_rotation = -x_rotation, -y_rotation, -z_rotation

    # Determine the number of decimals for each parameter
    n_dec = {key: get_ndecimals_for_each_param(value) for key, value in ct_params.items()}

    # Build up the dictionary with the modified transformation parameters
    ct_params_moly_mod = {
        'X_Axis_Translation': round(x, n_dec['X_Axis_Translation']),
        'Y_Axis_Translation': round(y, n_dec['Y_Axis_Translation']),
        'Z_Axis_Translation': round(z, n_dec['Z_Axis_Translation']),
        'X_Axis_Rotation': round(x_rotation, n_dec['X_Axis_Rotation']),
        'Y_Axis_Rotation': round(y_rotation, n_dec['Y_Axis_Rotation']),
        'Z_Axis_Rotation': round(z_rotation, n_dec['Z_Axis_Rotation']),
        'Scale_Difference': round(scale_diff, n_dec['Scale_Difference']),
    }
    return ct_params_moly_mod


def convert_mbadekas_to_helmert_wkt(esri_wkt: str, ct_method_code: int) -> str:
    """
    Updates the ESRI WKT string with new transformation parameters,
    removing the rotation origin parameters.

    Parameters:
    -----------
    esri_wkt: str. The ESRI WKT string containing the Molodensky-Badekas transformation parameters.
    ct_method_code: int. The EPSG code for the transformation method.
                    Example codes:
                        - 9636: Molodensky-Badekas (CF geog2D domain)
                        - 1063: Molodensky-Badekas (PV geog2D domain)

    Returns:
    --------
    str: The updated ESRI WKT string with modified transformation parameters.
    """
    # Get all the transformation parameters from the current ESRI WKT
    ct_params = GEOGTRANparser(esri_wkt).get_all_transformation_parameters()
    # Convert the 10-parameter Molodensky transformation to 7-parameter Helmert transformation
    new_params = mbadekas_10_param_to_helmert_7_param(ct_params, ct_method_code)

    # Define the parameters to be removed (rotation origin parameters)
    params_to_remove = [
        "X_Coordinate_of_Rotation_Origin",
        "Y_Coordinate_of_Rotation_Origin",
        "Z_Coordinate_of_Rotation_Origin"
    ]

    # Replace METHOD name based on the method code
    if ct_method_code == 9636:
        esri_wkt = re.sub(r'METHOD\["[^"]+"\]', 'METHOD["Coordinate_Frame"]', esri_wkt)
    elif ct_method_code == 1063:
        esri_wkt = re.sub(r'METHOD\["[^"]+"\]', 'METHOD["Position_Vector"]', esri_wkt)


    # Remove the rotation origin parameters from the WKT
    for param in params_to_remove:
        esri_wkt = re.sub(r'PARAMETER\["{}",[^\]]+\],?'.format(re.escape(param)), '', esri_wkt)

    # Replace existing transformation parameters with new values
    for param, value in new_params.items():
        param_escaped = re.escape(param)  # Escape special characters
        value_str = str(value)  # Convert value to a string safely
        esri_wkt = re.sub(
            rf'PARAMETER\["{param_escaped}",[^]]+\]',  # Match the entire parameter
            f'PARAMETER["{param}",{value_str}]',  # Replace with the new value
            esri_wkt
        )

    return esri_wkt


if __name__=="__main__":
    wkt_1096 = "GEOGTRAN[\"La_Canoa_To_WGS_1984_2\",GEOGCS[\"GCS_La_Canoa\",DATUM[\"D_La_Canoa\",SPHEROID[\"International_1924\",6378388.0,297.0]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],GEOGCS[\"GCS_WGS_1984\",DATUM[\"D_WGS_1984\",SPHEROID[\"WGS_1984\",6378137.0,298.257223563]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],METHOD[\"Molodensky_Badekas\"],PARAMETER[\"X_Axis_Translation\",-270.933],PARAMETER[\"Y_Axis_Translation\",115.599],PARAMETER[\"Z_Axis_Translation\",-360.226],PARAMETER[\"X_Axis_Rotation\",-5.266],PARAMETER[\"Y_Axis_Rotation\",-1.238],PARAMETER[\"Z_Axis_Rotation\",2.381],PARAMETER[\"Scale_Difference\",-5.109],PARAMETER[\"X_Coordinate_of_Rotation_Origin\",2464351.59],PARAMETER[\"Y_Coordinate_of_Rotation_Origin\",-5783466.61],PARAMETER[\"Z_Coordinate_of_Rotation_Origin\",974809.81],OPERATIONACCURACY[15.0],AUTHORITY[\"EPSG\",1096]]"
    test_Wkt = convert_mbadekas_to_helmert_wkt(wkt_1096, 9636)
    print(test_Wkt)