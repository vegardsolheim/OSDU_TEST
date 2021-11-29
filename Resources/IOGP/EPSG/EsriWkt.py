import json
import os


class EsriWkt(object):
    LOOKUP_CRS = None
    LOOKUP_TRF = None

    def __init__(self):
        if self.LOOKUP_CRS is None:
            self.__load()

    def look_up_crs(self, code: str) -> dict:
        return self.LOOKUP_CRS.get(code, dict())

    def look_up_trf(self, code: str) -> dict:
        return self.LOOKUP_TRF.get(code, dict())

    def __load(self):
        wkt_resources = os.path.join(os.path.dirname(__file__), 'WKT_LookUp')
        lut_array = [{},{}]
        fns_set = [['geogcs.json', 'projcs.json', 'vertcs.json'], ['geogtran.json']]
        for i, fns in enumerate(fns_set):
            for fn in fns:
                path = os.path.join(wkt_resources, fn)
                with open(path, "r") as text_file:
                    j_obj = json.load(text_file)
                for k, v in j_obj.items():
                    lut_array[i][k] = v
        self.LOOKUP_CRS = lut_array[0]
        self.LOOKUP_TRF = lut_array[1]

