from OsduSchemaComposer import Constants, Utility
import os
import copy
from typing import Union, Tuple


class Experiment(object):
    LOOK_INTO = ['master-data', 'work-product-component']
    SIMPLE_TYPES = ['string', 'integer', 'number', 'boolean']
    REPORT = ''

    def __init__(self):
        self.schema = dict()
        to_scan = list()
        files = Utility.find_files(['SelfContainedSchemas'])
        for file in files:
            parent = os.path.basename(os.path.dirname(file))
            if parent in self.LOOK_INTO:
                to_scan.append(file)
        for file in sorted(to_scan):
            self.__process_one(file)
            #  print('Done with ' + file)

    def __process_one(self, path: str):
        self.schema = Utility.load_json(path)
        report = list()
        keys = list()
        kind = self.schema.get(Constants.X_SCHEMA_SOURCE, '-')
        schema = self.schema.get(Constants.PROPERTIES)
        self.__recursive_dict(keys, schema, None, report)
        for record in report:
            r = record.split(' ')[0]
            skip = r.startswith('meta[]') or \
                   r.startswith('legal') or \
                   r.startswith('acl') or \
                   r.startswith('ancestry.parents[]') or \
                   '.features[]' in r or \
                   r.endswith('[]')
            if not skip and '[]' in r:
                nesting = record.count('[]')
                print('{}\t{}\t{}'.format(kind, '\t'.join(record.split(' ')), nesting))

    def __recursive_dict(self, keys: list, schema: dict, parent_schema: Union[dict, list, None], report: list):
        for k, v in schema.items():
            if k.startswith('x-osdu-'):
                continue
            nks, ck = self.__make_cumulative_key(keys, k, parent_schema)
            if isinstance(v, dict):
                self.__recursive_dict(nks, v, schema, report)
            elif isinstance(v, list):
                self.__recursive_list(nks, v, schema, report)
            else:
                is_prp, p_type = self.__is_this_a_property(schema)
                if is_prp and k == Constants.TYPE and (p_type in self.SIMPLE_TYPES or p_type == Constants.TYPE):
                    r = self.__visitor(nks[:-1], schema, p_type)
                    report.append(r)
                if k == Constants.D_REF:
                    fragment = self.__get_fragment(v)
                    self.__recursive_dict(nks, fragment, schema, report)

    def __recursive_list(self, keys: list, schema: list, parent_schema: Union[dict, list, None], report: list):
        for v in schema:
            if isinstance(v, dict):
                self.__recursive_dict(keys, v, parent_schema, report)
            elif isinstance(v, list):
                self.__recursive_list(keys, v, parent_schema, report)

    def __get_fragment(self, key: str) -> dict:
        key = key.replace('#/definitions/', '')
        f = self.schema.get('definitions', dict()).get(key, dict())
        return f

    def __visitor(self, keys: list, schema: dict, p_type: str) -> str:
        k = '.'.join(keys)
        return '{} ({})'.format(k, p_type)

    @staticmethod
    def __make_cumulative_key(keys: list, key: str, parent_schema: Union[dict, list, None]) -> Tuple[list, str]:
        if len(keys) == 0:
            return [key], key
        parent_type = Experiment.__get_parent_type(parent_schema)
        if key == Constants.PROPERTIES and (
                parent_type == Constants.OBJECT or parent_type.startswith('#/definitions/')):
            return keys, '.'.join(keys)
        elif key == Constants.ITEMS:
            nk = keys.copy()
            nk[-1] = nk[-1] + '[]'
            return nk, '.'.join(nk)
        elif key == Constants.D_REF or \
                key == Constants.ALL_OF or key == Constants.ONE_OF or \
                key == Constants.PROPERTIES:
            nk = keys.copy()
            return nk, '.'.join(nk)
        else:
            nk = keys.copy()
            nk.append(key)
            return nk, '.'.join(nk)

    @staticmethod
    def __get_parent_type(parent_schema: Union[dict, list, None]) -> str:
        if isinstance(parent_schema, dict) and Constants.TYPE in parent_schema:
            return parent_schema[Constants.TYPE]
        return ''

    @staticmethod
    def __is_this_a_property(parent_schema: Union[dict, list, None]) -> Tuple[bool, str]:
        if isinstance(parent_schema, dict) and Constants.TYPE in parent_schema:
            return True, parent_schema[Constants.TYPE]
        elif isinstance(parent_schema, dict) and Constants.D_REF in parent_schema:
            return True, parent_schema[Constants.D_REF]
        return False, ''

    @staticmethod
    def __is_this_a_dollar_ref(parent_schema: Union[dict, list, None]) -> Tuple[bool, str]:
        if isinstance(parent_schema, dict) and Constants.D_REF in parent_schema:
            return True, parent_schema[Constants.D_REF]
        return False, ''


if __name__ == '__main__':
    Experiment()
