import os
import re
import json
import pathlib
import contextlib
from typing import Union, Tuple

from Scripts.EntityDependencies import EntityDependencies
from Scripts.Constants import Constants
from Scripts.LocalRepo import LocalRepo
from Scripts.CommunityRepo import CommunityRepo
from Scripts.Utility import Utility
from Scripts.Logger import Logger
from Scripts.Progress import Progress
from Scripts.EntityTypeToMarkdown import EntityTypeToMarkdown
from Scripts.BreakingChangeDetection import BreakingChangeDetection
from Scripts.SemanticVersionComparison import SemanticVersionComparison
from Scripts.SchemaInfo import SchemaInfo
from Scripts.ProposalSheet import ProposalSheet
from Scripts.EntityInfo import EntityInfo
from Scripts.ItemsRequiringUpdates import ItemsRequiringUpdates
from Scripts.MigrationGuideInventory import MigrationGuideInventory
from Scripts.WorkbookReader import PPDMUtility
from Scripts.TypeCatalog import TypeCatalog


class MigrationGuide(object):
    HEADER_NMS = ['Cumulative Name', 'Value Type', 'Title', 'Description', 'Migration/Recommendation']
    HEADER_IDS = [Constants.REPORT_COLUMNS.index(HEADER_NMS[0]),
                  Constants.REPORT_COLUMNS.index(HEADER_NMS[1]),
                  Constants.REPORT_COLUMNS.index(HEADER_NMS[2]),
                  Constants.REPORT_COLUMNS.index(HEADER_NMS[3])]
    CURRENT_ENTITY = ''
    SCHEMA_CHANGES = '# Schema Changes'
    NO_SCHEMA_CHANGES = '**_No Schema Changes._**'
    REFERENCE_VALUE_CHANGES = '# Reference Data Changes'
    NO_REFERENCE_VALUE_CHANGES = '**_No Reference Value Changes._**'
    MANIFEST_SPREADSHEET = '# Value Spreadsheet and Manifest'
    GOVERNANCE_KEY = '* Reference value type, governance model: '
    AUTO_UPDATE_SETTING = \
        '[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No):'
    END_MANUAL_EDIT = \
        '[//]: # "Please do not add any comments below this line. The following lines are auto-generated."'
    END_SCHEMA_CHANGES = '[//]: # "End of section Schema Changes"'
    END_VALUE_CHANGES = '[//]: # "End of section Reference Data Changes"'
    BACK_TO_TOC = ['', '[Back to TOC](#TOC)', '', '---', '']
    SUPERSEDED_BY = 'superseded by'
    BREAKING_CHANGE_WARNING = ['', '**_WARNING: This schema version migration has to deal with breaking changes! '
                                   'Removed properties are listed in table below._**', '']
    BREAKING_CHANGE = '**_Breaking Change: REMOVED_**'
    CURRENT_MILESTONE = ''
    OVERWRITE_MIGRATION_GUIDES = True
    __MILESTONE_WARNING = ('Warning: The Community DD master contains a file {}, which is not found in the '
                           'current working branch.\nThis may be due to a published milestone, '
                           'which is not merged into the current working branch.')

    def __init__(self, old_path_or_kind: str, new_path_or_kind: str):
        self.__old_kind = self.__path_to_kind(old_path_or_kind)
        self.__new_kind = self.__path_to_kind(new_path_or_kind)
        en = self.__old_kind.split(':')[2]
        self.__group_type = en.split(Constants.SEPARATOR_UNESCAPED)[0] if Constants.SEPARATOR_UNESCAPED in en \
            else Constants.ABSTRACT
        fn = self.__kind_to_md_path(self.__old_kind)
        self.milestone_folder = self.get_milestone_folder()
        milestone, _ = CommunityRepo.milestone_for_kind(self.__new_kind)
        force_template = milestone == os.path.basename(self.milestone_folder)
        previous = self.__find_existing_migration_guide(fn, force_template)
        if not previous:
            self.migration_guide = self.__create_template(fn, MigrationGuide.__kind_to_md_path(self.__new_kind))
        else:
            self.migration_guide = previous

    @staticmethod
    def reset():
        MigrationGuide.CURRENT_MILESTONE = ''

    def __find_existing_migration_guide(self, entity_version_md: str, force_template: bool) -> str:
        if force_template:
            folders = [*Constants.MIGRATION_FOLDER, os.path.basename(self.milestone_folder)]
        else:
            folders = Constants.MIGRATION_FOLDER
        fns = Utility.find_files(folders, Constants.SCHEMA_ROOT, entity_version_md)

        if not fns:
            fns = Utility.find_files(folders, Constants.SCHEMA_ROOT,
                                     entity_version_md.split(Constants.SEPARATOR_UNESCAPED)[-1])
        fns = reversed(sorted(fns))
        for fn in fns:
            if os.path.isfile(fn):
                return fn
        return ''

    @staticmethod
    def __kind_to_md_path(kind: str) -> str:
        en = kind.split(':')[2]  # from M19 on we prefix with group-type as in the full entity-name
        if Constants.SEPARATOR_UNESCAPED not in en:
            en = f'{Constants.ABSTRACT}{Constants.SEPARATOR_UNESCAPED}{en}'  # add abstract pseudo-group-type
        vn = kind.split(':')[-1]
        return f'{en}.{vn}.md'

    def __create_template(self, old_md: str, new_md: str) -> str:
        path = os.path.join(self.milestone_folder, old_md)
        new_group_type = new_md.split(Constants.SEPARATOR_UNESCAPED)[0]
        old_md = old_md.split(Constants.SEPARATOR_UNESCAPED)[-1]  # incoming value has embedded group-type, strip
        new_md = new_md.split(Constants.SEPARATOR_UNESCAPED)[-1]  # incoming value has embedded group-type, strip
        old_er_md = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, self.__group_type, old_md))
        new_er_md = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, new_group_type, new_md))
        old_er_md = pathlib.Path(str(os.path.relpath(old_er_md, self.milestone_folder))).as_posix()
        new_er_md = pathlib.Path(str(os.path.relpath(new_er_md, self.milestone_folder))).as_posix()
        old_link = f'[{self.__old_kind}]({old_er_md})'
        new_link = f'[{self.__new_kind}]({new_er_md})'
        change_message = f'Content changes (schema unchanged) {new_link}' if self.__old_kind == self.__new_kind else \
            f'Changes between {old_link} and {new_link}'
        lines = ['<a name="TOC"></a>', '', '[[_TOC_]]', '',
                 f'# Migration to `{self.__new_kind}`', '',
                 f'{change_message} are listed below.', '',
                 f'{MigrationGuide.AUTO_UPDATE_SETTING} No"',
                 MigrationGuide.END_MANUAL_EDIT, '',
                 MigrationGuide.SCHEMA_CHANGES, *MigrationGuide.BACK_TO_TOC,
                 MigrationGuide.END_SCHEMA_CHANGES, '']
        if self.__group_type == Constants.REFERENCE_DATA_GROUP_TYPE:
            lines.extend([MigrationGuide.REFERENCE_VALUE_CHANGES, '',
                          MigrationGuide.MANIFEST_SPREADSHEET,
                          *MigrationGuide.BACK_TO_TOC,
                          MigrationGuide.END_VALUE_CHANGES, ''])
        lines.extend(['# Links', '',
                      '* [Back to Milestone](README.md)',
                      '* [Back to Migration Guides](../README.md)',
                      '* [Back to Guides](../../README.md)'])
        Utility.save_md(lines, path)
        return path

    @staticmethod
    def get_milestone_folder() -> str:
        if MigrationGuide.CURRENT_MILESTONE:
            return MigrationGuide.CURRENT_MILESTONE
        m_dict = {}
        read_mes = Utility.find_files(Constants.MIGRATION_FOLDER, Constants.SCHEMA_ROOT, Constants.README_MD)
        for read_me in read_mes:
            folder = os.path.basename(os.path.dirname(read_me))
            with contextlib.suppress(ValueError):
                if '.' in folder:
                    milestone = float(folder[1:])
                else:
                    milestone = int(folder[1:])
                m_dict[milestone] = os.path.dirname(read_me)
        if m_dict:
            milestones = sorted(m_dict.keys())
            MigrationGuide.CURRENT_MILESTONE = m_dict[milestones[-1]]
            return MigrationGuide.CURRENT_MILESTONE
        return ''

    @staticmethod
    def get_milestones_for_entity_version(entity_version_md: str) -> list[str]:
        m_dict = {}
        files = Utility.find_files(Constants.MIGRATION_FOLDER, Constants.SCHEMA_ROOT, entity_version_md)
        for file in files:
            folder = os.path.basename(os.path.dirname(file))
            with contextlib.suppress(ValueError):
                if '.' in folder:
                    milestone = float(folder[1:])
                else:
                    milestone = int(folder[1:])
                m_dict[milestone] = file
        return [m_dict[key] for key in sorted(m_dict.keys())] if m_dict else []

    @staticmethod
    def __path_to_kind(path_or_kind: str) -> str:
        if os.path.isfile(path_or_kind):
            gt = os.path.basename(os.path.dirname(path_or_kind))
            ev = os.path.basename(os.path.splitext(path_or_kind)[0])
            en = '.'.join(ev.split('.')[:-3])
            vn = '.'.join(ev.split('.')[-3:])
            en = en if gt == Constants.ABSTRACT else Constants.SEPARATOR_UNESCAPED.join([gt, en])
            parts = [Constants.DEFAULT_KIND_AUTHORITY, Constants.WKS, en, vn]
            return ':'.join(parts)
        return path_or_kind

    @staticmethod
    def update_guide(new_entity: str, old_md_path: str, force=False):
        if not os.path.isfile(old_md_path):
            # old == reference, but for newly published milestones, the reference may
            # be younger and doesn't exist locally yet (no sync with latest master for a while).
            Logger.log_error_or_warning(MigrationGuide.__MILESTONE_WARNING.format(os.path.basename(old_md_path)))
            return
        if not EntityDependencies.ENTITY_DEPENDENCIES:
            EntityDependencies()
        superseded = EntityDependencies.ENTITY_DEPENDENCIES.get(new_entity, {}).get(Constants.SUPERSEDED_BY)
        if not superseded and force:
            superseded = new_entity
        if superseded not in EntityDependencies.ENTITY_DEPENDENCIES:  # happens for merged reference value lists
            return
        if superseded and (superseded != new_entity or force):
            folder = os.path.join(os.path.dirname(os.path.dirname(old_md_path)),
                                  superseded.split(Constants.SEPARATOR_UNESCAPED)[0])
            ev = os.path.basename(old_md_path)
            gt = os.path.basename(os.path.dirname(old_md_path))
            migration_guide = MigrationGuide.__find_migration_guide(f'{gt}{Constants.SEPARATOR_UNESCAPED}{ev}', force)
            if not MigrationGuide.__is_in_current_milestone(migration_guide) and not force:
                return  # we keep old migration guides untouched
            if not os.path.isfile(migration_guide):  # changes to reference values,
                base_name = os.path.basename(old_md_path)
                new_md_path = os.path.dirname(os.path.dirname(old_md_path))
                new_md_path = os.path.join(new_md_path, new_entity.split(Constants.SEPARATOR_UNESCAPED)[0],
                                           f'{new_entity.split(Constants.SEPARATOR_UNESCAPED)[-1]}.md')
                mg = MigrationGuide(old_md_path, new_md_path)
                mg.__create_template(f'{Constants.REFERENCE_DATA_GROUP_TYPE}{Constants.SEPARATOR_UNESCAPED}{base_name}',
                                     f'{new_entity}.md')
            version = '.'.join(superseded.split(Constants.SEPARATOR_UNESCAPED)[-1].split('.')[-3:])
            new_entity = EntityDependencies.ENTITY_DEPENDENCIES[superseded].get(EntityDependencies.ENTITY_NAME)
            MigrationGuide.CURRENT_ENTITY = new_entity
            superseded_md_path = os.path.join(folder, f'{new_entity}.{version}.md')
            if os.path.isfile(superseded_md_path):
                old_property_doc, old_info = MigrationGuide.__read_property_doc(old_md_path,
                                                                                Constants.REPORT_COLUMNS,
                                                                                old_md_path)
                new_property_doc, new_info = MigrationGuide.__read_property_doc(superseded_md_path,
                                                                                Constants.REPORT_COLUMNS,
                                                                                superseded_md_path)
                breaking_changes, \
                    changed_properties, \
                    changed_info = MigrationGuide.__changed_properties(old_property_doc, old_info,
                                                                       new_property_doc, new_info)
                MigrationGuide.__merge_changed_properties(migration_guide, breaking_changes, changed_properties,
                                                          changed_info, superseded_md_path)
            MigrationGuide.CURRENT_ENTITY = ''  # reset

    @staticmethod
    def __find_migration_guide(base_name: str, force_latest_milestone=False) -> str:
        if force_latest_milestone:
            return os.path.join(MigrationGuide.get_milestone_folder(), base_name)
        if fns := MigrationGuide.get_milestones_for_entity_version(base_name):
            return fns[-1]
        return ''

    @staticmethod
    def __is_in_current_milestone(migration_path: str) -> bool:
        if migration_path and os.path.isfile(migration_path):
            return os.path.dirname(migration_path) == MigrationGuide.get_milestone_folder()
        return False

    @staticmethod
    def __changed_properties(old_property_doc: dict[str, str],
                             old_info: dict[str, str],
                             new_property_doc: dict[str, str],
                             new_info: dict[str, str]) -> Tuple[list[str], list[str], list[str]]:
        breaking = []
        lines = []
        info_lines = []
        for key, n_info in new_info.items():
            o_info = old_info.get(key, f'No {key}')
            if o_info != n_info:
                info_lines.extend([f'* Changed {key}',
                                   f'  * Old {key}: _{o_info}_',
                                   f'  * New {key}: **_{n_info}_**', ''])
        for key, old_doc in old_property_doc.items():
            new_doc = new_property_doc.get(key, '')
            if not new_doc:
                MigrationGuide.__format_changed_property_and_append(breaking, old_doc, MigrationGuide.BREAKING_CHANGE)
        for key, new_doc in new_property_doc.items():
            old_doc = old_property_doc.get(key, '')
            if old_doc and old_doc != new_doc:
                status = MigrationGuide.__details_what_changed(old_doc, new_doc)
            elif old_doc:
                continue
            else:
                if old_property_doc.get(key.replace('~', '')):
                    status = MigrationGuide.__deprecated_superseded_by(new_property_doc.get(key, ''))
                else:
                    status = 'Added property'
            if status:
                MigrationGuide.__format_changed_property_and_append(lines, new_doc, status)
        breaking = MigrationGuide.__add_table_header_if_not_empty(breaking)

        lines = MigrationGuide.__add_table_header_if_not_empty(lines)
        return breaking, lines, info_lines

    @staticmethod
    def __add_table_header_if_not_empty(lines: list[str]) -> list[str]:
        if lines:
            change_doc = [Constants.REPORT_COLUMNS[i] for i in MigrationGuide.HEADER_IDS]
            change_doc.append('Migration/Recommendation')
            lines = ['|' + '|'.join(change_doc) + '|', ('|' + '|'.join(['-----'] * len(change_doc)) + '|'), *lines]
        return lines

    @staticmethod
    def __format_changed_property_and_append(lines: list[str], new_or_old_doc_line: str, status: str):
        parts = new_or_old_doc_line.split('|')
        change_doc = [parts[i + 1] for i in MigrationGuide.HEADER_IDS]
        change_doc.append(status)
        lines.append('|' + '|'.join(change_doc) + '|')

    @staticmethod
    def __deprecated_superseded_by(new_property_doc_row: str) -> str:
        status = ''
        cells = new_property_doc_row.split('|')
        idx_description = MigrationGuide.HEADER_IDS[3] + 1
        if len(cells) > idx_description:
            if MigrationGuide.SUPERSEDED_BY in cells[idx_description]:
                ssb = cells[idx_description].split('superseded by')[-1]
                ssb = ssb.split()[0]
                if ssb[-1] in ['.', ';', '-', ':']:
                    ssb = ssb[:-1]
                if ssb:
                    status = f'**_Deprecated_: {MigrationGuide.SUPERSEDED_BY} property "{ssb}**"'
            elif cells[idx_description].startswith(Constants.DEPRECATED):
                status = 'Deprecated'
        return status

    @staticmethod
    def __details_what_changed(old_doc: str, new_doc: str) -> str:
        old_cells = old_doc.replace(Constants.STRIKE, '').split('|')
        new_cells = new_doc.replace(Constants.STRIKE, '').split('|')
        changes = [
            label
            for i, label in enumerate(Constants.REPORT_COLUMNS)
            if old_cells[i + 1] != new_cells[i + 1]
        ]
        if Constants.REPORT_COLUMNS[1] in changes:
            if len(changes) == 1:
                return ''  # the only change is in the included fragment version, skip
            for i, change in enumerate(changes):
                if change == Constants.REPORT_COLUMNS[1]:
                    changes[i] = 'Included Schema Fragment Version'  # swap misleading 'Parent Type
        if status := MigrationGuide.__deprecated_superseded_by(new_doc.replace(Constants.STRIKE, '')):
            return status
        if Constants.REPORT_COLUMNS[0] in changes and Constants.REPORT_COLUMNS[6] in changes:
            changes[0] = 'Relationship Targets'
        return 'Changes in: ' + ', '.join(changes)

    @staticmethod
    def __read_property_doc(path_or_list: Union[str, list[str]], headers: list[str], er_path=None) -> \
            Tuple[dict[str, str], dict[str, str]]:
        MigrationGuide.OVERWRITE_MIGRATION_GUIDES = True
        result = {}
        info = {}
        if isinstance(path_or_list, list):
            lines = path_or_list
        elif os.path.isfile(path_or_list):
            lines = Utility.load_md(path_or_list)
        else:  # give up, the reference does not exist in the local branch - new published milestone?
            Logger.log_error_or_warning(MigrationGuide.__MILESTONE_WARNING.format(os.path.basename(path_or_list)))
            return result, info
        name = MigrationGuide.__entity_name_from_md(er_path)
        description_found = False
        for i, line in enumerate(lines):
            if line.startswith(MigrationGuide.AUTO_UPDATE_SETTING):
                MigrationGuide.OVERWRITE_MIGRATION_GUIDES = \
                    line.replace(MigrationGuide.AUTO_UPDATE_SETTING, '').strip().lower().startswith('no')
            if line.startswith('|Usage Kind') or line.startswith('|`id` with prefix'):
                break  # we are done
            if line.startswith('|'):
                parts = line.split('|')
                if (
                        len(parts) == len(headers) + 2
                        and not parts[1].startswith('---')
                        and parts[1] != Constants.SYS_KIND
                        and parts[1].strip() != MigrationGuide.HEADER_NMS[0]
                ):
                    line = MigrationGuide.__adjust_relative_path(line, er_path) if er_path else line
                    key = parts[1].replace(Constants.STRIKE, '').split(' ')[0]
                    result[key] = line
            elif line.startswith(f'# {name}') and not description_found:
                info['Description'] = (
                    'No description.'
                    if lines[i + 1].startswith('* Source')
                    else lines[i + 1]
                )
                description_found = True
            elif line.startswith(MigrationGuide.GOVERNANCE_KEY):
                info['Governance'] = line.replace(MigrationGuide.GOVERNANCE_KEY, '')
        return result, info

    @staticmethod
    def __entity_name_from_md(md: Union[str, None]) -> str:
        return '.'.join(os.path.basename(md).split('.')[:-4]) if md else MigrationGuide.CURRENT_ENTITY

    @staticmethod
    def __adjust_relative_path(line: str, er_path: str) -> str:
        if '](' not in line:
            return line
        parts = line.split('](')
        result = [parts[0]]
        er_folder = os.path.dirname(er_path)
        target_folder = MigrationGuide.get_milestone_folder()
        for part in parts[1:]:
            rel_path_er = part.split(')')[0]
            rel_path_er = os.path.join(er_folder, rel_path_er)
            relative_md = pathlib.Path(os.path.relpath(rel_path_er, target_folder)).as_posix()
            n_part = f'{relative_md})' + part.split(')', maxsplit=1)[-1]
            result.append(n_part)
        return ']('.join(result)

    @staticmethod
    def __merge_changed_properties(mig_md_path: str, breaking_changes: list[str], changed_properties: list[str],
                                   info_changed: list[str], superseded_md_path: str):
        if not os.path.isfile(mig_md_path):
            return
        if mig_lines := Utility.load_md(mig_md_path):
            schema_changes = MigrationGuide.__schema_changes_section(breaking_changes, changed_properties, mig_lines)
            # now merge
            new_mig_lines = MigrationGuide.__merge_schema_changes(mig_lines, schema_changes, info_changed)
            new_mig_lines = new_mig_lines or mig_lines  # if merge did not succeed, keep old report
            if os.path.basename(os.path.dirname(superseded_md_path)) == Constants.REFERENCE_DATA_GROUP_TYPE:
                ref_value_changes = ReferenceValueChanges(mig_md_path, superseded_md_path).get_table()
                lines = MigrationGuide.__merge_reference_value_changes(new_mig_lines, ref_value_changes)
                new_mig_lines = lines or new_mig_lines
            Utility.save_md(new_mig_lines, mig_md_path)

    @staticmethod
    def __merge_schema_changes(mig_lines: list[str], schema_changes: list[str], info_changed: list[str]) -> list[str]:
        new_mig_lines = []
        started = False
        for i, line in enumerate(mig_lines):
            if not started and (line.startswith(MigrationGuide.SCHEMA_CHANGES) or
                                (line.startswith('|') and
                                 line.split('|')[1].strip() == MigrationGuide.HEADER_NMS[0] and
                                 mig_lines[i + 1].split('|')[1].strip().startswith('---'))):
                new_mig_lines = mig_lines[:i]
                new_mig_lines.extend([MigrationGuide.SCHEMA_CHANGES, '', *info_changed, *schema_changes, '',
                                      MigrationGuide.END_SCHEMA_CHANGES])
                started = True
            elif started and line.startswith(MigrationGuide.END_SCHEMA_CHANGES):
                new_mig_lines.extend(mig_lines[i + 1:])
                break  # done with the merge
            else:
                continue
        return new_mig_lines

    @staticmethod
    def __merge_reference_value_changes(mig_lines: list[str], ref_value_changes: list[str]) -> list[str]:
        new_mig_lines = []
        started = False
        for i, line in enumerate(mig_lines):
            if not started and (line.startswith(MigrationGuide.REFERENCE_VALUE_CHANGES) or
                                (line.startswith('|') and
                                 line.split('|')[1].strip() == ReferenceValueChanges.HEADERS[0] and
                                 mig_lines[i + 1].split('|')[1].strip().startswith('---'))):
                new_mig_lines = mig_lines[:i]
                new_mig_lines.extend([MigrationGuide.REFERENCE_VALUE_CHANGES, '', *ref_value_changes,
                                      MigrationGuide.END_VALUE_CHANGES])
                started = True
            elif started and line.startswith(MigrationGuide.END_VALUE_CHANGES):
                new_mig_lines.extend(mig_lines[i + 1:])
                break  # done with the merge
            else:
                continue
        return new_mig_lines

    @staticmethod
    def __schema_changes_section(breaking: list[str], changed_properties: list[str], mig_lines: list[str]) -> list[str]:
        new_changes = {}
        table = []
        if breaking:
            table.extend(MigrationGuide.BREAKING_CHANGE_WARNING)
            MigrationGuide.__append_table(breaking, mig_lines, new_changes, table)
            table.extend(MigrationGuide.BACK_TO_TOC)
            new_changes = {}  # reset
        MigrationGuide.__append_table(changed_properties, mig_lines, new_changes, table)
        if not table:
            table.append(MigrationGuide.NO_SCHEMA_CHANGES)
        else:
            table.extend(MigrationGuide.BACK_TO_TOC)
        return table

    @staticmethod
    def __append_table(changed_or_breaking_properties: list[str], previous_mig_lines: list[str], new_changes: dict,
                       table: list[str]):
        for _, new_line in enumerate(changed_or_breaking_properties, start=2):
            parts = new_line.split('|')
            new_changes[parts[1]] = new_line
        old_changes, _ = MigrationGuide.__read_property_doc(previous_mig_lines, MigrationGuide.HEADER_NMS)
        for key, new_line in new_changes.items():
            if key in old_changes and not MigrationGuide.OVERWRITE_MIGRATION_GUIDES:
                table.append(old_changes[key])
            else:
                table.append(new_line)

    @staticmethod
    def prepare_milestone_folder(next_milestone: str):
        path = os.path.join(Constants.SCHEMA_ROOT, *Constants.MIGRATION_FOLDER, next_milestone, Constants.README_MD)
        if not os.path.isfile(path):
            lines = MigrationGuide.__milestone_readme_header(next_milestone)
            lines.extend(MigrationGuide.__milestone_readme_footer())
            Utility.save_md(lines, path)
        milestone_readmes = Utility.find_files(Constants.MIGRATION_FOLDER, Constants.SCHEMA_ROOT, Constants.README_MD)
        lines = ['[//]: # "This page is automatically generated and overwritten during schema generation."',
                 '# Migration Guides', '',
                 'This section presents schema changes and reference value list content changes to aid data migration '
                 'per OSDU milestone release.', '']
        for rm in sorted(milestone_readmes):
            milestone_folder = os.path.basename(os.path.dirname(rm))
            if milestone_folder != Constants.MIGRATION_FOLDER[-1]:
                lines.append(f'* [Milestone {milestone_folder}](./{milestone_folder}/README.md)')
        lines.extend((['', '---', '', '* [Back to Schema Guide](../README.md)']))
        path = os.path.join(Constants.SCHEMA_ROOT, *Constants.MIGRATION_FOLDER, Constants.README_MD)
        Utility.save_md(lines, path)

    @staticmethod
    def __milestone_readme_header(milestone: str) -> list[str]:
        return ['<a name="TOC"></a>', '', '[[_TOC_]]', '', f'# Milestone {milestone} Migration']

    @staticmethod
    def __milestone_readme_footer() -> list[str]:
        return ['', '---', '', '# Links', '',
                '* [Back to TOC](#TOC)', '* [Back to Migration Guides](../README.md)',
                '* [Back to Guides](../../README.md)']

    @staticmethod
    def milestone_readme():
        if not EntityDependencies.ENTITY_DEPENDENCIES:
            EntityDependencies()
        if not MigrationGuideInventory.INVENTORY:
            MigrationGuideInventory()
        MigrationGuide.get_milestone_folder()
        ms = os.path.basename(MigrationGuide.CURRENT_MILESTONE)
        lines = MigrationGuide.__milestone_readme_header(ms)
        files = Utility.find_files([*Constants.MIGRATION_FOLDER, ms], Constants.SCHEMA_ROOT, '*.md')
        type_dict = {}
        for file in sorted(files):
            bn = os.path.basename(file)
            if Constants.SEPARATOR_UNESCAPED in bn:
                parts = bn.split(Constants.SEPARATOR_UNESCAPED)
                gt_members = type_dict.get(parts[0], [])
                gt_members.append(bn)
                type_dict[parts[0]] = gt_members
        for key, entities in type_dict.items():
            lines.extend(['', f'## {key} Group Type', ''])
            for entity in entities:
                text = MigrationGuide.__migration_info(entity)
                lines.append(f'* [{text}]({entity})')
            lines.extend(['', '---', '', '[Back to TOC](#TOC)'])
        lines.extend(MigrationGuide.__milestone_readme_footer())
        path = os.path.join(Constants.SCHEMA_ROOT, *Constants.MIGRATION_FOLDER, MigrationGuide.CURRENT_MILESTONE,
                            Constants.README_MD)
        Utility.save_md(lines, path)

    @staticmethod
    def __migration_info(entity: str) -> str:
        key = entity.replace(".md", "")
        return MigrationGuideInventory.get_migration_info(key)


