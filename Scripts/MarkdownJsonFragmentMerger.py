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
        markdowns.extend(Utility.find_files(UsageGuide.GUIDE_CHAPTERS, Constants.SCHEMA_ROOT, '*.md'))
        return markdowns

    @staticmethod
    def merge_json_fragments(md_path: str):
        if os.path.isfile(md_path):
            MarkdownJsonFragmentMerger.__CURRENT_MD = md_path
            with open(md_path, encoding=Constants.UTF8) as f:
                content = f.read()
            fragments = MarkdownJsonFragmentMerger.__extract_fragment_references(content)
            if fragments:
                new_content = MarkdownJsonFragmentMerger.__process(md_path, content, fragments)
                with open(md_path, "w", encoding=Constants.UTF8) as f:
                    f.write(new_content)
        MarkdownJsonFragmentMerger.__CURRENT_MD = ''

    @staticmethod
    def __extract_fragment_references(content: str) -> list:
        result = []
        blocks = content.split(MarkdownJsonFragmentMerger.DETAILS_END)
        for block in blocks:
            fragments = MarkdownJsonFragmentMerger.FRAGMENT_RE.findall(block)
            if fragments:
                result.append(fragments[0])
        return result

    @staticmethod
    def __process(md_path: str, content: str, fragment_specs: list) -> str:
        md_dir = os.path.dirname(md_path)
        for value in fragment_specs:
            link = dict(MarkdownJsonFragmentMerger.INLINE_LINK_RE.findall(value))
            for title, rel_path in link.items():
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
        except (json.JSONDecodeError, IndexError, ValueError) as err:
            Logger.log_error_or_warning('Error in {}:  {}'.format(MarkdownJsonFragmentMerger.__CURRENT_MD, str(err)))
            return content

    @staticmethod
    def __extract_mandatory_system_properties(json_content: dict, cumulative_path: str) -> dict:
        de_clutter = cumulative_path.startswith(MarkdownJsonFragmentMerger.__ONLY)
        if de_clutter:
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
        address_block = cumulative_path.split('.', 1)[0]
        addresses = MarkdownJsonFragmentMerger.__multi_address(address_block)
        final_result = {}
        for address in addresses:
            rest = cumulative_path.split('.', 1)[1] if '.' in cumulative_path else None
            array = '[' in address and ']' in address
            if array:
                n_address = address.split('[')[0]
                js = MarkdownJsonFragmentMerger.__extract_from_list_or_dict(some_json, n_address)
                if '[]' not in address:
                    idx = int(address.split('[')[1].split(']')[0])
                    if isinstance(js, list):
                        js = [js[idx]]
                address = n_address
            else:
                js = MarkdownJsonFragmentMerger.__extract_from_list_or_dict(some_json, address)
            if rest is not None:
                js = MarkdownJsonFragmentMerger.__recursive_extract(js, rest)
            final_result[address] = js
        return final_result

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
                    return content  # unchanged
                blocks[1] = 'json\n{}\n'.format(json_content)
                inside = MarkdownJsonFragmentMerger.MD_CODE.join(blocks)
            else:
                inside = '\n\n{}json\n{}\n{}\n'.format(MarkdownJsonFragmentMerger.MD_CODE, json_content,
                                                       MarkdownJsonFragmentMerger.MD_CODE)
            details[0] = inside
            parts[1] = MarkdownJsonFragmentMerger.DETAILS_END.join(details)
            return search.join(parts)
        return content  # unchanged


if __name__ == '__main__':
    MarkdownJsonFragmentMerger().merge_json_fragments(
        '/Users/admin/Public/PyCharm/osdu-schema/Examples/WorkedExamples/WellLog.1.1.0/README.md')
    MarkdownJsonFragmentMerger().merge_json_fragments(
        '/Users/admin/Public/PyCharm/osdu-schema/Examples/WorkedExamples/ChronoStratigraphy/README.md')
    MarkdownJsonFragmentMerger().merge_json_fragments(
        '/Users/admin/Public/PyCharm/osdu-schema/Examples/WorkedExamples/GenericGeometries/README.md')
