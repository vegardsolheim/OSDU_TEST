import re
import os
import json
from typing import Union
from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.UserGuide import UsageGuide
from Scripts.Logger import Logger


class MarkdownJsonFragmentMerger(object):
    FRAGMENT_RE = re.compile('\\<OsduImportJSON\\>([\\S\\s]+)\\<\\/OsduImportJSON\\>')
    INLINE_LINK_RE = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')
    TAG_BGN = '<OsduImportJSON>'
    TAG_END = '</OsduImportJSON>'
    DETAILS_END = '</details>'
    MD_CODE = '```'
    __CURRENT_MD = ''
    __ONLY = 'only.'

    def __init__(self):
        pass  # all static

    @staticmethod
    def all_markdowns_to_check_for_merging() -> list:
        markdowns = Utility.find_files(Constants.WORKED_EXAMPLES_FOLDER, Constants.SCHEMA_ROOT, '*.md')
        markdowns.extend(Utility.find_files(Constants.MIGRATION_FOLDER, Constants.SCHEMA_ROOT, '*.md'))
        markdowns.extend(Utility.find_files(UsageGuide.GUIDE_CHAPTERS, Constants.SCHEMA_ROOT, '*.md'))
        markdowns.extend(Utility.find_files([Constants.OSDU_STANDARD_RECORDS], Constants.SCHEMA_ROOT, '*.md'))
        return markdowns

    @staticmethod
    def merge_json_fragments(md_path: str):
        if os.path.isfile(md_path):
            MarkdownJsonFragmentMerger.__CURRENT_MD = md_path
            content = '\n'.join(Utility.load_md(md_path))
            if fragments := MarkdownJsonFragmentMerger.__extract_fragment_references(content):
                new_content = MarkdownJsonFragmentMerger.__process(md_path, content, fragments)
                Utility.save_md(new_content.split('\n'), md_path)
        MarkdownJsonFragmentMerger.__CURRENT_MD = ''

    @staticmethod
    def __extract_fragment_references(content: str) -> list:
        result = []
        blocks = content.split(MarkdownJsonFragmentMerger.DETAILS_END)
        for block in blocks:
            if fragments := MarkdownJsonFragmentMerger.FRAGMENT_RE.findall(block):
                result.append(fragments[0])
        return result

    @staticmethod
    def __process(md_path: str, content: str, fragment_specs: list) -> str:
        md_dir = os.path.dirname(md_path)
        for value in fragment_specs:
            links = list(MarkdownJsonFragmentMerger.INLINE_LINK_RE.findall(value))
            for title, rel_path in links:
                file_path = rel_path.split('#')[0]
                cum_path = None if rel_path.count('#') == 0 else rel_path.split('#')[-1]
                json_path = os.path.join(md_dir, file_path)
                if os.path.isfile(json_path):
                    with open(json_path, encoding=Constants.UTF8) as f:
                        json_content = f.read()
                        json_content = MarkdownJsonFragmentMerger.__clip_fragment(json_content, cum_path)
                        content = MarkdownJsonFragmentMerger.__insert_or_swap(content, value, json_content)
                break  # we only ever expect one
        return content

    @staticmethod
    def __clip_fragment(content: str, cumulative_path: Union[str, None]) -> str:
        if cumulative_path is None:
            return content
        try:
            json_content = json.loads(content)
            excerpt = MarkdownJsonFragmentMerger.__extract_mandatory_system_properties(json_content, cumulative_path)
            some_json = MarkdownJsonFragmentMerger.__recursive_extract(json_content, cumulative_path)
            for k, v in some_json.items():
                excerpt[k] = v
            return json.dumps(excerpt, indent=2)
        except (IndexError, ValueError) as err:
            Logger.log_error_or_warning(f'Error in {MarkdownJsonFragmentMerger.__CURRENT_MD}:  {str(err)}')

            return content

    @staticmethod
    def __extract_mandatory_system_properties(json_content: dict, cumulative_path: str) -> dict:
        if cumulative_path.startswith(MarkdownJsonFragmentMerger.__ONLY):
            return {}
        result = {}
        for key in ['id', 'kind', 'data', 'acl', 'legal']:
            if key in json_content and not cumulative_path.startswith(key) and key != 'data':
                result[key] = json_content[key]
            elif key == 'data':
                result[key] = {}
        return result

    @staticmethod
    def __recursive_extract(some_json: dict, cumulative_path: str) -> Union[dict, list]:
        if cumulative_path.startswith(MarkdownJsonFragmentMerger.__ONLY):
            cumulative_path = cumulative_path[len(MarkdownJsonFragmentMerger.__ONLY):]
        address_block = MarkdownJsonFragmentMerger.__split_first_address_part(cumulative_path)
        addresses = MarkdownJsonFragmentMerger.__multi_address(address_block)
        final_result = {}
        for address in addresses:
            rest = cumulative_path.split(address, 1)[1]
            rest = rest.split('.', 1)[1] if '.' in rest else None
            array = '[' in address and ']' in address
            if array:
                n_address = address.split('[')[0]
                js = MarkdownJsonFragmentMerger.__extract_from_list_or_dict(some_json, n_address)
                if '[]' not in address:  # [] means: take all elements in the array, so here only take one
                    idx_as_string = address.split('[')[1].split(']')[0]
                    if idx_as_string.isdecimal():
                        idx = int(address.split('[')[1].split(']')[0])
                        if isinstance(js, list):
                            js = [js[idx]]
                    else:
                        js = MarkdownJsonFragmentMerger.__extract_from_list_by_property_value(js, idx_as_string)
                address = n_address
            else:
                js = MarkdownJsonFragmentMerger.__extract_from_list_or_dict(some_json, address)
            if rest is not None:
                js = MarkdownJsonFragmentMerger.__recursive_extract(js, rest)
            if address in final_result and isinstance(final_result[address], list):
                final_result[address].extend(js)
            else:
                final_result[address] = js
        return final_result

    @staticmethod
    def __extract_from_list_by_property_value(some_json: Union[list, dict], property_spec: str) -> Union[list, dict]:
        if isinstance(some_json, list):
            key = property_spec.split('=')[0]
            value_to_match = property_spec.split('=')[1]
            for member in some_json:
                if member.get(key, '') == value_to_match:
                    return [member]
        elif isinstance(some_json, dict) and property_spec in some_json:
            return {property_spec: some_json[property_spec]}
        return some_json

    @staticmethod
    def __split_first_address_part(cumulative_path: str) -> str:
        address = cumulative_path.split('.', 1)[0]
        if '=' in cumulative_path and \
                '.' in cumulative_path and \
                '[' in cumulative_path and \
                ']' in cumulative_path and \
                cumulative_path.index('.') > cumulative_path.index('[') :
            # this is a query, which can contain other dots as part of the query
            address = cumulative_path[:cumulative_path.index(']') + 1]
        return address

    @staticmethod
    def __multi_address(address: str) -> list:
        return address.split('|')

    @staticmethod
    def __extract_from_list_or_dict(some_json: Union[dict, list], address: str) -> dict:
        return (
            some_json[0].get(address, {})
            if isinstance(some_json, list)
            else some_json.get(address, {})
        )

    @staticmethod
    def __insert_or_swap(content: str, link: str, json_content: str) -> str:
        search = MarkdownJsonFragmentMerger.TAG_BGN + link + MarkdownJsonFragmentMerger.TAG_END

        parts = content.split(search)
        if len(parts) == 2 and MarkdownJsonFragmentMerger.DETAILS_END in parts[-1]:
            details = parts[1].split(MarkdownJsonFragmentMerger.DETAILS_END)
            inside = details[0]
            if MarkdownJsonFragmentMerger.MD_CODE in inside:
                blocks = inside.split(MarkdownJsonFragmentMerger.MD_CODE)
                if len(blocks) != 3:
                    return content
                blocks[1] = f'json\n{json_content}\n'
                inside = MarkdownJsonFragmentMerger.MD_CODE.join(blocks)
            else:
                inside = f'\n\n{MarkdownJsonFragmentMerger.MD_CODE}json\n{json_content}' \
                         f'\n{MarkdownJsonFragmentMerger.MD_CODE}\n'
            details[0] = inside
            parts[1] = MarkdownJsonFragmentMerger.DETAILS_END.join(details)
            return search.join(parts)
        else:
            Logger.log_error_or_warning(f'Error: Duplicate OsduImportJSON instructions: {search}')

        return content


if __name__ == '__main__':
    MarkdownJsonFragmentMerger().merge_json_fragments(
        '/Users/admin/Public/PyCharm/osdu-schema/Guides/Chapters/04-FrameOfReference.md')
