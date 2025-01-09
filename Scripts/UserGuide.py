import copy
import os
import re
import pathlib
import openpyxl
import warnings
import csv
import requests
from typing import Tuple, Union
from Scripts.Utility import Utility
from Scripts.Constants import Constants
from Scripts.Logger import Logger
from Scripts.EntityTypeToMarkdown import EntityTypeToMarkdown
from Scripts.Progress import Progress


class Header(object):
    def __init__(self, anchor: str, heading: str, level: int, original: str, file: str, full_path: str):
        self.anchor = anchor
        self.heading = heading
        self.level = level
        self.original = original
        self.file = file
        self.full_path = full_path

    def __str__(self):
        return f'{self.heading} (Level:{str(self.level)})'

    def match_anchor(self, anchor: str):
        return self.__strip_leading_digits(self.anchor) == self.__strip_leading_digits(anchor)

    @staticmethod
    def __strip_leading_digits(anchor: str) -> str:
        if not anchor:
            return anchor
        while (anchor[0].isnumeric() and len(anchor) > 1):
            anchor = anchor[1:]
        return anchor

    @staticmethod
    def strip_number(anchor: str) -> str:
        parts = anchor.split('-')
        if parts[0].lower() == 'appendix':
            parts[2] = ''
            return '-'.join(parts[2:])
        else:
            if parts[0].isnumeric():
                parts[0] = ''
            return '-'.join(parts)


