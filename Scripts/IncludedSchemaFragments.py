import os
from typing import Union
from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.EntityDependencies import EntityDependencies


class IncludedSchemaFragments(object):
    DEFAULT_FRAGMENTS = ['AbstractCommonResources',
                         'AbstractDataset', 'AbstractFile', 'AbstractFileCollection', 'AbstractFacility',
                         'AbstractMaster', 'AbstractProject', 'AbstractReferenceType', 'AbstractWorkProductComponent',
                         'AbstractWPCActivity', 'AbstractWPCGroupType']
    ACR = DEFAULT_FRAGMENTS[0]
    DEFAULT_USAGE = {Constants.ABSTRACT: [],
                     Constants.DATASET_DATA_GROUP_TYPE: [ACR, *DEFAULT_FRAGMENTS[1:4]],
                     Constants.MASTER_DATA_GROUP_TYPE: [ACR, *DEFAULT_FRAGMENTS[4:7]],
                     Constants.REFERENCE_DATA_GROUP_TYPE: [ACR, DEFAULT_FRAGMENTS[7]],
                     Constants.WPC_GROUP_TYPE: [ACR, *DEFAULT_FRAGMENTS[8:11]],
                     Constants.WP_GROUP_TYPE: [ACR, *DEFAULT_FRAGMENTS[8:11]]}
    USED = 'used'

    def __init__(self, reference: Union[dict, str, None], new_version=None):
        self.er = EntityDependencies().ENTITY_DEPENDENCIES
        self.fragments = self.__defaults()
        if isinstance(reference, dict) and Constants.SYS_DATA in reference.get(Constants.PROPERTIES, {}):
            if all_of := reference[Constants.PROPERTIES][Constants.SYS_DATA].get(Constants.ALL_OF):
                for one in all_of:
                    if d_ref := one.get(Constants.D_REF):
                        e_version = os.path.splitext(os.path.basename(d_ref))[0]
                        er_dep = self.er.get(e_version)
                        version = '.'.join(e_version.split('.')[-3:])
                        name = e_version.replace(f'.{version}', '')
                        if fragment := self.fragments.get(name):
                            fragment[self.USED] = 'Used'
                            if new_version:
                                continue
                            fragment[Constants.VERSION] = version
                            if er_dep:
                                fragment[Constants.SYS_KIND] = er_dep.get(Constants.SYS_KIND)
        elif isinstance(reference, str):  # this is a group-type string
            self.__set_group_type_defaults(reference)

    @staticmethod
    def get_headers() -> list:
        return ['Schema Fragment', 'Schema Version', 'Used']

    @staticmethod
    def get_keys() -> list:
        return [Constants.NAME, Constants.VERSION, IncludedSchemaFragments.USED]

    def __set_group_type_defaults(self, group_type: str):
        for fragment_key in self.DEFAULT_USAGE.get(group_type, []):
            if fragment := self.fragments.get(fragment_key):
                fragment[self.USED] = 'Candidate or used'

    def __defaults(self) -> dict:
        fragments = {}
        for fragment in self.DEFAULT_FRAGMENTS:
            for key, dep in self.er.items():
                if key.startswith(f'{fragment}.'):
                    er_dep = dep
                    if Constants.SUPERSEDED_BY in dep:
                        er_dep = self.er.get(dep[Constants.SUPERSEDED_BY])
                    kind = er_dep.get(Constants.SYS_KIND)
                    version = kind.split(':')[-1] if kind else '1.0.0'
                    fragments[fragment] = {Constants.SYS_KIND: kind,
                                           Constants.GROUP: er_dep.get(Constants.GROUP),
                                           Constants.NAME: er_dep.get(EntityDependencies.ENTITY_NAME),
                                           Constants.VERSION: version,
                                           self.USED: ' '}
                    break
        return fragments


if __name__ == '__main__':
    schema = Utility.load_json('/Users/admin/Public/PyCharm/osdu-schema/Generated/master-data/Wellbore.1.0.0.json')
    fs = IncludedSchemaFragments(schema)
    pass
