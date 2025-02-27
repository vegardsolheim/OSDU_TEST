import contextlib
import os
import fnmatch
import json
import copy
import re
import hashlib
import ssl
from urllib import request
from typing import Union, Tuple

import openpyxl
from openpyxl.workbook import Workbook
from openpyxl.worksheet.worksheet import Worksheet
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.styles import Alignment
from openpyxl.utils import get_column_letter

from Scripts.Constants import Constants
from Scripts.Logger import Logger


class Utility(object):
    """Utility methods find, load and write JSON files and a lot of other stuff."""
    EPSILON = 1e-07
    # JSON LOOKUP
    UNPACK_LOOKUP_JSON = 'UNPACK_LOOKUP_JSON: '
    __UNPACK_LOOK_UP_JSON_RE = re.compile(r'^UNPACK_LOOKUP_JSON: '
                                          r'File: "(.+.json)" '
                                          r'EntityKey: "([\w\-\.]+)" '
                                          r'Key: "([\w\-\.]+)" '
                                          r'Checksum: "([a-f0-9]{32})"$')
    __UNPACK_LOOK_UP_JSON_FMT = 'UNPACK_LOOKUP_JSON: File: "{}" EntityKey: "{}" Key: "{}" Checksum: "{}"'

    # Milestone status
    __MILESTONE_NEXT_TYPE = 'NextMilestoneType'
    __MILESTONE_LAST_NAME = 'LastMilestoneName'
    __MILESTONE_LAST_TAG = 'LastMilestoneTag'
    __MILESTONE_LAST_DATE = 'LastMilestoneDate'
    __MILESTONE_NEXT_NAME = 'NextMilestoneName'
    __MILESTONE_NEXT_TAG = 'NextMilestoneTag'

    @staticmethod
    def find_file(file_name, directory_parts=None, root=os.path.dirname(os.path.abspath(__file__))) -> Union[str, None]:
        """Find a file with a given name in optional sub-path components and root"""
        if directory_parts is None:
            directory_parts = []
        path = Utility.__get_root_path(root)
        for part in directory_parts:
            path = os.path.join(path, part)
        for root, dirs, files in os.walk(path):
            for one_file in fnmatch.filter(files, file_name):
                return str(os.path.join(root, one_file))
        return None

    @staticmethod
    def find_files(directory_parts=None, root=os.path.dirname(os.path.abspath(__file__)),
                   search_expression='*.json') -> list[str]:
        """Find all JSON files in optional sub-path components and root"""
        found = []
        if directory_parts is None:
            directory_parts = []
        path = Utility.__get_root_path(root)
        for part in directory_parts:
            path = os.path.join(path, part)
        for root, dirs, files in os.walk(path):
            found.extend(str(os.path.join(root, one_file)) for one_file in fnmatch.filter(files, search_expression))

        return found

    @staticmethod
    def find_directories(directory_parts=None, root=os.path.dirname(os.path.abspath(__file__))) -> list[str]:
        """Find all directories in optional sub-path components and root"""
        if directory_parts is None:
            directory_parts = []
        path = Utility.__get_root_path(root)
        for part in directory_parts:
            path = os.path.join(path, part)
        directories = next(os.walk(path))[1]
        return directories

    @staticmethod
    def __get_root_path(root):
        return os.path.abspath(os.path.dirname(root)) if os.path.isfile(root) else root

    @staticmethod
    def load_json(path: str) -> Union[dict, list]:
        """Load a JSON file given as path"""
        if not path:
            Logger.error_abort('Error loading JSON - source schema does not exist')
        try:
            with open(str(path), "r", encoding=Constants.UTF8) as text_file:
                j_obj = json.load(text_file)
            return j_obj
        except json.decoder.JSONDecodeError as err:
            Logger.error_abort(f'Error loading JSON {path}: {str(err)}.')

    @staticmethod
    def save_json(schema, path, sort_keys=False) -> bool:
        """Save a JSON schema to a file given as path"""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        if os.path.isfile(path):
            prv_schema = Utility.load_json(path)
            if Constants.LICENSE_KEY in schema:  # Generated schemas
                new_license = schema[Constants.LICENSE_KEY]
                if lic := prv_schema.get(Constants.LICENSE_KEY):
                    # temporarily set the new schema license to the old license
                    schema[Constants.LICENSE_KEY] = lic
                if json.dumps(schema, sort_keys=sort_keys) == json.dumps(prv_schema, sort_keys=sort_keys):
                    return False
                schema[Constants.LICENSE_KEY] = new_license
            if json.dumps(schema, sort_keys=sort_keys) == json.dumps(prv_schema, sort_keys=sort_keys):  # any other json
                return False
        with open(path, "w", encoding=Constants.UTF8) as text_file:
            json.dump(schema, text_file, sort_keys=sort_keys, indent=2)
        return True

    @staticmethod
    def get_relative_path(path, base_path=Constants.SCHEMA_ROOT) -> str:
        """Given a base_path, obtain a relative path"""
        return str(os.path.relpath(path, base_path))

    @staticmethod
    def get_target_path(path, top_path, sub_folder=None) -> str:
        rel_path = Utility.get_relative_path(path)
        parts = rel_path.split(os.sep)
        parts[0] = os.path.abspath(os.path.join(Constants.SCHEMA_ROOT, top_path))
        if sub_folder is not None:
            parts[0] = os.path.join(parts[0], sub_folder)
        return str(os.path.join(*parts))

    @staticmethod
    def get_authoring_path(name: str, exit_on_error=True) -> Union[str, None]:
        return Utility.__get_path_given_a_folder(name, Constants.AUTHORING_FOLDER, exit_on_error)

    @staticmethod
    def get_generated_path(name, exit_on_error=True) -> Union[str, None]:
        return Utility.__get_path_given_a_folder(name, Constants.GENERATED_FOLDER, exit_on_error)

    @staticmethod
    def get_proposal_path(name, exit_on_error=True) -> Union[str, None]:
        if not name.endswith(Constants.EXCEL_EXTENSION):
            name += Constants.EXCEL_EXTENSION
        gt = name.split(Constants.SEPARATOR_UNESCAPED)[0] if Constants.SEPARATOR_UNESCAPED in name else ''
        prefix = Constants.REF_DATA_SCHEMA_WORKBOOK_PREFIX if gt == Constants.REFERENCE_DATA_GROUP_TYPE else ''
        wb_name = f'{gt}{Constants.SEPARATOR_UNESCAPED}{prefix}{name.split(Constants.SEPARATOR_UNESCAPED)[-1]}'
        path = Utility.__get_path_given_group_and_entity(wb_name, Constants.PROPOSALS_FOLDER)
        if path is None and exit_on_error:
            Logger.error_abort(f'Error no file for entity with name {name} found.')
        return path

    @staticmethod
    def __get_path_given_a_folder(ori_name: str, root_folders: list, exit_on_error) -> Union[str, None]:
        if ori_name is None:
            return None
        name = Utility.make_json_extension(ori_name)
        path = Utility.__get_path_given_group_and_entity(name, root_folders)
        if path is None and exit_on_error:
            Logger.error_abort(f'Error no file for entity with name {ori_name} found.')
        return path

    @staticmethod
    def __get_path_given_group_and_entity(name: str, root_folders: list[str]) -> Union[str, None]:
        folder_path = copy.deepcopy(root_folders)
        if Constants.SEPARATOR_UNESCAPED in name:  # exception for index and content group-types
            parts = name.split(Constants.SEPARATOR_UNESCAPED)
            folder_path.append(parts[0])
            name = parts[1]
        return Utility.find_file(name, folder_path, Constants.SCHEMA_ROOT)

    @staticmethod
    def make_json_extension(name: str):
        if name.endswith('[]'):
            name = name.replace('[]', '')
        name = name.replace(Constants.ANY_GROUP_ENTITY_PATTERN_PREFIX, Constants.WILDCARD)  # set back to *
        if not name.endswith(Constants.JSON_EXTENSION):
            if name.count('.') >= 3:
                name += Constants.JSON_EXTENSION
            else:
                name += f'.*{Constants.JSON_EXTENSION}'
        return name

    @staticmethod
    def get_group_from_entity(entity: str):
        group = os.path.basename(os.path.dirname(entity))
        if group and group in [Constants.ABSTRACT, *Constants.GROUP_TYPES]:
            return group
        elif not entity.endswith(Constants.JSON_EXTENSION):
            entity = Utility.make_json_extension(entity)
        path = Utility.find_file(entity, Constants.AUTHORING_FOLDER, Constants.SCHEMA_ROOT)
        return os.path.basename(os.path.dirname(path)) if path is not None else ''

    @staticmethod
    def get_referenced_schema(ref: str, source_schema: dict) -> Tuple[str, dict]:
        """Load a $ref schema reference; supports relative file paths or embedded #definition references"""
        schema = None
        is_definition = ref.startswith(Constants.HASH_DEFINITIONS)
        schema_fragment = ref.split('/')[-1]
        if is_definition:
            schema = source_schema.get(Constants.DEFINITIONS, {}).get(schema_fragment)
        elif path := Utility.get_generated_path(schema_fragment):
            schema = Utility.load_json(path)
        if schema is None:
            schema = {}
        return schema_fragment, schema

    @staticmethod
    def get_template_path(name, script=False, ignore_extension=False):
        if not name.endswith(Constants.JSON_EXTENSION) and not ignore_extension:
            name += Constants.JSON_EXTENSION
        if script:
            dir_parts = Constants.SCRIPTS_TEMPLATES_FOLDER
        else:
            dir_parts = Constants.TEMPLATES_FOLDER
        path = Utility.find_file(name, directory_parts=dir_parts, root=Constants.SCHEMA_ROOT)
        if path is None:
            Logger.error_abort(f'Error no file for template {name} found.')
        return path

    @staticmethod
    def assert_semantic_version_number(version):
        if isinstance(version, str):
            parts = version.split('.')
            if len(parts) == 3:
                with contextlib.suppress(ValueError):
                    for part in parts:
                        int(part)
                    return True
        return False

    @staticmethod
    def make_md_path(path):
        path = Utility.get_target_path(path, Constants.ER_FOLDER[0])
        path = path.replace(Constants.JSON_EXTENSION, '.md')
        return path

    @staticmethod
    def load_md(path: str) -> list[str]:
        """load a text file and return a list of lines/records"""
        with open(path, encoding=Constants.UTF8) as f:
            lines = [line.rstrip() for line in f]
        return lines

    @staticmethod
    def __is_content_different(records: list, old_records: list) -> bool:
        if len(records) != len(old_records):
            return True
        return any(record.strip() != records[i].strip() for i, record in enumerate(old_records))

    @staticmethod
    def save_md(lines, path) -> bool:
        """write the text lines/records if the previous content does not exist or has changed.
        Return true, if the file was written"""
        lines = [line.rstrip() for line in lines]
        os.makedirs(os.path.dirname(path), exist_ok=True)
        if os.path.isfile(path):
            previous_lines = Utility.load_md(path)
            must_write = Utility.__is_content_different(lines, previous_lines)
            if not must_write:
                return must_write
        with open(path, "w", encoding=Constants.UTF8) as text_file:
            text_file.writelines('\n'.join(lines))
        return True

    @staticmethod
    def almost_equal(x: float, y: float, epsilon: float = EPSILON) -> bool:
        rel_diff = abs(x - y) / (1.0 + 0.5 * (abs(x) + abs(y)))
        return rel_diff == 0 if epsilon == 0 else rel_diff < epsilon

    @staticmethod
    def format_table_row(elements: list) -> str:
        return f"| {' | '.join(elements)} |"

    @staticmethod
    def compare_sem_ver_arrays(sv1: list[int], sv2: list[int]) -> int:
        if sv1[0] < sv2[0]:
            return -1
        elif sv1[0] > sv2[0]:
            return 1
        else:
            if sv1[1] < sv2[1]:
                return -1
            elif sv1[1] > sv2[1]:
                return 1
            else:
                if sv1[2] < sv2[2]:
                    return -1
                elif sv1[2] > sv2[2]:
                    return 1
                else:
                    return 0

    @staticmethod
    def milestone_status() -> bool:
        if not Constants.MILESTONE_STATE:
            if os.path.isfile(Constants.MILESTONE_STATE_FILE):
                state = Utility.load_json(Constants.MILESTONE_STATE_FILE)
                if Utility.__is_milestone_state_ok(state):
                    Constants.MILESTONE_STATE = state
                    Constants.MILESTONE_NEXT_NAME = state[Utility.__MILESTONE_NEXT_NAME]
                    Constants.MILESTONE_NEXT_TAG = state[Utility.__MILESTONE_NEXT_TAG]
                    Constants.MILESTONE_LAST_DATE = state[Utility.__MILESTONE_LAST_DATE]
        return Utility.__is_milestone_state_ok(Constants.MILESTONE_STATE)

    @staticmethod
    def last_saved_milestone_tag() -> str:
        if Utility.milestone_status():
            return Constants.MILESTONE_STATE.get(Utility.__MILESTONE_LAST_TAG, '')
        return ''

    @staticmethod
    def __is_milestone_state_ok(state: dict) -> bool:
        ok = isinstance(state, dict)
        ok = ok and Utility.__MILESTONE_NEXT_TYPE in state
        ok = ok and Utility.__MILESTONE_NEXT_NAME in state
        ok = ok and Utility.__MILESTONE_NEXT_TAG in state
        ok = ok and Utility.__MILESTONE_LAST_NAME in state
        ok = ok and Utility.__MILESTONE_LAST_TAG in state
        ok = ok and Utility.__MILESTONE_LAST_DATE in state
        return ok

    @staticmethod
    def save_milestone_status(m_type: str, next_name: str, next_tag: str,
                              last_name: str, last_tag: str, last_date: str):
        state = {}
        if isinstance(m_type, str) and m_type:
            state[Utility.__MILESTONE_NEXT_TYPE] = m_type
        if isinstance(next_name, str) and next_name:
            state[Utility.__MILESTONE_NEXT_NAME] = next_name
        if isinstance(next_tag, str) and next_tag:
            state[Utility.__MILESTONE_NEXT_TAG] = next_tag
        if isinstance(last_name, str) and last_name:
            state[Utility.__MILESTONE_LAST_NAME] = last_name
        if isinstance(last_tag, str) and last_tag:
            state[Utility.__MILESTONE_LAST_TAG] = last_tag
        if isinstance(last_date, str) and last_date:
            state[Utility.__MILESTONE_LAST_DATE] = last_date
        if Utility.__is_milestone_state_ok(state):
            Constants.MILESTONE_STATE = state
            Constants.MILESTONE_NEXT_NAME = next_name
            Constants.MILESTONE_NEXT_TAG = next_tag
            Constants.MILESTONE_LAST_DATE = last_date
            Utility.save_json(Constants.MILESTONE_STATE, Constants.MILESTONE_STATE_FILE)

    @staticmethod
    def url_retrieve_file(url: str, target_file_path: str):
        n = 0
        msg = ''
        os.makedirs(os.path.dirname(target_file_path), exist_ok=True)
        ssl._create_default_https_context = ssl._create_unverified_context
        while n < 3:
            try:
                request.urlretrieve(url, target_file_path)  #, context=ctx, timeout=10)
                return
            except Exception as err:
                msg = str(err)
                print(f'  Error {msg}, trying again')
                n += 1
        Logger.error_abort(f'Error downloading {os.path.basename(target_file_path)}: {str(msg)}.')

    @staticmethod
    def __create_json_unpack_lookup_label(file_name: str,  entity_key: str, key: str,
                                          json_object: Union[list, dict, str]) -> str:
        s_obj = json.dumps(json_object)
        cs = hashlib.md5(s_obj.encode(Constants.UTF8)).hexdigest()
        label = Utility.__UNPACK_LOOK_UP_JSON_FMT.format(file_name, entity_key, key, cs)
        if Utility.__UNPACK_LOOK_UP_JSON_RE.findall(label):
            return label
        return ''

    @staticmethod
    def json_unpack_lookup_label(cell_label: str) -> Union[dict, list, str]:
        """Given a workbook lookup cell label, unpack it, load the referenced file, lookup the keyed object and return
        it (dictionary, list or string). Return an empty dictionary on error"""
        if matches := Utility.__UNPACK_LOOK_UP_JSON_RE.findall(cell_label):
            rel_path = matches[0][0].replace('\\', '/').split('/')  # Unix/GitLab standard for relative paths
            path = str(os.path.join(Constants.SCHEMA_ROOT, *rel_path))
            entity_key = matches[0][1]
            key = matches[0][2]
            if os.path.isfile(path):
                if data := Utility.load_json(path):
                    return Utility.__extract_from_dict(data=data, entity_key=entity_key, key=key)
        return ''

    @staticmethod
    def __extract_from_dict(data: dict, entity_key: str, key: str) -> Union[dict, list, str]:
        extract_from = data
        if entity_key:
            extract_from = extract_from.get(entity_key, {})
        if key:
            extract_from = extract_from.get(key, '')
        return extract_from

    @staticmethod
    def json_pack_lookup_label(path: str, entity_key: str, key: str) -> str:
        """given an absolute or SCHEMA_ROOT relative path to a JSON dictionary, look-up the object with entity_key, key
        and create a cell 'lookup' label holding the relative path to the JSON dictionary, the lookup key and a HDF5
        checksum of the object associated with the key"""
        rel_path = Utility.get_relative_path(path)
        abs_path = os.path.join(Constants.SCHEMA_ROOT, rel_path)
        if not os.path.isfile(abs_path):
            return ''  # this is an error
        obj = Utility.load_json(abs_path)
        if entity_key:
            obj = obj.get(entity_key, {})
        if key:
            obj = obj.get(key, '')
        if obj:
            abs_path = str(os.path.join(Constants.SCHEMA_ROOT, path))
            if not os.path.isfile(abs_path):
                return ''
            label = Utility.__create_json_unpack_lookup_label(rel_path, entity_key, key, obj)
            if Utility.__UNPACK_LOOK_UP_JSON_RE.findall(label):
                return label
        return ''

    @staticmethod
    def save_workbook_string_table(parent_class, xls_path: str,
                                   records: list[list[str]], write_file=True) -> Tuple[bool, str]:
        """Create a Workbook and fill it with a table; some constants are required from the parent_class,
        like SHEET_NAME, etc. The future content is compared with a potentially existing workbook.
        If there are no changes, the workbook is not updated to avoid git noise."""
        write = False
        alignment, message, old_wb, old_ws, wb, ws = Utility.__load_old_create_new_workbook(xls_path,
                                                                                            parent_class.SHEET_NAME)
        row = 1
        for i, hdr in enumerate(parent_class.DEFAULT_HDR):
            ws.cell(row, i + 1, parent_class.DEFAULT_HDR[i])
        for record in records:
            row += 1
            for i, cell_value in enumerate(record, 1):  # ,1 to start at 1
                old_cell_value = old_ws.cell(row, i).value if old_ws else cell_value
                if old_cell_value is None:  # we compare with empty ''
                    old_cell_value = ''
                write = write or old_cell_value != cell_value
                ws.cell(row, i, cell_value).alignment = alignment
        if old_wb:
            old_wb.close()
        if not write or not write_file:
            return write, message
        message = Utility.__save_workbook_table(parent_class, wb, ws, xls_path)
        return write, message

    @staticmethod
    def __save_workbook_table(parent_class, wb: Workbook, ws: Worksheet, xls_path: str):
        """Internal method to create a workbook table for the data range and add it to the Worksheet."""
        rng = f'A1:{get_column_letter(ws.max_column)}{str(ws.max_row)}'
        table = Table(displayName=parent_class.SHEET_NAME, ref=rng)
        style = TableStyleInfo(name="TableStyleMedium16", showFirstColumn=False,
                               showLastColumn=False, showRowStripes=True, showColumnStripes=False)
        table.tableStyleInfo = style
        for i, column_width in enumerate(parent_class.COL_WIDTH, 1):  # ,1 to start at 1
            ws.column_dimensions[get_column_letter(i)].width = column_width
        ws.add_table(table)
        try:
            wb.save(xls_path)
            wb.close()
            msg = f'Saved {os.path.basename(xls_path)} successfully.'
        except PermissionError:
            msg = f'Error: no permission to write {xls_path} - file opened in Excel?'
            Logger.log_error_or_warning(msg)
        return msg

    @staticmethod
    def __load_old_create_new_workbook(xls_path: str, sheet_name: str) -> Tuple[Alignment, str,
                                                                                Workbook, Worksheet,
                                                                                Workbook, Worksheet]:
        """Internal method create a new workbook and open the previous version for comparison.
        If it doesn't exist, None is returned for the old_wb Workbook and old_ws Worksheet"""
        message = ''
        wb = Workbook()
        active = wb.sheetnames[0]
        ws = wb.create_sheet(sheet_name, 0)
        wb.remove(wb[active])
        ws.freeze_panes = 'B2'
        old_ws = None
        old_wb = None
        if os.path.isfile(xls_path):
            old_wb = openpyxl.load_workbook(filename=xls_path, data_only=True)
            if sheet_name in old_wb:
                old_ws = old_wb[sheet_name]
            else:
                message = f'Error: {sheet_name} not found in {os.path.basename(xls_path)}.'
        alignment = Alignment(wrapText=True, vertical='center')
        return alignment, message, old_wb, old_ws, wb, ws