class UsageGuide(object):
    GUIDE_CHAPTERS = ['Guides', 'Chapters']
    USAGE_GUIDE = os.path.join(Constants.SCHEMA_ROOT, *GUIDE_CHAPTERS)
    GUIDE_TOC = os.path.join(Constants.SCHEMA_ROOT, GUIDE_CHAPTERS[0], Constants.README_MD)
    INLINE_LINK_RE = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')
    TOC_ANCHOR = '<a name="TOC"></a>'
    GUIDE_TOC_TITLE = 'Schema Usage Guide Table of Contents'
    MD_LINK = '[{}]({})'
    LINKS = '## Links'

    def __init__(self, files: Union[list[str], None] = None):
        self.__toc_link_to_chapter_name = {}
        if not files:
            files = UsageGuide.all_guide_mds()
        sorted_files = sorted(files)
        self.base_names = [os.path.basename(f) for f in sorted_files]
        headers = self.__extract_all_headers(sorted_files)
        self.__create_table_of_contents(headers)
        for md_path in sorted_files:
            if os.path.isfile(md_path):
                self.__update_chapter_content(md_path, headers)
            Progress.increment_guides_examples()

    @staticmethod
    def all_guide_mds() -> list[str]:
        return Utility.find_files([], UsageGuide.USAGE_GUIDE, '*.md')

    def __update_chapter_content(self, md_path, headers):
        base_fn = os.path.basename(md_path)
        content = '\n'.join(Utility.load_md(md_path))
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
        header_found = False
        new_toc_anchor = f'{self.TOC_ANCHOR} {link_to_previous}'
        new_lines = copy.deepcopy(lines)
        for i, line in enumerate(lines):
            if line.startswith(self.TOC_ANCHOR):
                header_found = True
                if new_toc_anchor != line:
                    new_lines[i] = new_toc_anchor
                    changed = True
                break
        idx = next((i + 2 for i in range(len(lines) - 1, 0, -1) if lines[i].startswith(self.LINKS)), -1)

        if idx == -1:
            new_lines.extend(['', '---', '', self.LINKS, ''])
            idx = len(new_lines)
        chg, idx = self.__add_footer_line(new_lines, idx, '1. Return to the [Beginning of the Chapter](#TOC)')
        changed = changed or chg
        chg, idx = self.__add_footer_line(new_lines, idx, f'2. {link_to_next}')
        changed = changed or chg
        chg, idx = self.__add_footer_line(new_lines, idx, f'3. Browse to the {link_to_guide_toc}')

        changed = changed or chg
        if not header_found:
            if 'Glossary' in md_path:
                new_lines = [new_toc_anchor, ''] + new_lines
            else:
                new_lines = [new_toc_anchor, '', '[[_TOC_]]', ''] + new_lines
            changed = True
        return changed, new_lines

    @staticmethod
    def __add_footer_line(lines: list, idx: int, line_to_add_or_update) -> Tuple[bool, int]:
        if idx >= len(lines):
            lines.append(line_to_add_or_update)
            changed = True
        else:
            changed = line_to_add_or_update != lines[idx]
            lines[idx] = line_to_add_or_update
        return changed, idx + 1

    def __determine_previous_next_chapter_links(self, md_path: str, headers: list) -> Tuple[str, str, str]:
        base_name = os.path.basename(md_path)
        rel_path = Utility.get_relative_path(self.GUIDE_TOC, os.path.dirname(md_path))
        link_to_guide_toc = self.MD_LINK.format(self.GUIDE_TOC_TITLE, pathlib.Path(rel_path).as_posix())
        idx = self.base_names.index(base_name)
        if idx == 0:
            link_to_previous = link_to_guide_toc
            look_for = os.path.basename(self.base_names[idx + 1])
            next_title, next_md = self.__get_title_and_full_path(headers, look_for)
            rel_path = Utility.get_relative_path(next_md, os.path.dirname(md_path))
            link_to_next = f'Next Chapter: {self.MD_LINK.format(next_title, pathlib.Path(rel_path).as_posix())}'

        elif idx == len(self.base_names) - 1:
            look_for = os.path.basename(self.base_names[idx - 1])
            previous_title, previous_md = self.__get_title_and_full_path(headers, look_for)
            rel_path = Utility.get_relative_path(previous_md, os.path.dirname(md_path))
            link_to_previous = f'Previous Chapter: {self.MD_LINK.format(previous_title, pathlib.Path(rel_path).as_posix())}'

            link_to_next = link_to_guide_toc
        else:
            look_for = os.path.basename(self.base_names[idx - 1])
            previous_title, previous_md = self.__get_title_and_full_path(headers, look_for)
            look_for = os.path.basename(self.base_names[idx + 1])
            next_title, next_md = self.__get_title_and_full_path(headers, look_for)
            rel_path = Utility.get_relative_path(previous_md, os.path.dirname(md_path)) if previous_md else ''
            link_to_previous = f'Previous Chapter: {self.MD_LINK.format(previous_title, pathlib.Path(rel_path).as_posix())}'
            if not previous_md:
                Logger.log_error_or_warning(previous_title)
            rel_path = Utility.get_relative_path(next_md, os.path.dirname(md_path)) if next_md else ''
            link_to_next = f'Next Chapter: {self.MD_LINK.format(next_title, pathlib.Path(rel_path).as_posix())}'
            if not next_md:
                Logger.log_error_or_warning(next_title)
        return link_to_guide_toc, link_to_next, link_to_previous

    @staticmethod
    def __get_title_and_full_path(headers: list, md_file) -> Tuple[str, str]:
        return next(
            ((header.heading, header.full_path) for header in headers if header.file == md_file and header.level == 1),
            (f'Error, no level 1 title found in chapter {md_file}', '')
        )

    def __create_table_of_contents(self, headers: list):
        toc_file_path = os.path.dirname(self.GUIDE_TOC)
        toc = [
            '![TitleImage.png](Chapters/Illustrations/01/TitleImage.png)', '',
            '# Schema Usage Guide', '',
            '## Table of Contents', ''
        ]
        for header in headers:
            rel_path = pathlib.Path(Utility.get_relative_path(header.full_path, toc_file_path)).as_posix()
            toc.append(f"{(header.level - 1) * '  '}* [{header.heading}]({rel_path}#{header.anchor})")
            if header.level == 1:
                self.__toc_link_to_chapter_name[f'{os.path.basename(header.full_path)}'] = header.heading
            self.__toc_link_to_chapter_name[f'{os.path.basename(header.full_path)}#{header.anchor}'] = header.heading

        toc.extend([
            '',
            '# Appendix', '',
            '* [Migration Guides](./MigrationGuides/README.md) <br>',
            '  The migration guides describe the recommended procedures to upgrade existing records to newer ',
            '  schema versions. They are ordered by milestone.'
        ])
        Utility.save_md(toc, self.GUIDE_TOC)

    def __determine_links_to_swap(self, base_file_name: str, content: str, headers: list) -> list:
        links = list(self.INLINE_LINK_RE.findall(content))
        to_swap = []
        for key, value in links:
            if '#' in value and value != '#TOC':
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
                full_header = f"{header.level * '#'} {header.heading}"
                if header.original != full_header:
                    to_swap.append([header.original, full_header])
        return to_swap

    def __extract_all_headers(self, sorted_files: list) -> list:
        headers = []
        for md_path in sorted_files:
            if os.path.isfile(md_path):
                chapter_no = int(os.path.basename(md_path).split('-')[0])
                lines = Utility.load_md(md_path)
                headers.extend(self.__extract_headers(lines, md_path, chapter_no))
        return headers

    def toc_link_to_chapter_name(self, toc_link: str) -> Union[str, None]:
        return self.__toc_link_to_chapter_name.get(toc_link)

    @staticmethod
    def __extract_headers(lines: list, file: str, c_no: int) -> list:
        skip_sub_chapter_no = False
        headers = []
        level_count = [c_no]
        for line in lines:
            if isinstance(line, str) and line.startswith('#'):
                level = line.count('#')
                skip_sub_chapter_no = skip_sub_chapter_no or (level == 1 and c_no == 91)
                title_ps = line.replace('#', '').split()
                if title_ps[0][0].isnumeric() or (title_ps[0][0] == '*' and title_ps[0][1].isnumeric()):
                    title = ' '.join(title_ps[1:])
                elif title_ps[0] == 'Appendix':
                    title = ' '.join(title_ps[2:])
                else:
                    title = ' '.join(title_ps)
                if title == '' or line.startswith(UsageGuide.LINKS):
                    continue
                title = UsageGuide.__clean_decorators(title)
                ch_count = UsageGuide.__increment(level, level_count, skip_sub_chapter_no, file)
                anchor = ValidateHyperLinks.clean_anchor(title)
                parts = [t.lower() for t in anchor.split()]
                if ch_count != '':
                    ch_count_anchor = '-'.join([t.lower() for t in ch_count.split()])
                    anchor = f"{ch_count_anchor.replace('.', '')}-{'-'.join(parts)}"
                    header = f'{ch_count} {title}'
                else:
                    anchor = '-'.join(parts)
                    header = title
                headers.append(Header(anchor, header, level, line, os.path.basename(file), file))
        return headers

    @staticmethod
    def __clean_decorators(title: str) -> str:
        for decorator in ['*', '*', '_', '*', '*']:
            if title.startswith(decorator) and title.endswith(decorator):
                title = title[1:-1]
        return title

    @staticmethod
    def __increment(level: int, level_count: list, skip_sub_chapter_no: bool, file: str) -> str:
        if skip_sub_chapter_no and level > 1:
            return ''
        err = False
        while level > len(level_count):
            level_count.append(0)
        for lvl in range(level, len(level_count)):
            level_count[lvl] = 0
        if level > 1:
            level_count[level - 1] += 1
        parts = []
        for i, c in enumerate(level_count):
            if i == 0 and c >= 90:
                parts.append(f'Appendix {chr(65 + c - 90)}')
            elif i == 0 or c > 0:
                parts.append(str(c))
            elif c == 0 and i != level:
                parts.append(str(c))
                err = True
            else:
                break
        value = '.'.join(parts)
        if err:
            Logger.log_error_or_warning(f'Warning: skipped a header level, check {file} chapter {value}')
        return value