class ReferenceValueChanges(object):
    SKIP = ['Source', 'CommitDate']
    HEADERS = ['`id`', 'Name', 'Description', 'Change Notes']
    HEADER_SEP = ['-----'] * len(HEADERS)
    __DELIMITERS = 'DEPRECATED: Please use Code="', '" with Name="', '" instead. '
    SUPERSEDED_PATTERN = '|'.join(map(re.escape, __DELIMITERS))
    NO_CHANGES = 'No change.'
    __FMT = '* &rarr; [{}]({})'
    __MANIFEST_FOLDERS = [*Constants.MANIFESTS_FOLDER, Constants.REFERENCE_DATA_GROUP_TYPE]

    def __init__(self, mig_md_path: str, superseded_md_path: str):
        manifest_key = TypeCatalog.manifest_key(os.path.splitext(superseded_md_path)[0] + Constants.JSON_EXTENSION)
        fns = Utility.find_files(ReferenceValueChanges.__MANIFEST_FOLDERS, Constants.REFERENCE_VALUES_REPO, f'{manifest_key}.json')
        new_manifest_path = fns[0] if fns else ''
        self.__manifest_path = new_manifest_path
        self.__ok = False
        if community := os.environ.get('COMMUNITY_SCHEMA_REPO'):
            old_manifest_path = self.__find_community_manifest(community, manifest_key)
            self.__ok = os.path.isfile(old_manifest_path) and os.path.isfile(new_manifest_path)
            self.__old_data = []
            self.__new_data = []
            self.__changes = []
            self.__manifests = []
            if self.__ok:
                self.__old_data = Utility.load_json(old_manifest_path).get(Constants.MANIFEST_REF_DATA, [])
                self.__new_data = Utility.load_json(new_manifest_path).get(Constants.MANIFEST_REF_DATA, [])
                changes = self.__differences()
                self.__changes.extend(changes[key] for key in sorted(changes.keys(), key=str.casefold))
                self.__manifests = self.__manifest_and_spreadsheet(mig_md_path, superseded_md_path)

    @staticmethod
    def __find_community_manifest(community: str, manifest_key: str) -> str:
        old_manifest_search = f'{manifest_key}*.json'
        mirror = os.path.join(community, Constants.REFERENCE_VALUES)
        if fns := Utility.find_files(ReferenceValueChanges.__MANIFEST_FOLDERS, mirror, old_manifest_search):
            sorted_files = sorted(fns, key=str.casefold)
            return sorted_files[-1]
        return ''

    def get_table(self) -> list[str]:
        result = []
        if self.__ok:
            if self.__changes:
                result.extend([Utility.format_table_row(self.HEADERS), Utility.format_table_row(self.HEADER_SEP)])
                result.extend(Utility.format_table_row(change) for change in self.__changes)
            else:
                result.append(MigrationGuide.NO_REFERENCE_VALUE_CHANGES)
            result.extend([*self.__manifests, *MigrationGuide.BACK_TO_TOC])
        else:
            result.extend(['**_No manifest available to compare to._**', ''])
        return result

    def __differences(self):
        result = {}
        old_dict = self.__create_dictionary(self.__old_data)
        new_dict = self.__create_dictionary(self.__new_data)
        self.__additions_and_changes(new_dict, old_dict, result)
        self.__removed_items(new_dict, old_dict, result)
        return result

    @staticmethod
    def __removed_items(new_dict: dict, old_dict: dict, result: dict):
        for key, old_value in old_dict.items():
            if key not in new_dict:
                status = '**_Removed_**'
                name = old_value.get('Name', 'No Name')
                description = old_value.get('Description', 'No Description'). \
                    replace('\n', ' ').replace('\t', ' ').replace('|', '&#124;')
                result[key] = [key.replace(Constants.MANIFEST_SRN_NAMESPACE, 'partition-id'),
                               f'{Constants.STRIKE}{name}{Constants.STRIKE}',
                               f'{Constants.STRIKE}{description}{Constants.STRIKE}',
                               status]

    def __additions_and_changes(self, new_dict: dict, old_dict: dict, result: dict):
        for key, new_value in new_dict.items():
            if old_value := old_dict.get(key):
                old_str = json.dumps(old_value)
                new_str = json.dumps(new_value)
                if old_str == new_str:
                    status = 'No change.'
                else:
                    status = self.__detailed_changes(old_value, new_value)
            else:
                status = 'Value added.'
            if status != self.NO_CHANGES:
                description = new_value.get('Description', 'No Description'). \
                    replace('\n', ' ').replace('\t', ' ').replace('|', '&#124;')
                if Constants.DEPRECATED in description:
                    parts = re.split(self.SUPERSEDED_PATTERN, description)
                    message = Constants.DEPRECATED
                    if len(parts) >= 4:
                        message = f'{message}, superseded by Code: {parts[1]}'
                    status = f'**{message}**<br>{status}'
                result[key] = [key.replace(Constants.MANIFEST_SRN_NAMESPACE, 'partition-id'),
                               new_value.get('Name', 'No Name'),
                               description,
                               status]

    @staticmethod
    def __spreadsheet_path(base_name: str) -> str:
        fns = Utility.find_files([], Constants.REFERENCE_VALUES_REPO, f'{base_name}{Constants.EXCEL_EXTENSION}')
        return fns[0] if fns else ''

    @staticmethod
    def __create_dictionary(old_data: list) -> dict:
        result = {}
        for record in old_data:
            rid = record.get(Constants.SYS_ID)
            if data := {
                k: v
                for k, v in record.get(Constants.SYS_DATA, {}).items()
                if k not in ReferenceValueChanges.SKIP
            }:
                result[rid] = data
        return result

    @staticmethod
    def __detailed_changes(old_value_dict: dict, new_value_dict: dict):
        changes = []
        for key, new_value in new_value_dict.items():
            if old_value := old_value_dict.get(key, 'No Value'):
                if json.dumps(old_value) != json.dumps(new_value):
                    changes.append(key)
        return 'Changes in ' + ', '.join(changes) if changes else ReferenceValueChanges.NO_CHANGES

    def __manifest_and_spreadsheet(self, mig_md_path: str, superseded_md_path: str) -> list[str]:
        result = ['', MigrationGuide.MANIFEST_SPREADSHEET, '']
        wb_name = TypeCatalog.manifest_key(os.path.splitext(superseded_md_path)[0])
        if wb_name.startswith('CoordinateReferenceSystem') or wb_name.startswith('CoordinateTransformation'):
            wb_name = os.path.splitext(Constants.OSDU_CRS_CT_CATALOG_XLS)[0]  # the real source is the workbook
        result.extend(self.__spreadsheet_link(wb_name, mig_md_path))
        rel_path = pathlib.Path(os.path.relpath(self.__manifest_path, os.path.dirname(mig_md_path))).as_posix()
        result.append(self.__FMT.format(f'Manifest record {os.path.basename(self.__manifest_path)}', rel_path))
        return result

    def __spreadsheet_link(self, wb_name: str, mig_md_path: str) -> list[str]:
        if links := PPDMUtility.url_links_by_wb_name(wb_name):
            for i, link in enumerate(links):
                links[i] = '* ' + link
            return links
        else:
            spreadsheet = self.__spreadsheet_path(wb_name)
            rel_path = pathlib.Path(os.path.relpath(spreadsheet, os.path.dirname(mig_md_path))).as_posix()
            return [self.__FMT.format(f'Reference value workbook {os.path.basename(spreadsheet)}', rel_path)]


