import os
import pathlib
from typing import Union

from Scripts.Constants import Constants
from Scripts.Logger import Logger
from Scripts.EntityTypeToMarkdown import EntityTypeToMarkdown


class IndexerHintsReport(object):
    __FMT = '|{}|'
    HINTS = {}

    @staticmethod
    def reset():
        IndexerHintsReport.HINTS = {}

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
        if comment == '':
            comment = '-'
        record = IndexerHintsReport.__FMT.format('|'.join([kind, ck, ih, comment]))
        if kind not in IndexerHintsReport.HINTS:
            IndexerHintsReport.HINTS[kind] = []
        IndexerHintsReport.HINTS[kind].append(record)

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
        for k in sorted(IndexerHintsReport.HINTS.keys()):
            gt_it = k.split(':')[2]
            et = gt_it.split(Constants.SEPARATOR_UNESCAPED)[-1] + '.' + k.split(':')[-1]
            md = et_to_md.find_markdown_for_entity(et)
            if Constants.SEPARATOR_UNESCAPED in k:
                gt = gt_it.split(Constants.SEPARATOR_UNESCAPED)[0]
            elif 'Abstract' in k:
                gt = 'abstract'
            elif gt_it == 'Manifest':
                gt = gt_it
            else:
                gt = 'unknown group-type'
            if gt != last_gt:
                lines.extend(['', Constants.BACK_TO_TOC, '', '## {}'.format(gt)])
                last_gt = gt
                lines.extend(IndexerHintsReport.__header())
            if md is not None:
                ref = pathlib.Path(os.path.relpath(md, e_r_path)).as_posix()
                link = '&rarr; [{}]({})'.format(k, ref)
                for r in IndexerHintsReport.HINTS[k]:
                    r = r.replace(k, link)
                    lines.append(r)
            else:
                et_to_md.set_re_run_flag()
                Logger.log_error_or_warning('Warning: md-file for {} does not yet exist. Re-run.'.format(k))
        lines.extend(['', Constants.BACK_TO_TOC])
        return lines

    @staticmethod
    def path() -> str:
        return os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, 'IndexerHintsReport.md')

    @staticmethod
    def save(e_to_md: EntityTypeToMarkdown):
        path = IndexerHintsReport.path()
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding=Constants.UTF8, newline='\n') as text_file:
            text_file.writelines('\n'.join(IndexerHintsReport.report(e_to_md)))