class GlossaryItem(object):
    SYNONYM_KIND = 'Synonym'
    MAPPING_KIND_CODE = 'Mapping'
    PRP = {'Term': '__term',
           'MappingKind': '__mapping_kind',
           'OSDU-Entities': '__osdu_entities',
           'Explanation': '__explanation',
           'SeeAlso': '__see_also',
           'RelatedObjects': '__related_objects',
           'UsageGuideLinks': '__usage_guide_links'}
    __FILE_TO_CHAPTER_NAMES = None

    def __init__(self, properties: dict, usage_guide: UsageGuide):
        self.__usage_guide = usage_guide
        GlossaryItem.__FILE_TO_CHAPTER_NAMES = Glossary.get_guide_chapters()
        for k, v in properties.items():
            if k in self.PRP:
                if isinstance(v, str):
                    v = v.replace('\r\n', '\n')  # Windows text file exception
                    if v.endswith('\n'):
                        v = v[:-1] + '<br>'  # preserve this line break
                self.__setattr__(self.PRP[k], v)

    def term(self) -> Union[str, None]:
        try:
            return self.__getattribute__(self.PRP['Term'])
        except AttributeError:
            return None

    def mapping_kind(self) -> Union[str, None]:
        try:
            return self.__getattribute__(self.PRP['MappingKind'])
        except AttributeError:
            return 'Synonym'

    def osdu_entities(self) -> Union[str, None]:
        try:
            return self.__getattribute__(self.PRP['OSDU-Entities'])
        except AttributeError:
            return None

    def explanation(self) -> Union[str, None]:
        try:
            return self.__getattribute__(self.PRP['Explanation'])
        except AttributeError:
            return None

    def see_also(self) -> Union[str, None]:
        try:
            return self.__getattribute__(self.PRP['SeeAlso'])
        except AttributeError:
            return None

    def related_objects(self) -> Union[str, None]:
        try:
            return self.__getattribute__(self.PRP['RelatedObjects'])
        except AttributeError:
            return None

    def usage_guide_links(self) -> Union[str, None]:
        try:
            return self.__getattribute__(self.PRP['UsageGuideLinks'])
        except AttributeError:
            return None

    def get_link(self) -> Union[str, None]:
        references = []
        if self.see_also() is not None:
            target = '#' + '-'.join(ValidateHyperLinks.clean_anchor(self.see_also()).split())
            references.append(f'&rarr; _See also_ {UsageGuide.MD_LINK.format(self.see_also(), target)}.')
        if self.usage_guide_links() is not None:
            md_links = []
            for item in self.usage_guide_links().split():
                md_base_name = item.split('#', 1)[0]  # get the md filename
                chapter = self.__usage_guide.toc_link_to_chapter_name(item)
                md_full_path = GlossaryItem.__FILE_TO_CHAPTER_NAMES.get(md_base_name)
                if md_full_path and chapter:
                    rel_path = Utility.get_relative_path(md_full_path, os.path.dirname(Glossary.GLOSSARY_PATH))
                    rel_path = f'{pathlib.Path(rel_path).as_posix()}#{item.split("#", 1)[-1]}'
                    md_links.append(UsageGuide.MD_LINK.format(chapter, rel_path))
            if md_links:
                references.append(f"&rarr; _Schema Usage Guide:_ {', '.join(md_links)}")

        if self.related_objects() is not None:
            md_links = []
            for item in self.related_objects().split():
                md = Glossary.MD_KIND_LOOKUP.entity_md.get(item)
                if md is not None:
                    parts = item.split(Constants.SEPARATOR_UNESCAPED)
                    if parts[0] in Constants.NO_SYSTEM_PROPERTIES_GROUP_TYPES:
                        name = parts[-1]
                    else:
                        name = item
                    rel_path = Utility.get_relative_path(md, os.path.dirname(Glossary.GLOSSARY_PATH))
                    md_links.append(UsageGuide.MD_LINK.format(name, pathlib.Path(rel_path).as_posix()))
            if md_links:
                references.append(f"&rarr; _OSDU types/schemas:_ {', '.join(md_links)}")
        return '   <br>'.join(references) if references else None

    def __str__(self):
        return f'{str(self.term())} -> {str(self.explanation())}'


