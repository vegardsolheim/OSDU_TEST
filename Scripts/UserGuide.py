import copy
import os
import re
from typing import Tuple
from Scripts.Utility import Utility
from Scripts.Constants import Constants


class Header(object):
    def __init__(self, anchor: str, heading: str, level: int, original: str, file: str, full_path: str):
        self.anchor = anchor
        self.heading = heading
        self.level = level
        self.original = original
        self.file = file
        self.full_path = full_path

    def __str__(self):
        return '{} (Level:{})'.format(self.heading, str(self.level))

    def match_anchor(self, anchor: str):
        return self.anchor.endswith(anchor)

    @staticmethod
    def strip_number(anchor: str) -> str:
        parts = anchor.split('-')
        if parts[0].isnumeric():
            parts[0] = ''
        return '-'.join(parts)


class UsageGuide(object):
    USAGE_GUIDE = os.path.join(Constants.SCHEMA_ROOT, 'Guides', 'Chapters')
    GUIDE_TOC = os.path.join(Constants.SCHEMA_ROOT, 'Guides', 'README.md')
    INLINE_LINK_RE = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')
    TOC_ANCHOR = '<a name="TOC"></a>'
    GUIDE_TOC_TITLE = 'Schema Usage Guide Table of Contents'
    MD_LINK = '[{}]({})'

    def __init__(self):
        files = Utility.find_files([], self.USAGE_GUIDE, '*.md')
        sorted_files = sorted(files)
        self.base_names = [os.path.basename(f) for f in sorted_files]
        headers = self.__extract_all_headers(sorted_files)
        self.__create_table_of_contents(headers)
        for md_path in sorted_files:
            if os.path.isfile(md_path):
                self.__update_chapter_content(md_path, headers)

    def __update_chapter_content(self, md_path, headers):
        base_fn = os.path.basename(md_path)
        with open(md_path, encoding=Constants.UTF8) as f:
            content = f.read()
        to_swap = self.__determine_links_to_swap(base_fn, content, headers)
        if to_swap:
            for swap in to_swap:
                content = content.replace(swap[0], swap[1])
        lines = content.split('\n')
        rewrite, lines = self.__update_header_and_footers(md_path, headers, lines)
        if rewrite or to_swap:
            Utility.save_md(lines, md_path)

    def __update_header_and_footers(self, md_path: str, headers: list, lines: list) -> Tuple[bool, list]:
        changed = False
        link_to_guide_toc, link_to_next, link_to_previous = self.__determine_previous_next_chapter_links(md_path,
                                                                                                         headers)
        new_lines = copy.deepcopy(lines)
        for i, line in enumerate(lines):
            if line.startswith(self.TOC_ANCHOR):
                new_toc_anchor = '{} {}'.format(self.TOC_ANCHOR, link_to_previous)
                if new_toc_anchor != line:
                    new_lines[i] = new_toc_anchor
                    changed = True
                break
        idx = -1
        for i in range(len(lines) - 1, 0, -1):
            if lines[i].startswith('## Links'):
                idx = i + 2
                break
        if idx == -1:
            return changed, new_lines
        new_lines[idx] = '1. Return to the [Beginning of the Chapter](#TOC)'
        changed = changed or lines[idx] != new_lines[idx]
        idx += 1
        new_lines[idx] = '2. {}'.format(link_to_next)
        changed = changed or lines[idx] != new_lines[idx]
        idx += 1
        new_lines[idx] = '3. Browse to the {}'.format(link_to_guide_toc)
        changed = changed or lines[idx] != new_lines[idx]
        return changed, new_lines

    def __determine_previous_next_chapter_links(self, md_path: str, headers: list) -> Tuple[str, str, str]:
        base_name = os.path.basename(md_path)
        rel_path = Utility.get_relative_path(self.GUIDE_TOC, os.path.dirname(md_path))
        link_to_guide_toc = self.MD_LINK.format(self.GUIDE_TOC_TITLE, rel_path)
        idx = self.base_names.index(base_name)
        if idx == 0:
            link_to_previous = link_to_guide_toc
            look_for = os.path.basename(self.base_names[idx + 1])
            next_title, next_md = self.__get_title_and_full_path(headers, look_for)
            rel_path = Utility.get_relative_path(next_md, os.path.dirname(md_path))
            link_to_next = 'Next Chapter: ' + self.MD_LINK.format(next_title, rel_path)
        elif idx == len(self.base_names) - 1:
            look_for = os.path.basename(self.base_names[idx - 1])
            previous_title, previous_md = self.__get_title_and_full_path(headers, look_for)
            rel_path = Utility.get_relative_path(previous_md, os.path.dirname(md_path))
            link_to_previous = 'Previous Chapter: ' + self.MD_LINK.format(previous_title, rel_path)
            link_to_next = link_to_guide_toc
        else:
            look_for = os.path.basename(self.base_names[idx - 1])
            previous_title, previous_md = self.__get_title_and_full_path(headers, look_for)
            look_for = os.path.basename(self.base_names[idx + 1])
            next_title, next_md = self.__get_title_and_full_path(headers, look_for)
            rel_path = Utility.get_relative_path(previous_md, os.path.dirname(md_path))
            link_to_previous = 'Previous Chapter: ' + self.MD_LINK.format(previous_title, rel_path)
            rel_path = Utility.get_relative_path(next_md, os.path.dirname(md_path))
            link_to_next = 'Next Chapter: ' + self.MD_LINK.format(next_title, rel_path)
        return link_to_guide_toc, link_to_next, link_to_previous

    @staticmethod
    def __get_title_and_full_path(headers: list, md_file) -> Tuple[str, str]:
        for header in headers:
            if header.file == md_file and header.level == 1:
                return header.heading, header.full_path
        return 'Error, no level 1 title found in chapter', ''

    def __create_table_of_contents(self, headers: list):
        toc_file_path = os.path.dirname(self.GUIDE_TOC)
        toc = [
            '![TitleImage.png](Chapters/Illustrations/01/TitleImage.png)', '',
            '# Schema Usage Guide', '',
            '## Table of Contents', ''
        ]
        for header in headers:
            rel_path = Utility.get_relative_path(header.full_path, toc_file_path)
            toc.append('{}* [{}]({}#{})'.format((header.level - 1) * '  ', header.heading, rel_path, header.anchor))
        toc.extend([
            '',
            '# Appendix', '',
            '* [Migration Guides](./MigrationGuides/README.md) <br>',
            '  The migration guides describe the recommended procedures to upgrade existing records to newer ',
            '  schema versions. They are ordered by milestone.'
        ])
        Utility.save_md(toc, self.GUIDE_TOC)

    def __determine_links_to_swap(self, base_file_name: str, content: str, headers: list) -> list:
        links = dict(self.INLINE_LINK_RE.findall(content))
        to_swap = []
        for key, value in links.items():
            if '#' in value and value != '#TOC':
                fn = value.split('#')[0]
                if fn.endswith('.md'):
                    fn = os.path.basename(fn)
                anchor = value.split('#')[-1]
                anchor_wo = Header.strip_number(anchor)
                for header in headers:
                    if header.match_anchor(anchor_wo):
                        n_value = value.replace(anchor, header.anchor)
                        o_lnk = self.MD_LINK.format(key, value)
                        n_lnk = self.MD_LINK.format(header.heading, n_value)
                        if o_lnk != n_lnk:
                            to_swap.append([o_lnk, n_lnk])
        for header in headers:
            if header.file == base_file_name:
                full_header = '{} {}'.format(header.level * '#', header.heading)
                if header.original != full_header:
                    to_swap.append([header.original, full_header])
        return to_swap

    def __extract_all_headers(self, sorted_files: list) -> list:
        headers = []
        for md_path in sorted_files:
            if os.path.isfile(md_path):
                chapter_no = int(os.path.basename(md_path).split('-')[0])
                with open(md_path, encoding=Constants.UTF8) as f:
                    content = f.read()
                headers.extend(self.__extract_headers(content.split('\n'), md_path, chapter_no))
        return headers

    @staticmethod
    def __extract_headers(lines: list, file: str, c_no: int) -> list:
        headers = []
        level_count = [c_no]
        for line in lines:
            if isinstance(line, str) and line.startswith('#'):
                level = line.count('#')
                title_ps = line.replace('#', '').split()
                if title_ps[0][0].isnumeric() or (title_ps[0][0] == '*' and title_ps[0][1].isnumeric()):
                    title = ' '.join(title_ps[1:])
                else:
                    title = ' '.join(title_ps)
                if title == '' or line.startswith('## Links'):
                    continue
                title = UsageGuide.__clean_decorators(title)
                ch_count = UsageGuide.__increment(level, level_count)
                anchor = title
                for decorator in ['(', ')', '{', '}', '[', ')', '/']:
                    anchor = anchor.replace(decorator, '')
                parts = [t.lower() for t in anchor.split()]
                anchor = '{}-{}'.format(ch_count.replace('.', ''), '-'.join(parts))
                header = '{} {}'.format(ch_count, title)
                headers.append(Header(anchor, header, level, line, os.path.basename(file), file))
        return headers

    @staticmethod
    def __clean_decorators(title: str) -> str:
        for decorator in ['*', '*', '_', '*', '*']:
            if title.startswith(decorator) and title.endswith(decorator):
                title = title[1:-1]
        return title

    @staticmethod
    def __increment(level: int, level_count: list) -> str:
        while level > len(level_count):
            level_count.append(0)
        for l in range(level, len(level_count)):
            level_count[l] = 0
        if level > 1:
            level_count[level - 1] += 1
        parts = []
        for c in level_count:
            if c > 0:
                parts.append(str(c))
            else:
                break
        return '.'.join(parts)


if __name__ == '__main__':
    UsageGuide()
