from typing import Union
from CostUnitsOfMeasure import Utility, CostUnitSpreadsheet


class ABCD(object):
    def __init__(self, unit: dict):
        self.__a = unit.get('CoefficientA', 0.0)
        self.__b = unit.get('CoefficientB')
        self.__c = unit.get('CoefficientC')
        self.__d = unit.get('CoefficientD', 0.0)

    def is_ok(self) -> bool:
        return self.__a is not None and self.b is not None and self.__c is not None and self.__d is not None

    @property
    def a(self) -> float:
        return self.__a

    @property
    def b(self) -> float:
        return self.__b

    @property
    def c(self) -> float:
        return self.__c

    @property
    def d(self) -> float:
        return self.__d


class Converter(object):
    __ID_PREFIX = '{{NAMESPACE}}:reference-data--UnitQuantity:'

    def __init__(self):
        self.__units = Utility.load_manifest(f'{CostUnitSpreadsheet.COST_UNITS}.json')
        self.__last_error = ''

    def convert(self, from_code: str, to_code: str, value: Union[float, None]) -> Union[float, None]:
        if value is None:
            self.__last_error = 'Error: value is None'
            return None
        self.__last_error = ''
        from_u = self.__units.get(from_code)
        to_u = self.__units.get(to_code)
        if from_u and to_u:
            from_uq = from_u.get('UnitQuantityID')
            to_uq = to_u.get('UnitQuantityID')
            if from_uq and to_uq and from_uq == to_uq:
                f_abcd = ABCD(from_u)
                t_abcd = ABCD(to_u)
                if f_abcd.is_ok() and t_abcd.is_ok():
                    a = f_abcd.a * t_abcd.c - f_abcd.c * t_abcd.a
                    b = f_abcd.b * t_abcd.c - f_abcd.d * t_abcd.a
                    c = f_abcd.c * t_abcd.b - f_abcd.a * t_abcd.d
                    d = f_abcd.d * t_abcd.b - f_abcd.b * t_abcd.d
                    return (a + b * value) / (c + d * value)
                else:
                    parts = []
                    if not f_abcd.is_ok():
                        parts.append(f'source unit coefficient error "{from_code}"')
                    if not t_abcd.is_ok():
                        parts.append(f'target unit coefficient error "{from_code}"')
                    txt = ', '.join(parts)
                    self.__last_error = f'Error: {txt}'
            else:
                s_uq = from_uq.replace(self.__ID_PREFIX, '')
                t_uq = to_uq.replace(self.__ID_PREFIX, '')
                self.__last_error = f'Error: UnitQuantityID does not match source "{s_uq}" versus target "{t_uq}"'
        else:
            parts = []
            if from_u is None:
                parts.append(f'invalid source unit code "{from_code}"')
            if to_u is None:
                parts.append(f'invalid target unit code "{to_u}"')
            txt = ', '.join(parts)
            self.__last_error = f'Error: {txt}'
        return None

    @property
    def last_error(self) -> str:
        return self.__last_error


class AllToAllTester(object):
    def __init__(self):
        result = []
        header = []
        first = True
        cnv = Converter()
        self.__units = Utility.load_manifest(f'{CostUnitSpreadsheet.COST_UNITS}.json')
        for source_code in self.__units.keys():
            for target_code in self.__units.keys():
                value = 123.4
                parts = [source_code, target_code, str(value)]
                value = cnv.convert(source_code, target_code, value)
                parts.extend([cnv.last_error, str(value)])
                value = cnv.convert(target_code, source_code, value)
                parts.extend([cnv.last_error, str(value)])
                if first:
                    header = ['Source Unit Code', 'Target Unit Code', 'Start Value',
                              'Forward Error', 'Forward Converted Value',
                              'Backward Error', 'Backward Converted Value']
                    result.append('|'.join(header))
                    first = False
                result.append('|'.join(parts))
        for item in result:
            print(item)


if __name__ == '__main__':
    AllToAllTester()