class Glossary(object):
    GLOSSARY_XLSX = ['_doc', 'GlossaryAndIndexResources', 'Glossary.xlsx']
    MAPPING_CSV = ['_doc', 'GlossaryAndIndexResources', 'EntitySynonymMapping.csv']
    GLOSSARY_DOC = ['Guides', 'Chapters', '91-Glossary.md']
    PREV_CHAPTER_MD = '90-References.md'
    NEXT_CHAPTER_MD = '92-Proposals.md'
    SHEET_NAME = 'Glossary'
    MD_KIND_LOOKUP = None
    GUIDE_CHAPTERS = None
    GLOSSARY_PATH = None
    LINK_TO_INDEX = '<LINK TO INDEX>'
    GROUP_TYPES = [Constants.DATASET_DATA_GROUP_TYPE, Constants.MASTER_DATA_GROUP_TYPE,
                   Constants.REFERENCE_DATA_GROUP_TYPE, Constants.WPC_GROUP_TYPE, Constants.WP_GROUP_TYPE]

    def __init__(self, usage_guide: UsageGuide):
        self.__usage_guide = usage_guide
        Glossary.MD_KIND_LOOKUP = EntityTypeToMarkdown()
        Glossary.GLOSSARY_PATH = os.path.join(Constants.SCHEMA_ROOT, *self.GLOSSARY_DOC)
        self.glossary_items = self.__read_glossary_xlsx()
        self.glossary_items.extend(self.__read_glossary_csv())
        self.glossary_items.extend(self.__entity_type_list())
        self.__create_glossary()

    def __create_glossary(self):
        lines = self.__get_header()
        toc_line = 'Quick Navigation: '
        terms = {}
        for glossary_item in self.glossary_items:
            if glossary_item.mapping_kind() == GlossaryItem.SYNONYM_KIND and \
                    glossary_item.explanation() is not None:
                items = terms.get(glossary_item.term(), [])
                parts = []
                if glossary_item.osdu_entities() is not None:
                    parts.append(f'({glossary_item.osdu_entities()})')
                parts.append(glossary_item.explanation())
                see_also = glossary_item.get_link()
                explanation = ' '.join(parts)
                if see_also is not None:
                    explanation = '\n  '.join([explanation, see_also])
                items.append(explanation)
                terms[glossary_item.term()] = items
        letter = ''
        for term in sorted(terms, key=str.casefold):
            if term.upper()[0] != letter:
                letter = term.upper()[0]
                toc_line += f" {UsageGuide.MD_LINK.format(letter, f'#{letter.lower()}')}"
                lines.extend(['', self.LINK_TO_INDEX, '', f'## {letter}', ''])
            indent = '  ' if len(terms[term]) > 1 else ''
            target = '-'.join(ValidateHyperLinks.clean_anchor(term).split())
            lines.append(f'<a name="{target}"></a>')
            if len(terms[term]) > 1:
                lines.append(f'* **{term}**')
                for item in terms[term]:
                    lines.extend(self.__add_a_single_item(term, item, indent))
            elif len(terms[term]) == 1:
                item = terms[term][0]
                lines.extend(self.__add_a_single_item(term, item, indent))
        toc_line += ' - [Top of Page](#TOC)'
        for i, line in enumerate(lines):
            lines[i] = lines[i].replace(self.LINK_TO_INDEX, toc_line)
        lines.extend(self.__get_footer())
        lines = self.__treat_line_breaks(lines)
        Utility.save_md(lines, self.GLOSSARY_PATH)

    @staticmethod
    def __treat_line_breaks(lines: list[str]) -> list[str]:
        new_lines = []
        for line in lines:
            new_lines.extend(re.split('[\n\r]', line))
        return new_lines

    @staticmethod
    def get_guide_chapters() -> dict:
        files = Utility.find_files(Glossary.GLOSSARY_DOC[:2], Constants.SCHEMA_ROOT, '*.md')
        return {os.path.basename(file): file for file in files}

    def __get_header(self) -> list:
        title = self.__usage_guide.toc_link_to_chapter_name(Glossary.PREV_CHAPTER_MD)
        prev_link = UsageGuide.MD_LINK.format(title, Glossary.PREV_CHAPTER_MD)
        this_chapter = f'# {self.__usage_guide.toc_link_to_chapter_name(Glossary.GLOSSARY_DOC[-1])}'
        return [f'<a name="TOC"></a> Previous Chapter: {prev_link}', '', this_chapter, '']

    def __get_footer(self) -> list:
        title = self.__usage_guide.toc_link_to_chapter_name(Glossary.NEXT_CHAPTER_MD)
        next_link = UsageGuide.MD_LINK.format(title, Glossary.NEXT_CHAPTER_MD)
        return ['', '---', '',
                '## Links', '',
                '1. Return to the [Beginning of the Chapter](#TOC)',
                f'2. Next Chapter: {next_link}',
                '3. Browse to the [Schema Usage Guide Table of Contents](../README.md)']

    @staticmethod
    def __add_a_single_item(term: str, explanation: str, indent: str) -> list:
        e_parts = explanation.split('\n')
        lines = []
        formatted = any(
            len(part.strip()) > 0
            and (part.strip()[0] == '*'
                 or part.strip()[0].isnumeric())
            for part in e_parts
        )
        if formatted:
            lines.append(f'* **{term}**<br>')
            lines.extend(f'{indent}  {part}' for part in e_parts)
        else:
            e_parts.insert(0, f'{indent}* **{term}**')
            prefix = '<br>\n  ' + indent
            lines.append(prefix.join(e_parts))
        return lines

    def __read_glossary_csv(self) -> list:
        items = []
        path = os.path.join(Constants.SCHEMA_ROOT, *self.MAPPING_CSV)
        with open(path, newline='', encoding=Constants.UTF8) as csvfile:
            csv_reader = csv.reader(csvfile)
            header = []
            for row in csv_reader:
                if not header:
                    header = row
                else:
                    record = {header[i]: v for i, v in enumerate(row)}
                    items.append(GlossaryItem(record, self.__usage_guide))
        return items

    def __entity_type_list(self) -> list:
        headers = ['Term', 'MappingKind', 'OSDU-Entities', 'Explanation', 'RelatedObjects', 'UsageGuideLinks']
        items = []
        for entity_version, js_path in Glossary.MD_KIND_LOOKUP.entity_json.items():
            key = entity_version.split(Constants.SEPARATOR_UNESCAPED)[-1]
            gt = os.path.basename(os.path.dirname(js_path))
            if not self.__ends_with_semantic_version(key) and gt in self.GROUP_TYPES:
                schema = Utility.load_json(js_path)
                if description := schema.get(Constants.DESCRIPTION):
                    if description.startswith(Constants.DEPRECATED):
                        continue
                    term = self.__beautify_type_name(key)
                    item = {headers[0]: term, headers[1]: 'Synonym',
                            headers[2]: f'OSDU entity type **{key}** in group-type {gt}',
                            headers[3]: f'Description: _{description.strip()}_',
                            headers[4]: f'{entity_version}',
                            headers[5]: None}
                    items.append(GlossaryItem(item, self.__usage_guide))
        return items

    @staticmethod
    def __ends_with_semantic_version(entity_version: str) -> bool:
        return entity_version.split('.')[-1].isnumeric()


    @staticmethod
    def __beautify_type_name(text: str) -> str:
        text = text.replace('.', '')
        words = re.sub(r'((?<=[a-z])[A-Z]|(?<!\A)[A-Z](?=[a-z]))', r' \1', text).split(' ')
        final = []
        for word in words:
            capitalized = True
            for c in word:
                capitalized = capitalized and c.capitalize() == c
            if capitalized:
                final.append(word)
            else:
                final.append(word.title())
        return ' '.join(final)

    def __read_glossary_xlsx(self) -> list:
        items = []
        path = os.path.join(Constants.SCHEMA_ROOT, *self.GLOSSARY_XLSX)
        warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')
        wb = openpyxl.load_workbook(filename=path, data_only=True)
        if self.SHEET_NAME in wb.sheetnames:
            header = {}
            ws = wb[self.SHEET_NAME]
            for row in ws.iter_rows():
                record = {}
                fill_header = not header
                for cell in row:
                    if fill_header:
                        header[cell.column] = cell.value
                        header[cell.value] = cell.column
                    elif cell.value is not None:
                        record[header[cell.column]] = cell.value
                if record:
                    items.append(GlossaryItem(record, self.__usage_guide))
        return items


