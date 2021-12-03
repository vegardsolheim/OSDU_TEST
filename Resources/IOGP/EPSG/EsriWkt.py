import json
import os


class EsriWkt(object):
    LOOKUP_CRS = None
    LOOKUP_TRF = None
    WKT = 'wkt'

    def __init__(self):
        if self.LOOKUP_CRS is None:
            self.__load()

    def look_up_crs(self, code: str) -> dict:
        return self.LOOKUP_CRS.get(code, dict())

    def look_up_trf(self, code: str) -> dict:
        return self.LOOKUP_TRF.get(code, dict())

    def __load(self, old_version=False):
        wkt_resources = os.path.join(os.path.dirname(__file__), 'WKT_LookUp')
        lut_array = [{},{}]
        if old_version:
            fns_set = [['geogcs.json', 'projcs.json', 'vertcs.json'], ['geogtran.json']]
        else:
            fns_set = [['gcs_pdf_10.9.json', 'pcs_pdf_10.9.json', 'vertcs.json'], ['gtf_pdf_10.9.json']]
        for i, fns in enumerate(fns_set):
            for fn in fns:
                path = os.path.join(wkt_resources, fn)
                with open(path, "r") as text_file:
                    j_obj = json.load(text_file)
                if isinstance(j_obj, dict):
                    for k, v in j_obj.items():
                        if k in lut_array[i]:
                            exit(k)
                        lut_array[i][k] = v
                elif isinstance(j_obj, list):
                    for v in j_obj:
                        k = v.get('code')
                        if k in lut_array[i]:
                            exit(k)
                        lut_array[i][k] = v
        self.LOOKUP_CRS = lut_array[0]
        self.LOOKUP_TRF = lut_array[1]

