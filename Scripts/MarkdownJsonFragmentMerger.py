import re
import os
from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.UserGuide import UsageGuide

class MarkdownJsonFragmentMerger(object):
    FRAGMENT_RE = re.compile('\\<OsduImportJSON\\>([\\S\\s]+)\\<\\/OsduImportJSON\\>')
    INLINE_LINK_RE = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')
    TAG_BGN = '<OsduImportJSON>'
    TAG_END = '</OsduImportJSON>'
    DETAILS_END = '</details>'
    MD_CODE = '```'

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
            with open(md_path, encoding=Constants.UTF8) as f:
                content = f.read()
            fragments = MarkdownJsonFragmentMerger.__extract_fragment_references(content)
            if fragments:
                new_content = MarkdownJsonFragmentMerger.__process(md_path, content, fragments)
                with open(md_path, "w", encoding=Constants.UTF8) as f:
                    f.write(new_content)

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
                json_path = os.path.join(md_dir, rel_path)
                if os.path.isfile(json_path):
                    with open(json_path, encoding=Constants.UTF8) as f:
                        json_content = f.read()
                        content = MarkdownJsonFragmentMerger.__insert_or_swap(content, value, json_content)
                break  # we only ever expect one
        return content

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
    print('\n'.join(MarkdownJsonFragmentMerger.all_markdowns_to_check_for_merging()))
    MarkdownJsonFragmentMerger().merge_json_fragments(
        '/Users/admin/Public/PyCharm/osdu-schema/Examples/WorkedExamples/ChronoStratigraphy/README.md')
    MarkdownJsonFragmentMerger().merge_json_fragments(
        '/Users/admin/Public/PyCharm/osdu-schema/Examples/WorkedExamples/GenericGeometries/README.md')