class ValidateHyperLinks(object):
    SKIP = ['DefinitionOfDoneChecklist.md', 'GitLabBranches']

    def __init__(self):
        self.outgoings = {}
        self.anchors = {}
        self.externals = {}

    def __reload(self):
        self.outgoings = {}
        self.anchors = {}
        self.externals = {}
        files = Utility.find_files([], Constants.SCHEMA_ROOT, '*.md')
        for md_path in files:
            if os.path.basename(md_path) in self.SKIP:
                continue
            if os.path.basename(os.path.dirname(md_path)) in self.SKIP:
                continue
            content = '\n'.join(Utility.load_md(md_path))
            self.__extract_outgoing_links(md_path, content)
            self.__extract_anchors(md_path, content)

    def __extract_outgoing_links(self, md_path: str, content: str):
        links = list(UsageGuide.INLINE_LINK_RE.findall(content))
        for key, value in links:
            if not value.startswith('http') and not value.startswith('s3://'):  # internal link
                link_specs = self.outgoings.get(md_path, [])
                link_specs.append((key, value))
                self.outgoings[md_path] = link_specs
            elif value.startswith('http'):
                link_specs = self.externals.get(md_path, [])
                link_specs.append((key, value))
                self.externals[md_path] = link_specs

    def __extract_anchors(self, md_path: str, content: str):
        lines = content.split('\n')
        for line in lines:
            anchor_str = None
            if line.startswith('#'):
                anchor_str = self.clean_anchor(line)
                parts = [t.lower() for t in anchor_str.split()]
                anchor_str = '-'.join(parts).replace('--', '-')  # double -- are reduced to single -
            elif '<a name="' in line:  # hand-crafted anchors
                anchor_str = line[line.index('<a name=') + 9:].split('"')[0]
            if anchor_str is not None:
                anchors = self.anchors.get(md_path, [])
                anchors.append(anchor_str)
                self.anchors[md_path] = anchors

    def validate_external_urls(self, menu_id=None):
        self.__reload()
        self.__validate_external_links()

    def validate_internal_links(self, menu_id=None):
        self.__reload()
        self.__validate_internal_links()

    def __validate_internal_links(self):
        for md_path, out_specs in self.outgoings.items():
            for text, link in out_specs:
                if text == 'Text' and link in [
                    '#chapter-anchor',
                    'chapter-file-path.md#chapter-anchor',
                ]:
                    continue
                elif link.startswith('#'):
                    self.__validate_internal_link(md_path, text, link[1:])
                elif '.md#' in link:
                    self.__validate_markdown_link(md_path, text, link)
                else:
                    self.__validate_file_reference(md_path, text, link.replace('//tree/master', '/'))

    def __validate_external_links(self):
        tested_urls = []
        els = {}
        sorted_paths = sorted(self.externals.keys())
        for md_path in sorted_paths:
            out_specs = self.externals[md_path]
            for spec in out_specs:
                rel_path = Utility.get_relative_path(md_path, Constants.SCHEMA_ROOT)
                mds = els.get(spec[1], [])
                location = f'  * ...referred to by {rel_path}, "{spec[0]}"'
                mds.append(location)
                els[spec[1]] = mds
        check_registration_resources = True
        for url, mds in els.items():
            if url == 'https://community.opengroup.org/osdu/data/data-definitions.git':  # no worries
                continue
            elif url == 'https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master':
                continue
            elif url.startswith('https://refval.ppdm.org/dist/ReferenceList.php'):  # all require member access
                continue
            elif url.startswith('https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/'):
                # schema repo
                if ('/-/issues/' not in url and  # skip issues
                        '/-/tags/' not in url and  # skip tags
                        '/-/wikis/' not in url and  # skip wikis
                        '_doc/GitLabBranches' not in url):  # skip altogether
                    Logger.log_error_or_warning(f'* Consider using relative links: {url}')  # the rest relative paths
                continue  # 2FA will make this fail anyway
            elif url.startswith('https://gitlab.opengroup.org/'):
                Logger.log_error_or_warning(f'* Check this manually because of two-factor authentication: {url}')
                continue
            elif self.__is_schema_registration_resource(url) and not check_registration_resources:
                continue
            msg = ''
            Logger.stage_info_push(f'Checking {url}', flush=True)
            try:
                with (requests.get(url, stream=True) as response):
                    url_dash = url.replace('/-/tree/', '/-/blob/') # sometimes blob/tree alternate
                    not_found = response.status_code != requests.codes.ok or not (
                                url_dash == response.url or url == response.url)  # try both
                if not_found:
                    tested_urls.append(f'{url}  --> {response.url}')
                    locations = '\n'.join(mds)
                    msg = f'* Warning or Error: {url}\n{locations}'
                else:
                    tested_urls.append(url)
                if self.__is_schema_registration_resource(url):
                    check_registration_resources = False
            except requests.exceptions.ConnectionError as err:
                msg = f'* Warning/Error: {url}\n{str(err)}'
            if msg:
                Logger.log_error_or_warning(msg)
            Logger.stage_info_pop()
        Logger.log_error_or_warning('\nSave the log as ".md" and open it in a markdown capable application.')
        print('\nAll tested URL:\n')
        print('\n'.join(tested_urls))

    @staticmethod
    def __is_schema_registration_resource(url: str) -> bool:
        return url.startswith(
            'https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/'
            'SchemaRegistrationResources/shared-schemas/osdu') or url.startswith(
            'https://community.opengroup.org/osdu/data/data-definitions/-/blob/master/'
            'SchemaRegistrationResources/shared-schemas/osdu')

    def __validate_internal_link(self, md_path, text, link) -> bool:
        if link not in self.anchors.get(md_path, []):
            Logger.log_error_or_warning(f'Internal anchor missing {md_path} Text: "{text}" Link:"{link}"')
            return False
        return True

    def __validate_markdown_link(self, md_path, text, link):
        base_path = os.path.dirname(md_path)
        # in local file system, use blank instead of %20
        path = os.path.normpath(os.path.join(base_path, link.split('#')[0])).replace('%20', ' ')
        if not os.path.exists(path):
            Logger.log_error_or_warning(f'MD file does not exist  {md_path} Text: "{text}" Link:"{link}"')
            return False
        anchor = link.split('#')[-1]
        if anchor not in self.anchors.get(os.path.normpath(path), []):
            Logger.log_error_or_warning(f'MD file anchor missing  {md_path} Text: "{text}" Link:"{link}"')
            return False
        return True

    @staticmethod
    def __validate_file_reference(md_path, text, link) -> bool:
        base_path = os.path.dirname(md_path)
        path = os.path.join(base_path, link.split('#')[0]).replace('%20', ' ')
        if not os.path.exists(path):
            Logger.log_error_or_warning(f'File does not exist      {md_path} Text: "{text}" Link:"{link}"')
            return False
        return True

    @staticmethod
    def clean_anchor(anchor: str) -> str:
        return re.sub('!|@|#|$|\(|\/|\)|\{|\}|\[|\]|,|\.|;|- |:|_\*\*|\*\*_|\*\*|`|"|\?', '', anchor)
