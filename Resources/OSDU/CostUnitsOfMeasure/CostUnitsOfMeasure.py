import json


class UnitQuantity(object):
    __HEADERS = ['Name', 'AliasName_1', 'AliasNameTypeID_1', 'DefinitionOrganisationID_1', 'EffectiveDateTime_1', 'TerminationDateTime_1', 'ID', 'InactiveIndicator', 'Description', 'Code', 'Authority', 'Publication', 'Revision', 'BaseForConversion', 'MemberUnits[]', 'ParentUnitQuantity', 'PersistableReference', 'UnitDimension', 'Action', 'Comment', '(COMPANY: insert comment)', 'State']

    def __init__(self, items: list):
        self.__uq = {self.__HEADERS[i]: value for i, value in enumerate(items)}

    def as_dict(self) -> dict:
        return self.__uq

    def __str__(self):
        parts = [self.__uq.get(key, '') for key in self.__HEADERS]
        return '|'.join(parts)

    @staticmethod
    def headers():
        return '|'.join(UnitQuantity.__HEADERS)
        

class UnitQuantityGenerator(object):
    def __init__(self):
        currencies = ['', 'ARS', 'AUD', 'BRL', 'CAD', 'DKK', 'EUR', 'GBP', 'NOK', 'RUB', 'USD']
        c_names = ['', 'Argentine Peso', 'Australian Dollar', 'Brazilian Real', 'Canadian Dollar', 'Danish Krone', 'Euro', 'Pound Sterling', 'Norwegian Krone', 'Russian Ruble', 'US Dollar']
        base_quantities =   ['cost', 'alternate cost', 'large cost', 'cost per volume', 'cost per standard volume', '(cost per volume) per time', 'cost per energy', 'cost per time', 'cost per length', 'cost per power', 'cost per mass']
        dimensions =        ['cost', 'cost',           'cost',       'cost/L3',         'cost/L3',                  'cost/L3T',                   'costT2/L2M',      'cost/T',        'cost/L',          'costT3/L2M',     'cost/M' ]
        parent_quantities = ['cost', 'cost',           'cost',       'cost/L3',         'cost/L3.cost per volume',  'cost/L3T',                   'costT2/L2M',      'cost/T',        'cost/L',          'costT3/L2M',     'cost/M' ]
        base_units =        ['{cur}', '{cur}', '{cur}', '{cur}/m3', '{cur}/Sm3', '{cur}/(m3.s)', '{cur}/J', '{cur}/s', '{cur}/m', '{cur}/W', '{cur}/s', '{cur}/kg']
        aliases =           ['Cost', 'Alternate Cost', 'Large Cost', 'Volumetric Cost', 'Cost per Standard Volume', 'Volumetric Cost per Time', 'Energy Cost', 'Cost per Time', 'Cost per Length', 'Power Cost',  'Cost per Mass']
        uqs = []
        for currency in currencies:
            cib = '{' + currency + '}'
            for i, bq in enumerate(base_quantities):
                name = bq.replace('cost', f'cost in {currency}') if currency else bq
                bq = f'{currency} {bq}' if currency else bq
                d = dimensions[i].replace("cost", cib) if currency else dimensions[i]
                pq = parent_quantities[i]   # .replace('cost', cib) if currency else parent_quantities[i]
                bu = base_units[i].replace('cur', currency) if currency else 'none'
                ac = bq if bq == pq else f'{pq}.{bq}'
                pro = {'ancestry': ac, 'type': 'UM'}
                pr = json.dumps(pro, separators=(',', ':'))
                alias = aliases[i].replace('Cost', f'Cost in {currency}') if currency else aliases[i]
                description = alias.replace(currency, f'{c_names[i]} ({currency})') if currency else alias
                parts = [name, alias, 'DisplayName', 'OSDU', '', '', bq, '', description, bq, '', '', '', bu, bu, pq, pr, d]
                uqs.append(UnitQuantity(parts))
        print(UnitQuantity.headers())
        for uq in uqs:
            print(uq)


if __name__ == '__main__':
    UnitQuantityGenerator()
