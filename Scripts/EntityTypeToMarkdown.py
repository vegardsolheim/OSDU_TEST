import os
from typing import Union

from Scripts.Constants import Constants
from Scripts.Utility import Utility


class EntityTypeToMarkdown(object):
    def __init__(self):
        self.entity_md = dict()
        for md_file in Utility.find_files(Constants.ER_FOLDER, Constants.SCHEMA_ROOT, '*.md'):
            name = os.path.basename(md_file).split('.')[0]
            entity_version = os.path.basename(os.path.splitext(md_file)[0])
            self.entity_md[entity_version] = md_file
            if self.entity_md.get(name, md_file) >= md_file:
                self.entity_md[name] = md_file

    def find_markdown_for_entity(self, entity: str) -> Union[str, None]:
        return self.entity_md.get(entity)

    def find_markdown_for_kind(self, kind: str) -> Union[str, None]:
        if isinstance(kind, str) and len(kind.split(':')) == 4:
            entity_version = kind.split(':')[-2] + '.' + kind.split(':')[-1]
            entity_version = entity_version.split(Constants.SEPARATOR_UNESCAPED)[-1]
            return self.entity_md.get(entity_version)
        return None
