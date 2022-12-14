import json
import urllib
from typing import Union
from CostUnitsOfMeasure import Utility, CostUnitSpreadsheet


class ABCD(object):
    def __init__(self, unit: dict):
        self.__a = unit.get('CoefficientA')
        self.__b = unit.get('CoefficientB')
        self.__c = unit.get('CoefficientC')
        self.__d = unit.get('CoefficientD')

    @classmethod
    def from_pr(cls, pr: str):
        unit = {}
        essence = json.loads(pr)
        if isinstance(essence, dict):
            if abcd := essence.get('abcd'):
                unit['CoefficientA'] = abcd['a']
                unit['CoefficientB'] = abcd['b']
                unit['CoefficientC'] = abcd['c']
                unit['CoefficientD'] = abcd['d']
        return cls(unit)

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

    def convert_pr(self, from_pr: str, to_pr: str, value: Union[float, None]) -> Union[float, None]:
        if value is None:
            self.__last_error = 'Error: value is None'
            return None
        self.__last_error = ''
        src_essence = json.loads(from_pr)
        trg_essence = json.loads(to_pr)
        src_uq = src_essence.get('baseMeasurement', {}).get('ancestry')
        trg_uq = trg_essence.get('baseMeasurement', {}).get('ancestry')
        if src_uq and trg_uq and src_uq == trg_uq:
            f_abcd = ABCD.from_pr(from_pr)
            t_abcd = ABCD.from_pr(to_pr)
            if f_abcd.is_ok() and t_abcd.is_ok():
                a = f_abcd.a * t_abcd.c - f_abcd.c * t_abcd.a
                b = f_abcd.b * t_abcd.c - f_abcd.d * t_abcd.a
                c = f_abcd.c * t_abcd.b - f_abcd.a * t_abcd.d
                d = f_abcd.d * t_abcd.b - f_abcd.b * t_abcd.d
                return (a + b * value) / (c + d * value)
            else:
                parts = []
                if not f_abcd.is_ok():
                    parts.append(f'source unit coefficient error "{from_pr}"')
                if not t_abcd.is_ok():
                    parts.append(f'target unit coefficient error "{to_pr}"')
                txt = ', '.join(parts)
                self.__last_error = f'Error: {txt}'
        else:
            self.__last_error = f'Error: UnitQuantityID does not match source "{src_uq}" versus target "{trg_uq}"'
        return None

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


class UnitQuantityCatalog(object):
    def __init__(self):
        self.__uqs = Utility.load_manifest(f'{CostUnitSpreadsheet.COST_QTY_S}.json')
        self.__units = Utility.load_manifest(f'{CostUnitSpreadsheet.COST_UNITS}.json')

    def check_unit_uq(self, unit_code: str) -> bool:
        if unit := self.__units.get(unit_code):
            if uq_id := unit.get('UnitQuantityID'):
                code = urllib.parse.unquote(uq_id[43:-1])
                if uq := self.__uqs.get(code):
                    return unit_code in uq.get('MemberUnits', [])
        return False

    def base_for_conversion(self, unit_code: str) -> Union[str, None]:
        if unit := self.__units.get(unit_code):
            if uq_id := unit.get('UnitQuantityID'):
                code = urllib.parse.unquote(uq_id[43:-1])
                if uq := self.__uqs.get(code):
                    return uq.get('BaseForConversion')
        return None

    def is_unit_quantity_hierarchy_ok(self, code: str) -> bool:
        if unit := self.__units.get(code):
            if uq_id := unit.get('UnitQuantityID'):
                uq_code = urllib.parse.unquote(uq_id[43:-1])
                if uq := self.__uqs.get(uq_code):
                    if p_uq := uq.get('ParentUnitQuantity'):
                        return True if p_uq == uq_code else self.is_unit_quantity_hierarchy_ok(p_uq)
        elif uq := self.__uqs.get(code):
            if p_uq := uq.get('ParentUnitQuantity'):
                return True if p_uq == code else self.is_unit_quantity_hierarchy_ok(p_uq)
        return False


class AllToAllTester(object):
    def __init__(self, print_log: bool):
        result = []
        first = True
        cnv = Converter()
        uq_catalog = UnitQuantityCatalog()
        self.__units = Utility.load_manifest(f'{CostUnitSpreadsheet.COST_UNITS}.json')
        o_value = 123.4
        for source_code in self.__units.keys():
            assert uq_catalog.check_unit_uq(source_code), \
                'Unit is not associated with a valid UnitQuantity or not in the MemberUnits'
            assert uq_catalog.is_unit_quantity_hierarchy_ok(source_code), \
                'Broken UnitQuantity hierarchy'
            for target_code in self.__units.keys():
                parts = [source_code, target_code, str(o_value)]
                source_pr = self.__units[source_code]['PersistableReference']
                target_pr = self.__units[target_code]['PersistableReference']
                value_u = cnv.convert(source_code, target_code, o_value)
                value_p = cnv.convert_pr(source_pr, target_pr, o_value)
                assert (self.__almost_equal(value_p, value_u))
                parts.extend([cnv.last_error, str(value_u)])
                value_u = cnv.convert(target_code, source_code, value_u)
                value_p = cnv.convert_pr(target_pr, source_pr, value_p)
                assert (self.__almost_equal(value_p, value_u))
                parts.extend([cnv.last_error, str(value_u)])
                if value_u is not None:
                    assert self.__almost_equal(o_value, value_u), 'Unit conversion (via object) failed'
                if value_p is not None:
                    assert self.__almost_equal(o_value, value_p), 'Unit conversion (via PersistableReference) failed'
                if first:
                    header = ['Source Unit Code', 'Target Unit Code', 'Start Value',
                              'Forward Error', 'Forward Converted Value',
                              'Backward Error', 'Backward Converted Value']
                    result.append('|'.join(header))
                    first = False
                result.append('|'.join(parts))
                bfc = uq_catalog.base_for_conversion(source_code)
                value_u = cnv.convert(source_code, bfc, 1.0)
                b_c = self.__units[source_code]['CoefficientB'] / self.__units[source_code]['CoefficientC']
                assert self.__almost_equal(value_u, b_c), 'Unit conversion inconsistency with BaseForConversion'
        if print_log:
            for item in result:
                print(item)

    @staticmethod
    def __almost_equal(x: Union[float, int, None], y: Union[float, int, None], epsilon=1.0e-10) -> bool:
        if isinstance(x, (float, int)) and isinstance(y, (float, int)):
            rel_diff = abs(x - y) / (1.0 + 0.5 * (abs(x) + abs(y)))
            return rel_diff == 0 if epsilon == 0 else rel_diff < epsilon
        elif x is None and y is None:
            return True
        return False


if __name__ == '__main__':
    AllToAllTester(False)
