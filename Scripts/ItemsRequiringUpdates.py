import os
from Scripts.Constants import Constants
from Scripts.Utility import Utility


class ItemsRequiringUpdates(object):
    REFERENCE__VALUE_WORKBOOKS = 'ReferenceValueWorkbooks'
    GENERATED_EXAMPLES = 'GeneratedExamples'
    DOCUMENTATION_MDS = 'DocumentationMarkdowns'
    __REQUIRING_UPDATES = {}
    __REQUIRING_UPDATES_PATH = os.path.join(Constants.SCHEMA_ROOT, 'Scripts', '.FilesRequiringUpdates.json')

    def __init__(self):
        if os.path.isfile(ItemsRequiringUpdates.__REQUIRING_UPDATES_PATH) and \
                not ItemsRequiringUpdates.__REQUIRING_UPDATES:
            ItemsRequiringUpdates.__REQUIRING_UPDATES = \
                Utility.load_json(ItemsRequiringUpdates.__REQUIRING_UPDATES_PATH)

    @staticmethod
    def add_required_update(key: str, the_item: str):
        current_list = ItemsRequiringUpdates.get_required_updates(key)
        if the_item not in current_list:
            current_list.append(the_item)
        ItemsRequiringUpdates.__REQUIRING_UPDATES[key] = current_list

    @staticmethod
    def done_with_required_update(key: str, the_item: str):
        current_list = ItemsRequiringUpdates.get_required_updates(key)
        if the_item in current_list:
            current_list.remove(the_item)
        ItemsRequiringUpdates.__REQUIRING_UPDATES[key] = current_list

    @staticmethod
    def get_required_updates(key: str) -> list[str]:
        return ItemsRequiringUpdates.__REQUIRING_UPDATES.get(key, [])

    @staticmethod
    def save():
        Utility.save_json(ItemsRequiringUpdates.__REQUIRING_UPDATES,
                          ItemsRequiringUpdates.__REQUIRING_UPDATES_PATH, True)

    @staticmethod
    def clear():
        ItemsRequiringUpdates.__REQUIRING_UPDATES = {}
        ItemsRequiringUpdates.save()