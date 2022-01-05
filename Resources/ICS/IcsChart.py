import json
import os
import csv
import re
from typing import Tuple
from ManifestGenerator import Constants, ReferenceCatalogs


class IcsChart(object):
    def __init__(self):
        path = os.path.join('Data', 'time_interval_data.json')
        self.intervals = Constants.load_json(path)
        path = os.path.join('Data', 'timeline_data.json')
        self.members = self.__make_dictionary(Constants.load_json(path))
        self.chart = {}
        self.__create_chart()
        self.__write_chart()

    def __write_chart(self):
        path = 'ChronoStratigraphy.csv'
        with open(path, 'w', newline='') as csv_file:
            writer = csv.writer(csv_file, delimiter=',', quotechar='"', quoting=csv.QUOTE_NONNUMERIC)
            header = True
            for mid, value in self.chart.items():
                if header:
                    writer.writerow(value.keys())
                    header = False
                writer.writerow(value.values())

    @staticmethod
    def __make_dictionary(things: list) -> dict:
        result = {}
        for thing in things:
            mid = thing.get('id')
            if mid:
                result[mid] = thing
        return result

    def __create_chart(self):
        ranks = []
        for mid, member in self.members.items():
            interval = self.intervals.get(mid)
            if interval:
                begin = interval['hasBeginning']
                end = interval['hasEnd']
                key = mid.split('/')[-1]
                name = member['name']
                flattened_name = self.__make_flattened_name(mid)
                code = flattened_name.split('.')[-1]
                flat_n_beautiful = self.__camel_case_split(code.replace('-', ''))
                if flat_n_beautiful.replace(' ', '-') == name:
                    flat_n_beautiful = name
                if flat_n_beautiful != name:
                    name = flat_n_beautiful
                hierarchy = self.__fix_hierarchy(member['type'])
                if hierarchy not in ranks:
                    ranks.append(hierarchy)
                fill = member['fill']
                description = 'The {} {} [{}-{}]'.format(name, member['type'].title(), begin, end)
                relationship = ':reference-data--ChronoStratigraphy:{}:'
                parents = [Constants.SRN_NAMESPACE_PREFIX + relationship.format(self.__make_flattened_name(p)) for p in
                           member['broad']]
                children = [self.__make_flattened_name(p) for p in member['narrow']]
                self.chart[key] = {
                    'Name': name,
                    'AliasName_1': code,
                    'AliasNameTypeID_1': 'UniqueIdentifier',
                    'DefinitionOrganisationID_1': 'ICS',
                    'EffectiveDateTime_1': '',
                    'TerminationDateTime_1': '',
                    'ID': '',
                    'InactiveIndicator': '',
                    'Description': description,
                    'Code': flattened_name,
                    'Authority': 'ICS https://stratigraphy.org',
                    'Publication': 'https://github.com/CSIRO-enviro-informatics/interactive-geological-timescale/tree/master/src/assets',
                    'Revision': 'ICS 2017/02',
                    'AgeBegin': begin,
                    'AgeEnd': end,
                    'ChildCodes[]': json.dumps(children, separators=(',', ':')),
                    'Colour': fill,
                    'ExistenceKind': '',
                    'StratigraphicColumnRankUnitTypeID': hierarchy,
                    'ParentIDs[]': json.dumps(parents, separators=(',', ':')),
                    'ResourceCurationStatus': '',
                    'ResourceHomeRegionID': '',
                    'ResourceHostRegionIDs[]': '',
                    'ResourceLifecycleStatus': '',
                    'ResourceSecurityClassification': '',
                    'Source': '',
                    'Action': '',
                    'Comment': '',
                    '(COMPANY: insert comment)': '',
                    'State': ''
                }

    def __make_flattened_name(self, mid: str) -> str:
        parts = []
        go = True
        cid = mid
        while go:
            member = self.members.get(cid)
            if member:
                name = member['id'].split('/')[-1]
                parts.append(name)
                cis = member.get('broad')
            else:
                cis = []
            if len(cis) > 0:
                cid = cis[0]  # take the first
            else:
                go = False
        return '.'.join(reversed(parts))

    @staticmethod
    def __fix_hierarchy(h: str) -> str:
        translate = {
            'eon': 'Eonothem',
            'super-eon': 'Eonothem',
            'era': 'Erathem',
            'period': 'System',
            'epoch': 'Series',
            'sub-epoch': 'Series',
            'epoch sub-epoch': 'Series',
            'age': 'Stage',
            'chron': 'Chronozone'
        }
        return 'Chronostratigraphic.{}'.format(translate.get(h, h))

    @staticmethod
    def __camel_case_split(text):
        words = re.sub(r'((?<=[a-z])[A-Z]|(?<!\A)[A-Z](?=[a-z]))', r' \1', text)
        return words.title()


if __name__ == '__main__':
    IcsChart()
