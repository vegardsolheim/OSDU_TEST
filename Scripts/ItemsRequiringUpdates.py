import os
from Scripts.Constants import Constants
from Scripts.Utility import Utility


class ItemsRequiringUpdates(object):
    SCHEMAS = 'Schemas'
    REFERENCE_VALUE_WORKBOOKS = 'ReferenceValueWorkbooks'
    GENERATED_EXAMPLES = 'GeneratedExamples'
    DOCUMENTATION_MDS = 'DocumentationMarkdowns'
    HAS_RUN = 'HasSchemaGenerationBeenRun'
    BRANCH = 'Branch'
    __REQUIRING_UPDATES = {}
    __KEYS = [SCHEMAS, REFERENCE_VALUE_WORKBOOKS, GENERATED_EXAMPLES, DOCUMENTATION_MDS]
    __REQUIRING_UPDATES_PATH = os.path.join(Constants.SCHEMA_ROOT, 'Scripts', '.FilesRequiringUpdates.json')

    def __init__(self, branch_name: str):
        if os.path.isfile(ItemsRequiringUpdates.__REQUIRING_UPDATES_PATH) and \
                not ItemsRequiringUpdates.__REQUIRING_UPDATES:
            ItemsRequiringUpdates.__REQUIRING_UPDATES = \
                Utility.load_json(ItemsRequiringUpdates.__REQUIRING_UPDATES_PATH)
        ItemsRequiringUpdates.change_branch(branch_name)

    @staticmethod
    def add_required_update(key: str, the_item: str):
        if key not in ItemsRequiringUpdates.__KEYS:
            return
        current_list = ItemsRequiringUpdates.get_required_updates(key)
        if the_item not in current_list:
            current_list.append(the_item)
        ItemsRequiringUpdates.__REQUIRING_UPDATES[key] = current_list

    @staticmethod
    def done_with_required_update(key: str, the_item: str):
        if key not in ItemsRequiringUpdates.__KEYS:
            return
        current_list = ItemsRequiringUpdates.get_required_updates(key)
        if the_item in current_list:
            current_list.remove(the_item)
        ItemsRequiringUpdates.__REQUIRING_UPDATES[key] = current_list

    @staticmethod
    def get_required_updates(key: str) -> list[str]:
        return ItemsRequiringUpdates.__REQUIRING_UPDATES.get(key, []) if key in ItemsRequiringUpdates.__KEYS else []

    @staticmethod
    def save():
        Utility.save_json(ItemsRequiringUpdates.__REQUIRING_UPDATES,
                          ItemsRequiringUpdates.__REQUIRING_UPDATES_PATH, True)

    @staticmethod
    def schema_generation_run(has_run=True):
        ItemsRequiringUpdates.__REQUIRING_UPDATES[ItemsRequiringUpdates.HAS_RUN] = has_run

    @staticmethod
    def get_state(key: str) -> str:
        if key not in ItemsRequiringUpdates.__KEYS:
            return f'No state for {key}'
        return 'Please re-run' if ItemsRequiringUpdates.__REQUIRING_UPDATES.get(key, []) \
            else 'OK'

    @staticmethod
    def change_branch(branch_name: str):
        if ItemsRequiringUpdates.__REQUIRING_UPDATES.get(ItemsRequiringUpdates.BRANCH, '') != branch_name:
            ItemsRequiringUpdates.__REQUIRING_UPDATES = {ItemsRequiringUpdates.BRANCH: branch_name,
                                                         ItemsRequiringUpdates.HAS_RUN: False}
            ItemsRequiringUpdates.save()