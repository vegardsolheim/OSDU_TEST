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
    BRANCH = 'Branch'
    SPECULATIVE = 'SpeculativeSchemaParsing'
    CURRENT_BRANCH = 'None'
    OK = 'OK'
    __REQUIRING_UPDATES = {}
    __KEYS = [SCHEMAS, SCHEMA_SPELLING,
              REFERENCE_VALUE_WORKBOOKS, REFERENCE_VALUES_SPELLING,
              GENERATED_EXAMPLES, DOCUMENTATION_MDS]
    __REQUIRING_UPDATES_PATH = os.path.join(Constants.SCHEMA_ROOT, 'Scripts', '.FilesRequiringUpdates.json')
    __SPELLING_WARNING = '; {} contain suspicious words, spelling?'

    @staticmethod
    def add_required_update(key: str, the_item: str):
        if key not in ItemsRequiringUpdates.__KEYS:
            return
        current_list = ItemsRequiringUpdates.get_required_updates(key)
        the_item = the_item.replace('/', os.sep)
        if the_item not in current_list:
            current_list.append(the_item)
        ItemsRequiringUpdates.__REQUIRING_UPDATES[key] = current_list

    @staticmethod
    def is_update_required(key: str, the_item: str) -> bool:
        if key not in ItemsRequiringUpdates.__KEYS:
            return False
        current_list = ItemsRequiringUpdates.get_required_updates(key)
        return the_item in current_list

    @staticmethod
    def schema_changed(path: str):
        bn = os.path.splitext(os.path.basename(path))[0]
        gt = os.path.basename(os.path.dirname(path))
        if path.endswith(Constants.EXCEL_EXTENSION):
            json_path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.GENERATED_FOLDER,
                                         gt, f'{bn}{Constants.JSON_EXTENSION}'))
            ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.SCHEMAS, json_path)
        if gt != Constants.ABSTRACT:
            path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.EXAMPLES_FOLDER,
                                    gt, f'{bn}{Constants.JSON_EXTENSION}'))
            ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.GENERATED_EXAMPLES, path)
        path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER,
                                gt, f'{bn}.md'))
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
        the_item = the_item.replace('/', os.sep)
        current_list = ItemsRequiringUpdates.get_required_updates(key)
        if the_item in current_list:
            current_list.remove(the_item)
        ItemsRequiringUpdates.__REQUIRING_UPDATES[key] = current_list

    @staticmethod
    def get_required_updates(key: str) -> list[str]:
        return ItemsRequiringUpdates.__REQUIRING_UPDATES.get(key, [])

    @staticmethod
    def get_action_state(key: str) -> bool:
        if key not in ItemsRequiringUpdates.__REQUIRING_UPDATES:
            return True
        return len(ItemsRequiringUpdates.__REQUIRING_UPDATES[key]) > 0

    @staticmethod
    def __branch_states() -> dict:
        return (
            Utility.load_json(ItemsRequiringUpdates.__REQUIRING_UPDATES_PATH)
            if os.path.isfile(ItemsRequiringUpdates.__REQUIRING_UPDATES_PATH)
            else {}
        )

    @staticmethod
    def save():
        branch_states = ItemsRequiringUpdates.__branch_states()
        branch_states[ItemsRequiringUpdates.CURRENT_BRANCH] = ItemsRequiringUpdates.__REQUIRING_UPDATES
        Utility.save_json(branch_states, ItemsRequiringUpdates.__REQUIRING_UPDATES_PATH, True)

    @staticmethod
    def reset_state(key: str):
        if key not in ItemsRequiringUpdates.__KEYS:
            return
        ItemsRequiringUpdates.__REQUIRING_UPDATES[key] = []
        if key == ItemsRequiringUpdates.SCHEMAS:
            ItemsRequiringUpdates.__REQUIRING_UPDATES[ItemsRequiringUpdates.SCHEMA_SPELLING] = []
        elif key == ItemsRequiringUpdates.REFERENCE_VALUE_WORKBOOKS:
            ItemsRequiringUpdates.__REQUIRING_UPDATES[ItemsRequiringUpdates.REFERENCE_VALUES_SPELLING] = []

    @staticmethod
    def get_state(key: str) -> str:
        if key not in ItemsRequiringUpdates.__KEYS:
            return f'No state for {key}'
        message = 'Please re-run' if ItemsRequiringUpdates.__REQUIRING_UPDATES.get(key, []) \
            else ItemsRequiringUpdates.OK
        if key == ItemsRequiringUpdates.SCHEMAS:
            if ItemsRequiringUpdates.__REQUIRING_UPDATES.get(ItemsRequiringUpdates.SCHEMA_SPELLING, []):
                message += ItemsRequiringUpdates.__SPELLING_WARNING.format('Schemas')
        elif key == ItemsRequiringUpdates.REFERENCE_VALUE_WORKBOOKS:
            if ItemsRequiringUpdates.__REQUIRING_UPDATES.get(ItemsRequiringUpdates.REFERENCE_VALUES_SPELLING, []):
                message += ItemsRequiringUpdates.__SPELLING_WARNING.format('Reference Values')
        return message

    @staticmethod
    def change_branch(branch_name: str):
        if branch_name != ItemsRequiringUpdates.CURRENT_BRANCH:
            branch_states = ItemsRequiringUpdates.__branch_states()
            ItemsRequiringUpdates.__REQUIRING_UPDATES = branch_states.get(branch_name, {})
            for files in ItemsRequiringUpdates.__REQUIRING_UPDATES.values():
                if isinstance(files, list):
                    for i, file in enumerate(files):
                        files[i] = file.replace('/', os.sep)
            ItemsRequiringUpdates.CURRENT_BRANCH = branch_name
            ItemsRequiringUpdates.save()

    @staticmethod
    def set_speculative_parsing_mode(mode: bool):
        ItemsRequiringUpdates.__REQUIRING_UPDATES[ItemsRequiringUpdates.SPECULATIVE] = mode

    @staticmethod
    def get_speculative_parsing_mode() -> bool:
        spec_default = False if ItemsRequiringUpdates.BRANCH == 'master' else True
        if ItemsRequiringUpdates.SPECULATIVE not in ItemsRequiringUpdates.__REQUIRING_UPDATES:
            ItemsRequiringUpdates.__REQUIRING_UPDATES[ItemsRequiringUpdates.SPECULATIVE] = spec_default
        return ItemsRequiringUpdates.__REQUIRING_UPDATES[ItemsRequiringUpdates.SPECULATIVE]
