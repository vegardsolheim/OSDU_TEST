import os
import pathlib
import copy
from typing import Tuple

from Scripts.Constants import Constants
from Scripts.Logger import Logger
from Scripts.VirtualProperties import VirtualProperties
from Scripts.EntityTypeToMarkdown import EntityTypeToMarkdown


class VirtualPropertiesReport(object):
    __FMT = '|{}|'
    ACTUAL_LOC = 'actual.defaultLocations'
    ACTUAL_NAM = 'actual.defaultNames'
    SCHEMA_LOC = 'schema.defaultLocations'
    SCHEMA_NAM = 'schema.defaultNames'
    NAME = 'name'
    COMMENT = 'comment'
    NO_NAM = 'No name found'
    NO_LOC = 'No location defined in schema'
    SPC_PRIORITY = {}

    def __init__(self):
        pass  # all static

    @staticmethod
    def reset():
        VirtualPropertiesReport.SPC_PRIORITY = {}

    @staticmethod
    def __empty():
        return copy.deepcopy({VirtualPropertiesReport.ACTUAL_LOC: {},
                              VirtualPropertiesReport.SCHEMA_LOC: [],
                              VirtualPropertiesReport.ACTUAL_NAM: [],
                              VirtualPropertiesReport.SCHEMA_NAM: []})

    @staticmethod
    def add_virtual_location(kind: str, ck: str, actual_priority: dict):
        if ck.endswith('meta[]'):
            return
        vps = VirtualPropertiesReport.SPC_PRIORITY.get(kind, {})
        vps[VirtualPropertiesReport.ACTUAL_LOC] = actual_priority
        VirtualPropertiesReport.SPC_PRIORITY[kind] = vps

    @staticmethod
    def add_virtual_name(kind: str, ck: str, name_priority: list):
        if ck.endswith('meta[]'):
            return
        vps = VirtualPropertiesReport.SPC_PRIORITY.get(kind, {})
        vps[VirtualPropertiesReport.ACTUAL_NAM] = name_priority
        VirtualPropertiesReport.SPC_PRIORITY[kind] = vps

    @staticmethod
    def __header() -> list:
        h_loc = '`{}`<br>({})'.format(Constants.VIRTUAL_DEFAULT_LOCATION, 'Priority List')
        h_nam = '`{}`<br>({})'.format(Constants.VIRTUAL_DEFAULT_NAME, 'Priority List')
        return [VirtualPropertiesReport.__FMT.format('|'.join(['Kind', h_loc, h_nam, 'Comment'])),
                VirtualPropertiesReport.__FMT.format('|'.join(['----', '----', '----', '----']))]

    @staticmethod
    def __generic_kind(kind: str, group_type: str)->str:
        parts = kind.split(':')
        et = parts[2].split(Constants.SEPARATOR_UNESCAPED)
        et[-1] = Constants.get_generic_entity_name_for_group_type(group_type)
        parts[2] = Constants.SEPARATOR_UNESCAPED.join(et)
        return ':'.join(parts)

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
            et = f'{gt_it.split(Constants.SEPARATOR_UNESCAPED)[-1]}.' + k.split(':')[-1]
            md = et_to_md.find_markdown_for_entity(et)
            if Constants.SEPARATOR_UNESCAPED in k:
                gt = gt_it.split(Constants.SEPARATOR_UNESCAPED)[0]
            elif 'Abstract' in k:
                gt = 'abstract'
            elif gt_it == 'Manifest':
                gt = gt_it.lower()
            else:
                gt = 'unknown group-type'
            generic = VirtualPropertiesReport.__generic_kind(k, gt)
            if gt in ['unknown group-type', Constants.TYPE, *Constants.NO_SYSTEM_PROPERTIES_GROUP_TYPES] or \
                    k == generic:
                continue  # skip this
            pr, pc, nm = VirtualPropertiesReport.__get_priority_order_and_comments(k)
            if gt != last_gt:
                lines.extend(['', Constants.BACK_TO_TOC, '', '## {}'.format(gt)])
                last_gt = gt
                lines.extend(VirtualPropertiesReport.__header())

            if md is not None:
                ref = pathlib.Path(os.path.relpath(md, e_r_path)).as_posix()
                link = '&rarr; [{}]({})'.format(k, ref)
            else:
                et_to_md.set_re_run_flag()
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
        sep = '; '
        loc_pr = []
        loc_cc = []
        lc_prefix = ''
        if len(VirtualPropertiesReport.SPC_PRIORITY[k].get(VirtualPropertiesReport.SCHEMA_LOC, [])) == 0:
            lc_prefix = VirtualPropertiesReport.NO_LOC + sep
        elif len(VirtualPropertiesReport.SPC_PRIORITY[k].get(VirtualPropertiesReport.ACTUAL_LOC, [])) < \
                len(VirtualPropertiesReport.SPC_PRIORITY[k].get(VirtualPropertiesReport.SCHEMA_LOC, [])):
            lc_prefix = 'Incorrect spatial priority definition' + sep
        for idx in sorted(VirtualPropertiesReport.SPC_PRIORITY[k].get(VirtualPropertiesReport.ACTUAL_LOC, {}).keys()):
            item = VirtualPropertiesReport.SPC_PRIORITY[k][VirtualPropertiesReport.ACTUAL_LOC][idx]
            loc_pr.append('{}: {}'.format(idx + 1, item.get(VirtualPropertiesReport.NAME, 'error')))
            pca = item.get(VirtualPropertiesReport.COMMENT, 'error')
            if pca == VirtualPropertiesReport.NO_LOC and lc_prefix.startswith(VirtualPropertiesReport.NO_LOC):
                loc_cc.append(pca)
            else:
                loc_cc.append(lc_prefix + pca)
        nm_ac = VirtualPropertiesReport.SPC_PRIORITY[k].get(VirtualPropertiesReport.ACTUAL_NAM, [])
        nm_sc = VirtualPropertiesReport.SPC_PRIORITY[k].get(VirtualPropertiesReport.SCHEMA_NAM, [])
        if len(nm_ac) != len(nm_sc):
            nm_cc = ['Inconsistent name definitions'] if nm_ac else [VirtualPropertiesReport.NO_NAM]
        else:
            nm_cc = VirtualPropertiesReport.__check_default_names(nm_ac, nm_sc)
        if len(loc_cc) == 1:
            loc_pr[0] = loc_pr[0][2:]
            loc_cc = [] if loc_cc[0] != VirtualPropertiesReport.NO_LOC else loc_cc
        elif VirtualPropertiesReport.__all_equal_in_list(loc_cc):
            loc_cc = [loc_cc[0]] if loc_cc else []
        if lc_prefix not in ['', VirtualPropertiesReport.NO_LOC + sep]:
            Logger.log_error_or_warning('Error {} for kind {}'.format(lc_prefix, k))
        return loc_pr, [*loc_cc, *nm_cc], nm_ac

    @staticmethod
    def __check_default_names(nm_ac: list, nm_sc: list) -> list:
        if len(nm_ac) == len(nm_sc):
            if len(nm_ac) == 1 and nm_ac[0] == nm_sc[0]:
                return []
            else:
                nm_ac_sorted = sorted(nm_ac)
                nm_sc_sorted = sorted(nm_sc)
                ok = True
                for i, nma in enumerate(nm_ac_sorted):
                    ok = ok and nma == nm_sc_sorted[i]
                return [] if ok else ['Incoherent names']
        return ['Incoherent names']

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
        with open(path, "w", encoding=Constants.UTF8, newline='\n') as text_file:
            text_file.writelines('\n'.join(VirtualPropertiesReport.report(e_to_md)))

    @staticmethod
    def finalize(kind: str):
        if kind not in VirtualPropertiesReport.SPC_PRIORITY:
            VirtualPropertiesReport.SPC_PRIORITY[kind] = VirtualPropertiesReport.__empty()
        else:
            vpr = VirtualPropertiesReport.SPC_PRIORITY[kind]
            if len(vpr.get(VirtualPropertiesReport.SCHEMA_NAM, [])) == 0:
                vpr[VirtualPropertiesReport.SCHEMA_NAM] = [VirtualPropertiesReport.NO_NAM]
            if len(vpr.get(VirtualPropertiesReport.ACTUAL_LOC, [])) == 0:
                VirtualPropertiesReport.SPC_PRIORITY[kind][VirtualPropertiesReport.ACTUAL_LOC] = {
                    0: {VirtualPropertiesReport.NAME: '-',
                        VirtualPropertiesReport.COMMENT: VirtualPropertiesReport.NO_LOC}}

    @staticmethod
    def add_virtual_from_schema(kind: str, schema):
        if isinstance(schema, dict) and kind not in VirtualPropertiesReport.SPC_PRIORITY:
            VirtualPropertiesReport.SPC_PRIORITY[kind] = VirtualPropertiesReport.__empty()
            VirtualPropertiesReport.SPC_PRIORITY[kind][
                VirtualPropertiesReport.SCHEMA_LOC] = \
                VirtualProperties.get_default_priority_from_schema(schema, Constants.VIRTUAL_DEFAULT_LOCATION)
            VirtualPropertiesReport.SPC_PRIORITY[kind][
                VirtualPropertiesReport.SCHEMA_NAM] = \
                VirtualProperties.get_default_priority_from_schema(schema, Constants.VIRTUAL_DEFAULT_NAME)
            VirtualProperties(schema.get(Constants.OSDU_VIRTUAL_PROPERTIES, {}))
