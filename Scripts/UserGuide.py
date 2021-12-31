import os
import re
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

    def __init__(self):
        files = Utility.find_files([], self.USAGE_GUIDE, '*.md')
        sorted_files = sorted(files)
        base_names = [os.path.basename(f) for f in files]
        headers = self.__extract_all_headers(sorted_files)
        toc = self.__create_table_of_contents(headers)
        for md_path in sorted_files:
            if os.path.isfile(md_path):
                base_fn = os.path.basename(md_path)
                with open(md_path, encoding=Constants.UTF8) as f:
                    content = f.read()
                to_swap = self.__determine_links_to_swap(base_fn, content, headers)
                if to_swap:
                    for swap in to_swap:
                        content = content.replace(swap[0], swap[1])
                    with open(md_path, "w", encoding=Constants.UTF8) as text_file:
                        text_file.writelines(content)

    def __create_table_of_contents(self, headers: list) -> list:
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
        Utility.save_md(toc, self.GUIDE_TOC + '.md')
        return toc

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
                        o_lnk = '[{}]({})'.format(key, value)
                        n_lnk = '[{}]({})'.format(header.heading, n_value)
                        if o_lnk != n_lnk:
                            to_swap.append([o_lnk, n_lnk])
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
        level_count = [c_no, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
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
                for decorator in ['(', ')', '{', '}', '[', ')']:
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
        if level > len(level_count):
            return ''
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
