import os
from typing import Union
from Scripts.Constants import Constants
from Scripts.Utility import Utility


class ProposalInventory(object):
    PROPOSALS = None

    def __init__(self):
        """Static class, no init required"""
        pass

    @staticmethod
    def reset():
        ProposalInventory.PROPOSALS = None

    @staticmethod
    def get_proposal(folder: str, entity: str) -> Union[str, None]:
        if ProposalInventory.PROPOSALS is None:
            ProposalInventory.PROPOSALS = ProposalInventory.__create_proposal_dictionary()
        key = os.path.join(folder, entity)
        return ProposalInventory.PROPOSALS.get(key)

    @staticmethod
    def __create_proposal_dictionary() -> dict:
        result = {}
        for path in ProposalInventory.__get_all_proposals():
            directory = os.path.dirname(path)
            base_name = os.path.basename(path).replace(Constants.REF_DATA_SCHEMA_WORKBOOK_PREFIX, '')
            json_path = base_name[:-5] + Constants.JSON_EXTENSION
            key = os.path.join(os.path.basename(directory), json_path)
            result[key] = path
        return result

    @staticmethod
    def __get_all_proposals():
        paths = Utility.find_files(
            Constants.PROPOSALS_FOLDER,
            Constants.SCHEMA_ROOT,
            search_expression=f'*{Constants.EXCEL_EXTENSION}',
        )
        proposals = []
        for path in paths:
            entity = os.path.splitext(os.path.basename(path))[0]
            if not Constants.skip_this(entity):
                proposals.append(path)
        return sorted(proposals)
