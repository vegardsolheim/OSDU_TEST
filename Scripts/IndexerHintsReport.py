import os
import pathlib
from typing import Union

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import Logger
from Scripts.EntityTypeToMarkdown import EntityTypeToMarkdown
from Scripts.EntityInfo import EntityInfo


class IndexerHintsReport(object):
    __FMT = '|{}|'
    HINTS = {}
    MODES = {}
    __PATCH_KIND = 'osdu:wks:reference-data--ReferenceValueUpgradeLookUp:1.0.0'
    __PATCH_FOR_UPGRADE_LOOKUP = {
        "data.UsingKinds.AnyKind[].SearchModeID": "object",
        "data.LookUp.AnyReferenceDataRecordID.SupersededBy": "object"
    }

    @staticmethod
    def reset():
        IndexerHintsReport.HINTS = {}
        IndexerHintsReport.MODES = {}

    def __init__(self):
        pass  # all static

    @staticmethod
    def add_indexer_hint(kind: str, ck: str, indexer_hint: Union[dict, None], comment: str):
        if ck.endswith('meta[]'):
            return
        if indexer_hint is None:
            ih = 'object (default)'
        else:
            ih = indexer_hint.get(Constants.TYPE, 'Incorrect indexer hint')
        if not comment:
            comment = '-'
        record = IndexerHintsReport.__FMT.format('|'.join([kind, ck, ih, comment]))
        if kind not in IndexerHintsReport.HINTS:
            IndexerHintsReport.HINTS[kind] = []
        IndexerHintsReport.HINTS[kind].append(record)
        modes = IndexerHintsReport.MODES.get(kind, {})
        modes[ck] = ih.split(' ')[0]
        if kind == IndexerHintsReport.__PATCH_KIND:
            for k, v in IndexerHintsReport.__PATCH_FOR_UPGRADE_LOOKUP.items():
                modes[k] = v
        IndexerHintsReport.MODES[kind] = modes

    @staticmethod
    def hint_per_kind_and_cumulative(kind: str, cumulative: str) -> str:
        if kind in IndexerHintsReport.HINTS:
            for item in IndexerHintsReport.HINTS[kind]:
                parts = item.split('|')
                if parts[2] == cumulative:
                    return parts[3]
        return ''

    @staticmethod
    def __header() -> list:
        return [IndexerHintsReport.__FMT.format('|'.join(['Kind', 'Cumulative Name', 'Indexer Hint', 'Comment'])),
                IndexerHintsReport.__FMT.format('|'.join(['----', '----', '----', '----']))]

    @staticmethod
    def report(et_to_md: EntityTypeToMarkdown) -> list:
        lines = [Constants.TOC_ANCHOR, '### Table of Contents', ' ', '[[_TOC_]]', ' ',
                 '# About Indexer Hints ', ' ',
                 'OSDU Data Definitions decorates arrays of objects with hints to the (Elastic) indexer. The hints '
                 'refer to Elastic terminology. Further documentation is available via the following links:',
                 '* **object** (which is also the default), see [Elastic documentation for `object`]'
                 '(https://www.elastic.co/guide/en/elasticsearch/reference/master/object.html#object)',
                 '* **flattened**, see [Elastic documentation for `flattened`]'
                 '(https://www.elastic.co/guide/en/elasticsearch/reference/master/flattened.html#flattened)',
                 '* **nested**, see [Elastic documentation for `nested`]'
                 '(https://www.elastic.co/guide/en/elasticsearch/reference/master/nested.html#nested)', ' ',
                 '# Indexer Hints per Kind', ' ']
        last_gt = ''
        e_r_path = os.path.dirname(IndexerHintsReport.path())
        for k in sorted(IndexerHintsReport.HINTS.keys(), key=str.casefold):
            ei = EntityInfo.from_kind(k)
            et = ei.entity_version()
            gt_by_kind = k.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[0]
            gt = gt_by_kind if ei.group_type not in [gt_by_kind, Constants.ABSTRACT] else ei.group_type
            prefix = 'Pseudo-' if gt.lower() in Constants.NO_SYSTEM_PROPERTIES_GROUP_TYPES else ''
            md = et_to_md.find_markdown_for_entity(et)
            if gt != last_gt:
                lines.extend(['', Constants.BACK_TO_TOC, '', f'## {prefix}Group-Type {gt.lower()}', ''])
                last_gt = gt
                lines.extend(IndexerHintsReport.__header())
            if md is not None:
                ref = pathlib.Path(os.path.relpath(md, e_r_path)).as_posix()
                link = f'&rarr; [{k}]({ref})'
                for r in IndexerHintsReport.HINTS[k]:
                    r = r.replace(k, link)
                    lines.append(r)
            else:
                et_to_md.set_re_run_flag()
                Logger.log_error_or_warning(f'Warning: md-file for {k} does not yet exist. Re-run.')
        lines.extend(['', Constants.BACK_TO_TOC])
        return lines

    @staticmethod
    def path() -> str:
        return str(os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, 'IndexerHintsReport.md'))

    @staticmethod
    def __json_path() -> str:
        return str(os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, 'IndexerHints.json'))

    @staticmethod
    def save(e_to_md: EntityTypeToMarkdown):
        path = IndexerHintsReport.path()
        os.makedirs(os.path.dirname(path), exist_ok=True)
        Utility.save_json(IndexerHintsReport.MODES, IndexerHintsReport.__json_path())
        Utility.save_md(IndexerHintsReport.report(e_to_md), path)

    @staticmethod
    def get_indexing_mode(kind: str, property_path: str) -> str:
        if '[]' not in property_path:
            return 'simple'
        if not IndexerHintsReport.MODES:
            IndexerHintsReport.MODES = Utility.load_json(IndexerHintsReport.__json_path())
        if modes := IndexerHintsReport.MODES.get(kind, {}):
            r_p = reversed(modes.keys())
            for path in r_p:
                if property_path.startswith(path):
                    return modes[path]
        return 'object'

    @staticmethod
    def get_indexing_modes(kind: str, property_path: str) -> list[str]:
        if '[]' not in property_path:
            return ['simple']
        if not IndexerHintsReport.MODES:
            IndexerHintsReport.MODES = Utility.load_json(IndexerHintsReport.__json_path())
        modes = []
        if idx_modes := IndexerHintsReport.MODES.get(kind, {}):
            r_p = idx_modes.keys()
            for path in r_p:
                if property_path.startswith(path):
                    modes.append(idx_modes[path])
        return modes