class ChangeReport(object):
    COMMUNITY = None
    AUTHORITY_VARIABLE = '{{schema-authority}}'
    TBL_HEADERS = ['Kind', 'Status', 'Status Local', 'Status Community']
    TBL_SEP = ['----', '----', '----', '----']
    TBL_FMT = '|{}|{}|{}|{}|'
    JSON_KEYS = ['description', 'title', 'pattern', 'example']
    SKIP = ['schema-namespace:source-context:entity-type:0.0.0', 'osdu:wks:Proposals--Proposals_Template:1.0.0']
    FIXED = '`{}`'
    __MISSING_LINK = '|`'
    __FIXED_TAG = '`'
    __BR = '<br />'
    __MILESTONE_PATCHES_PATH = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.PROPOSALS_FOLDER,
                                                'MilestonePatches.json'))
    __MILESTONE_PATCHES = {}

    @staticmethod
    def get_change_report_path() -> str:
        path_parts = [Constants.ER_FOLDER[0], f'{Constants.CHANGE_REPORT_PREFIX}.md']
        return str(os.path.join(Constants.SCHEMA_ROOT, *path_parts))

    @staticmethod
    def __get_change_report_path_with_date(last_upd: str):
        path_parts = [Constants.ER_FOLDER[0], Constants.CHANGE_REPORTS_FOLDER,
                      f'{Constants.CHANGE_REPORT_PREFIX}-{last_upd}.md']
        return os.path.join(Constants.SCHEMA_ROOT, *path_parts)

    def __init__(self, dependencies: dict, force: bool):
        Logger.stage_info_push('Change Report')
        ItemsRequiringUpdates.change_branch(LocalRepo().branch_name)
        self.__force = force  # unconditional check for breaking changes
        self.home_group_type = ''  # the 'folder' of the current schema
        self.last_upd = ''
        SchemaInfo.reset()
        SchemaInfo.load_schema_status_dictionary()
        self.dependencies = dependencies
        ChangeReport.COMMUNITY = os.getenv('COMMUNITY_SCHEMA_REPO')
        print(f'ChangeReport.COMMUNITY: {str(self.COMMUNITY)}')
        self.report_dir = os.path.dirname(self.get_change_report_path())
        self.last_upd = Constants.MILESTONE_LAST_DATE
        self.report_dir_w_date = None
        self.__count = 0
        self.__parent_key = ''
        self.baseline_schemas = {}
        self.local_schemas = {}
        self.lines = ['[[_TOC_]]', '', '# Change Report']
        if ChangeReport.COMMUNITY is not None:
            print('\nPreparing Change Report...')
            MigrationGuide.reset()
            community_repo = CommunityRepo()
            if community_repo.ok:
                self.lines.extend(community_repo.report())
                self.last_upd = community_repo.last_update_date()
                self.next_milestone = Constants.MILESTONE_NEXT_NAME
                self.report_dir_w_date = os.path.dirname(self.__get_change_report_path_with_date(self.last_upd))
            self.__load_reference_schema_paths()
            self.__load_local_schema_paths()
            self.__save_report(community_repo)
            SchemaInfo.remove_kinds_without_schema(self.local_schemas)
            SchemaInfo.save_schema_status_dictionary()
        Logger.stage_info_pop()

    def __load_reference_schema_paths(self):
        path = str(os.path.join(ChangeReport.COMMUNITY, *Constants.LOAD_PATH, Constants.LOAD_SEQUENCE))
        load_seq = Utility.load_json(path)
        for item in load_seq:
            kind = item.get(Constants.SYS_KIND).replace(self.AUTHORITY_VARIABLE, Constants.DEFAULT_KIND_AUTHORITY)
            path = str(os.path.join(ChangeReport.COMMUNITY, Constants.LOAD_PATH[0],
                                    item.get(Constants.LOAD_RELATIVE_PATH)))
            if os.path.isfile(path):
                self.baseline_schemas[kind] = path

    def __load_local_schema_paths(self):
        all_files = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT)
        e_to_md = EntityTypeToMarkdown()
        last_gty = ''
        summary_new = []
        summary_chg = []
        for file in sorted(all_files):
            if os.path.basename(os.path.dirname(file)) == Constants.GENERATED_FOLDER[0]:
                Progress.increment_schemas()
                continue
            schema = Utility.load_json(file)
            kind = schema.get(Constants.X_SCHEMA_SOURCE)
            review_status = schema.get(Constants.OSDU_REVIEW_STATUS,
                                       ProposalSheet.ACCEPTED)
            # old schemas, not processed via Proposal workbooks are assumed to be ACCEPTED
            if kind in self.SKIP:
                continue
            if kind is not None:
                SchemaInfo.set_schema_status(kind, review_status)
                self.local_schemas[kind] = file
            status_loc = SchemaInfo.get_schema_status(kind)
            older = self.__get_older_sem_version_file(kind)
            sem_version_report = self.__check_semantic_version(older, file, self.__force)
            gty = os.path.basename(os.path.dirname(file))
            if gty != last_gty:
                self.lines.extend(['', f'# `{gty}` Schemas', '', self.TBL_FMT.format(*self.TBL_HEADERS),
                                   self.TBL_FMT.format(*self.TBL_SEP)])
                last_gty = gty
            fixed_kind = self.__hyperlinked_kind(e_to_md, kind, self.report_dir_w_date)
            if kind in self.baseline_schemas:
                status_cty = self.__get_community_status(kind)
                analysis = self.__analyse(kind, schema) + sem_version_report
                chg_schema = self.TBL_FMT.format(fixed_kind, analysis, status_loc, status_cty)
                if analysis.startswith('Changes: '):
                    summary_chg.append(chg_schema)
                self.lines.append(chg_schema)
            else:
                status_cty = '-'
                new_schema = self.TBL_FMT.format(fixed_kind, f'**New schema**{sem_version_report}', status_loc,
                                                 status_cty)

                self.lines.append(new_schema)
                summary_new.append(new_schema)
            Progress.increment_schemas()
        self.__add_summary_changed_and_new(summary_new, summary_chg)

    def __add_summary_changed_and_new(self, summary_new: list, summary_chg: list):
        if summary_chg:
            self.lines.extend([' ',
                               '# Summary of Changed Schemas',
                               f'**Number of changed Schemas: {len(summary_chg)}**', ' ',
                               self.TBL_FMT.format(*self.TBL_HEADERS), self.TBL_FMT.format(*self.TBL_SEP)])
            self.lines.extend(summary_chg)
        if summary_new:
            self.lines.extend([' ',
                               '# Summary of New Schemas',
                               f'**Number of new Schemas: {len(summary_new)}**', ' ',
                               self.TBL_FMT.format(*self.TBL_HEADERS), self.TBL_FMT.format(*self.TBL_SEP)])
            self.lines.extend(summary_new)

    @staticmethod
    def __hyperlinked_kind(e_to_md: EntityTypeToMarkdown, kind: str, report_dir: str) -> str:
        fixed_kind = ChangeReport.FIXED.format(kind)
        md = e_to_md.find_markdown_for_kind(kind)
        if md is not None:
            relative_md = pathlib.Path(os.path.relpath(md, report_dir)).as_posix()
            fixed_kind = f'&rarr; [{fixed_kind}]({relative_md})'
        return fixed_kind

    def __get_community_status(self, kind: str) -> str:
        status = 'Error'
        if kind in self.baseline_schemas:
            bls = Utility.load_json(self.baseline_schemas[kind])
            if isinstance(bls, dict):
                status = bls.get('schemaInfo', {}).get('status', status)
        return status

    @staticmethod
    def __check_semantic_version(older: str, younger: str, force: bool) -> str:
        kind = Constants.path_to_kind(younger)
        patched_in_milestone = ChangeReport.__is_patched(kind)
        if patched_in_milestone:
            print(f'*** kind {kind} is patched in milestone tag {patched_in_milestone}')
        else:
            if published_schema_changes := ChangeReport.__catch_changes_of_published_schemas(kind, younger):
                ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.SCHEMAS,
                                                          ChangeReport.__trace_to_source_schema(younger))
                Logger.log_error_or_warning(published_schema_changes)
                return ChangeReport.__BR + published_schema_changes.replace('\n', ChangeReport.__BR)
        result = ''
        comparer = SemanticVersionComparison(older, younger)
        if older != '' and comparer.is_versioned():
            skip = (SchemaInfo.is_in_remote(kind) or os.path.dirname(older) != os.path.dirname(younger)) and not force
            msg = '; group-type migration' if os.path.dirname(older) != os.path.dirname(younger) else ''
            action = 'Skipping' if skip else 'Checking'
            print(f'{action} {comparer.report_context()}')
            Logger.stage_info_push(f'{action} {comparer.report_context()}')
            errors = BreakingChangeDetection.execute_comparison(older, younger) if not skip else []
            if errors:
                result = f'Error: breaking change: {comparer.report_context()}'
                all_errors = '\n...'.join(errors)  # each errors line ends with  \n
                Logger.log_error_or_warning(f'{result}\n{all_errors}')
                file_path = ChangeReport.__trace_to_source_schema(younger)
                ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.SCHEMAS, file_path)
                result = '; {}<br />{}'.format(result.replace('->', '&rarr;'), all_errors.replace('\n', ChangeReport.__BR))
            else:
                result = msg or '; Conformal with semantic versioning'
            if patched_in_milestone:
                result = f'{result}; patched in {patched_in_milestone}'
            else:
                MigrationGuide(older, younger)
            Logger.stage_info_pop()
        return result

    @staticmethod
    def __catch_changes_of_published_schemas(kind: str, younger: str) -> str:
        result = ''
        if SchemaInfo.is_in_remote(kind) and SchemaInfo.get_remote_schema_status(kind) in [SchemaInfo.PUBLISHED,
                                                                                           SchemaInfo.OBSOLETE]:
            remote = SchemaInfo.get_remote_generated_schema_path(younger)
            local_schema = Utility.load_md(younger)  # read as text
            remote_schema = Utility.load_md(remote)  # read as text
            n_remote = len(remote_schema)
            if ''.join(local_schema) != ''.join(remote_schema):
                for i, local_line in enumerate(local_schema):
                    if Constants.LICENSE_KEY in local_line:  # if this changed it is a side effect, skip
                        continue
                    if i < n_remote and local_line != remote_schema[i]:
                        source = ChangeReport.__trace_to_source_schema(younger)
                        fn = os.path.join(os.path.basename(os.path.dirname(os.path.dirname(source))),
                                          os.path.basename(os.path.dirname(source)),
                                          os.path.basename(source))
                        result = (f'\n**Error**: An already published schema changed: {kind}\n'
                                  f'   First change in line {i + 1}: {local_line.strip()} published: '
                                  f'{remote_schema[i].strip()}.\n'
                                  f'   _Please rollback changes to {fn}._')
                        break
        return result

    @staticmethod
    def __trace_to_source_schema(generated_path: str) -> str:
        gt = os.path.basename(os.path.dirname(generated_path))
        xls = os.path.splitext(os.path.basename(generated_path))[0] + Constants.EXCEL_EXTENSION
        if gt == Constants.REFERENCE_DATA_GROUP_TYPE:
            xls = f'{Constants.REF_DATA_SCHEMA_WORKBOOK_PREFIX}{xls}'
        xls = os.path.join(Constants.SCHEMA_ROOT, *Constants.PROPOSALS_FOLDER, gt, xls)
        if os.path.isfile(xls):
            return str(xls)
        js = os.path.splitext(os.path.basename(generated_path))[0] + Constants.JSON_EXTENSION
        return str(os.path.join(Constants.SCHEMA_ROOT, *Constants.AUTHORING_FOLDER, gt, js))

    def __save_report(self, community_repo: CommunityRepo):
        if not self.last_upd:
            return
        MigrationGuide.prepare_milestone_folder(self.next_milestone)
        path = self.__get_change_report_path_with_date(self.last_upd)
        dirname = os.path.dirname(path)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        Utility.save_md(self.lines, path)
        path = self.get_change_report_path()
        content = Utility.load_md(path)
        search_hdr = f'# Milestone {self.next_milestone}'
        search_lnk = f'Detailed report of changes _after_ ' \
                     f'[{self.last_upd}](./{Constants.CHANGE_REPORTS_FOLDER}/ChangeReport-{self.last_upd}.md).'
        for i, line in enumerate(content):
            if line.startswith(search_hdr) and \
                    ((i + 1 < len(content) and (content[i + 1].startswith(search_lnk))) or
                     (i + 2 < len(content) and (content[i + 2].startswith(search_lnk)))):
                return  # we found a header already
        # New milestone case
        content.extend(
            ['\n', '\n', f'{search_hdr} Tag {Constants.MILESTONE_NEXT_TAG}' + '\n',
             '\n', search_lnk + '\n'])  # add a header and link to the new change report
        Utility.save_md(content, path)
        change_report_paths = community_repo.remote_change_report_paths()
        for file_name, community_path in change_report_paths.items():
            if os.path.isfile(community_path):
                lines = Utility.load_md(community_path)
                l_path = os.path.join(dirname, file_name)
                wrote = Utility.save_md(lines, l_path)
                if wrote:
                    print(f'Updated {l_path}')

    def __analyse(self, kind: str, schema: dict) -> str:
        if Constants.is_generic_entity_type(kind):
            return 'Original version 1.0.0 frozen'
        if _ := ChangeReport.__is_patched(kind):
            return 'Patched'  # there is already a note about the which milestone was patched
        self.home_group_type = EntityInfo.from_kind(kind).group_type
        b_schema = Utility.load_json(self.baseline_schemas[kind])
        self.__swap_file_with_kind_reference(schema)
        a_as_str = json.dumps(schema)
        b_as_str = json.dumps(b_schema)
        b_as_str = b_as_str.replace(self.AUTHORITY_VARIABLE, Constants.DEFAULT_KIND_AUTHORITY)
        b_schema = json.loads(b_as_str).get('schema')
        b_as_str = json.dumps(b_schema)
        str_equal = a_as_str == b_as_str
        report = []
        self.__count = 0
        self.__recursively_compare(schema, b_schema, report)
        if not report and str_equal:
            return 'No Changes'
        prefix = 'Changes: '
        if not report:
            return f'{prefix} in `x-osdu` extensions tags'
        if not str_equal:
            prefix += 'Differences: '
        return prefix + '; <br />'.join(report)

    def __swap_file_with_kind_reference(self, schema):
        if isinstance(schema, dict):
            for key, val in schema.items():
                if key == Constants.D_REF:
                    gt = os.path.basename(os.path.dirname(val))
                    if not gt:
                        gt = self.home_group_type
                    entity_version = os.path.basename(os.path.splitext(val)[0])
                    dep = self.dependencies.get(f'{gt}{Constants.SEPARATOR_UNESCAPED}{entity_version}')
                    if dep is not None:
                        schema[key] = dep[Constants.SYS_KIND]
                elif isinstance(val, (list, dict)):
                    self.__swap_file_with_kind_reference(val)
        elif isinstance(schema, list):
            for item in schema:
                self.__swap_file_with_kind_reference(item)

    def __recursively_compare(self, c_schema: Union[dict, list], b_schema: Union[dict, list], report: list):
        if isinstance(b_schema, dict):
            keys = self.__merge_keys(c_schema, b_schema)
            for key in keys:
                if key not in c_schema or key not in b_schema:
                    if not key.startswith('x-osdu'):
                        if key not in c_schema:
                            which = 'current'
                            what = 'removed from'
                        else:
                            which = 'baseline'
                            what = 'added to'
                        if key in self.JSON_KEYS:
                            report.append(f'{self.__key_in_context(self.__parent_key, key)} {what} {which} schema')
                        else:
                            report.append(f'{key} {what} {which} schema')
                else:
                    c = c_schema[key]
                    b = b_schema[key]
                    if isinstance(b, (dict, list)):
                        self.__parent_key = key
                        self.__recursively_compare(c, b, report)
                        self.__parent_key = ''  # reset
                    elif c != b:
                        report.append(f'Different values for {self.__key_in_context(self.__parent_key, key)}')
                    else:
                        self.__count += 1
        elif isinstance(b_schema, list):
            l_b = len(b_schema)
            l_c = len(c_schema)
            if l_c != l_b:
                report.append(f'Different array length; current schema {l_c}, baseline {l_b}')
            for i in range(min(l_c, l_b)):
                c = c_schema[i]
                b = b_schema[i]
                if isinstance(c, (dict, list)):
                    self.__recursively_compare(c, b, report)
                elif c != b:
                    report.append(f'Different values for index {i}: current "{c}" versus baseline "{b}"')
                else:
                    self.__count += 1

    @staticmethod
    def __key_in_context(parent_key: str, key: str) -> str:
        parts = []
        if parent_key != '':
            parts.append(parent_key)
        parts.append(key)
        return '.'.join(parts)

    @staticmethod
    def __merge_keys(c_schema: dict, b_schema: dict) -> list:
        keys = list(c_schema.keys())
        for key in b_schema:
            if key not in keys:
                keys.append(key)
        return keys

    @staticmethod
    def update_change_report_links():
        community_repo = CommunityRepo()
        if not community_repo.ok:
            return
        write_md = False
        last_upd = community_repo.last_update_date()
        path = ChangeReport.__get_change_report_path_with_date(last_upd)
        path_dir = os.path.dirname(path)
        if not os.path.isfile(path):
            return  # too early yet, file does not exist yet, nothing to update.
        lines = Utility.load_md(str(path))
        e_to_md = EntityTypeToMarkdown()
        for i, line in enumerate(lines):
            if line.startswith(ChangeReport.__MISSING_LINK):
                parts = line.split(ChangeReport.__FIXED_TAG)
                if len(parts) > 2:
                    kind = parts[1]
                    fixed_kind = f'|{ChangeReport.__hyperlinked_kind(e_to_md, kind, path_dir)}'
                    non_link = f'{ChangeReport.__MISSING_LINK}{kind}{ChangeReport.__FIXED_TAG}'
                    new_line = line.replace(non_link, fixed_kind)
                    lines[i] = new_line
                    write_md = True
        if write_md:
            Utility.save_md(lines, path)

    def __get_older_sem_version_file(self, kind: str) -> str:
        kind_key = '.'.join(kind.split(':')[2:])
        if Constants.SEPARATOR_UNESCAPED not in kind_key:
            kind_key = f'{Constants.ABSTRACT}{Constants.SEPARATOR_UNESCAPED}{kind_key}'
        for key, dep in self.dependencies.items():
            if dep.get(Constants.SUPERSEDED_BY, '') == kind_key:
                gt = key.split(Constants.SEPARATOR_UNESCAPED)[0]
                en = f'{key.split(Constants.SEPARATOR_UNESCAPED)[-1]}{Constants.JSON_EXTENSION}'
                file = os.path.join(Constants.SCHEMA_ROOT, *Constants.GENERATED_FOLDER, gt, en)
                if os.path.isfile(file):
                    return str(file)
                else:
                    return ''
        return ''

    @staticmethod
    def __is_patched(kind: str) -> str:
        if not ChangeReport.__MILESTONE_PATCHES:
            ChangeReport.__MILESTONE_PATCHES = Utility.load_json(ChangeReport.__MILESTONE_PATCHES_PATH)
            if ChangeReport.__MILESTONE_PATCHES is None:
                ChangeReport.__MILESTONE_PATCHES = {}
        for milestone, patches in ChangeReport.__MILESTONE_PATCHES.items():
            if kind in patches:
                return milestone
        return ''


if __name__ == '__main__':
    MigrationGuide.milestone_readme()
