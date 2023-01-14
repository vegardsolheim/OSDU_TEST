import os
from Scripts.Constants import Constants
from Scripts.Utility import Utility


class ItemsRequiringUpdates(object):
    SCHEMAS = 'Schemas'
    SCHEMA_SPELLING = 'SchemaSpellingIssues'
    REFERENCE_VALUE_WORKBOOKS = 'ReferenceValueWorkbooks'
    REFERENCE_VALUES_SPELLING = 'ReferenceValueWorkbooksSpelling'
    GENERATED_EXAMPLES = 'GeneratedExamples'
    DOCUMENTATION_MDS = 'DocumentationMarkdowns'
    HAS_RUN = 'HasSchemaGenerationBeenRun'
    BRANCH = 'Branch'
    OK = 'OK'
    __REQUIRING_UPDATES = {}
    __KEYS = [SCHEMAS, SCHEMA_SPELLING,
              REFERENCE_VALUE_WORKBOOKS, REFERENCE_VALUES_SPELLING,
              GENERATED_EXAMPLES, DOCUMENTATION_MDS]
    __REQUIRING_UPDATES_PATH = os.path.join(Constants.SCHEMA_ROOT, 'Scripts', '.FilesRequiringUpdates.json')
    __SPELLING_WARNING = '; Schemas contain suspicious words, spelling?'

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
    def schema_changed(path: str):
        bn = os.path.splitext(os.path.basename(path))[0]
        gt = os.path.basename(os.path.dirname(path))
        if gt != Constants.ABSTRACT:
            path = os.path.join(Constants.SCHEMA_ROOT, *Constants.EXAMPLES_FOLDER,
                                gt, f'{bn}{Constants.JSON_EXTENSION}')
            ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.GENERATED_EXAMPLES, path)
        path = os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER,
                            gt, f'{bn}.md')
        ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.DOCUMENTATION_MDS, path)

    @staticmethod
    def clear_required_update_category(key: str):
        if key not in ItemsRequiringUpdates.__KEYS:
            return
        ItemsRequiringUpdates.__REQUIRING_UPDATES[key] = []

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
        message = 'Please re-run' if ItemsRequiringUpdates.__REQUIRING_UPDATES.get(key, []) \
            else ItemsRequiringUpdates.OK
        if key == ItemsRequiringUpdates.SCHEMAS:
            if ItemsRequiringUpdates.__REQUIRING_UPDATES.get(ItemsRequiringUpdates.SCHEMA_SPELLING, []):
                message += ItemsRequiringUpdates.__SPELLING_WARNING
        elif key == ItemsRequiringUpdates.REFERENCE_VALUE_WORKBOOKS:
            if ItemsRequiringUpdates.__REQUIRING_UPDATES.get(ItemsRequiringUpdates.REFERENCE_VALUES_SPELLING, []):
                message += ItemsRequiringUpdates.__SPELLING_WARNING
        return message

    @staticmethod
    def change_branch(branch_name: str):
        if ItemsRequiringUpdates.__REQUIRING_UPDATES.get(ItemsRequiringUpdates.BRANCH, '') != branch_name:
            ItemsRequiringUpdates.__REQUIRING_UPDATES = {ItemsRequiringUpdates.BRANCH: branch_name,
                                                         ItemsRequiringUpdates.HAS_RUN: False}
            ItemsRequiringUpdates.save()