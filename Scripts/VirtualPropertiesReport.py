import os
import pathlib
from typing import Tuple

from Scripts.Constants import Constants
from Scripts.Logger import Logger
from Scripts.EntityTypeToMarkdown import EntityTypeToMarkdown


class VirtualPropertiesReport(object):
    __FMT = '|{}|'
    ACTUAL = 'actual'
    SCHEMA = 'schema'
    NAME = 'name'
    COMMENT = 'comment'
    SPC_PRIORITY = dict()

    def __init__(self):
        pass  # all static

    @staticmethod
    def add_virtual_location(kind: str, ck: str, actual_priority: dict, priority: list):
        if ck.endswith('meta[]'):
            return
        vps = VirtualPropertiesReport.SPC_PRIORITY.get(kind, {})
        vps[VirtualPropertiesReport.ACTUAL] = actual_priority
        vps[VirtualPropertiesReport.SCHEMA] = priority

        VirtualPropertiesReport.SPC_PRIORITY[kind] = vps

    @staticmethod
    def add_virtual_name(kind: str, ck: str, name_priority: list):
        if ck.endswith('meta[]'):
            return
        vps = VirtualPropertiesReport.SPC_PRIORITY.get(kind, {})
        vps[VirtualPropertiesReport.NAME] = name_priority
        VirtualPropertiesReport.SPC_PRIORITY[kind] = vps

    @staticmethod
    def __header() -> list:
        h_loc = '`{}`<br>({})'.format(Constants.VIRTUAL_DEFAULT_LOCATION, 'Priority List')
        h_nam = '`{}`<br>({})'.format(Constants.VIRTUAL_DEFAULT_NAME, 'Priority List')
        return [VirtualPropertiesReport.__FMT.format('|'.join(['Kind', h_loc, h_nam, 'Comment'])),
                VirtualPropertiesReport.__FMT.format('|'.join(['----', '----', '----', '----']))]

    @staticmethod
    def report(et_to_md: EntityTypeToMarkdown) -> list:
        lines = [Constants.TOC_ANCHOR, '### Table of Contents', ' ', '[[_TOC_]]', ' ',
                 '# List of Default Virtual Priorities',
                 'The tables below list entity types with spatial location information and/or names.',
                 '1. `data.VirtualProperties.DefaultLocation`: '
                 'Suggested default priority order for location selection, e.g., in a spatial indexer.',
                 '2. `data.VirtualProperties.DefaultName`: '
                 'Cumulative property name for where to get the default name.']
        last_gt = ''
        e_r_path = os.path.dirname(VirtualPropertiesReport.path())
        for k in sorted(VirtualPropertiesReport.SPC_PRIORITY.keys()):
            gt_it = k.split(':')[2]
            et = gt_it.split(Constants.SEPARATOR_UNESCAPED)[-1] + '.' + k.split(':')[-1]
            md = et_to_md.find_markdown_for_entity(et)
            if Constants.SEPARATOR_UNESCAPED in k:
                gt = gt_it.split(Constants.SEPARATOR_UNESCAPED)[0]
            elif 'Abstract' in k:
                gt = 'abstract'
            elif gt_it == 'Manifest':
                gt = gt_it.lower()
            else:
                gt = 'unknown group-type'
            pr, pc, nm = VirtualPropertiesReport.__get_priority_order_and_comments(k)
            if gt == Constants.TYPE or gt in Constants.NO_SYSTEM_PROPERTIES_GROUP_TYPES or \
                    (not pr and not pc and not nm):
                continue  # skip this
            if gt != last_gt:
                lines.extend(['', Constants.BACK_TO_TOC, '', '## {}'.format(gt)])
                last_gt = gt
                lines.extend(VirtualPropertiesReport.__header())

            if md is not None:
                ref = pathlib.Path(os.path.relpath(md, e_r_path)).as_posix()
                link = '&rarr; [{}]({})'.format(k, ref)
            else:
                link = k
                Logger.log_error_or_warning(
                    'Warning: md-file for {} does not yet exist. Re-run.'.format(link)
                )
            r = '{} | {} | {} | {}'.format(link, '<br>'.join(pr), '<br>'.join(nm), '<br>'.join(pc))
            r = VirtualPropertiesReport.__FMT.format(r)
            lines.append(r)
        lines.extend(['', Constants.BACK_TO_TOC])
        return lines

    @staticmethod
    def __get_priority_order_and_comments(k: str) -> Tuple[list, list, list]:
        pr = []
        pc = []
        c_prefix = ''
        if VirtualPropertiesReport.SPC_PRIORITY[k].get(VirtualPropertiesReport.SCHEMA, []) == 0:
            c_prefix = 'No spatial property; '
        elif len(VirtualPropertiesReport.SPC_PRIORITY[k].get(VirtualPropertiesReport.ACTUAL, [])) < \
                len(VirtualPropertiesReport.SPC_PRIORITY[k].get(VirtualPropertiesReport.SCHEMA, [])):
            c_prefix = 'Incorrect spatial priority definition; '
        for idx in sorted(VirtualPropertiesReport.SPC_PRIORITY[k].get(VirtualPropertiesReport.ACTUAL, {}).keys()):
            item = VirtualPropertiesReport.SPC_PRIORITY[k][VirtualPropertiesReport.ACTUAL][idx]
            pr.append('{}: {}'.format(idx + 1, item.get(VirtualPropertiesReport.NAME, 'error')))
            pc.append(c_prefix + item.get(VirtualPropertiesReport.COMMENT, 'error'))
        nm = VirtualPropertiesReport.SPC_PRIORITY[k].get(VirtualPropertiesReport.NAME, [])
        if len(pc) == 1:
            pr[0] = pr[0][2:]
            pc = []  # if there is only one choice, no comment
        elif VirtualPropertiesReport.__all_equal_in_list(pc):
            pc = [pc[0]] if pc else []
        if c_prefix not in ['', 'No spatial property; ']:
            Logger.log_error_or_warning('Error {} for kind {}'.format(c_prefix[:-2], k))
        return pr, pc, nm

    @staticmethod
    def __all_equal_in_list(lst):
        return lst[:-1] == lst[1:]

    @staticmethod
    def path() -> str:
        return os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, 'VirtualPropertiesReport.md')

    @staticmethod
    def save(e_to_md: EntityTypeToMarkdown):
        path = VirtualPropertiesReport.path()
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding='utf-8') as text_file:
            text_file.writelines('\n'.join(VirtualPropertiesReport.report(e_to_md)))

    @classmethod
    def finalize(cls, kind: str):
        if kind not in VirtualPropertiesReport.SPC_PRIORITY:
            VirtualPropertiesReport.SPC_PRIORITY[kind] = {VirtualPropertiesReport.ACTUAL: {},
                                                          VirtualPropertiesReport.SCHEMA: [],
                                                          VirtualPropertiesReport.NAME: []}
        else:
            vpr = VirtualPropertiesReport.SPC_PRIORITY[kind]
            if len(vpr.get(VirtualPropertiesReport.NAME, [])) == 0:
                vpr[VirtualPropertiesReport.NAME] = ['No name found']
            if len(vpr.get(VirtualPropertiesReport.ACTUAL, [])) == 0:
                VirtualPropertiesReport.SPC_PRIORITY[kind][VirtualPropertiesReport.ACTUAL] = {
                    0: {VirtualPropertiesReport.NAME: 'No location', VirtualPropertiesReport.COMMENT: '-'}}
