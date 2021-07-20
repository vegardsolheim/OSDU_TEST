from Scripts.Constants import Constants


class EntityInfo(object):
    def __init__(self):
        self.group_type_folder = None
        self.group_type = None
        self.entity_type = None
        self.major_version = None
        self.minor_version = None
        self.patch_version = None
        self.description = None
        self.title = None

    def version(self):
        return '{}.{}.{}'.format(self.major_version, self.minor_version, self.patch_version)

    def entity_version(self) -> str:
        return '{}.{}'.format(self.entity_type, self.version())

    def kind_entity_type(self) -> str:
        return '{}{}{}'.format(self.group_type, Constants.SEPARATOR_UNESCAPED, self.entity_type)

    def is_ok(self):
        return self.group_type is not None and \
               self.group_type_folder is not None and \
               self.entity_type is not None and \
               self.major_version is not None and \
               self.minor_version is not None and \
               self.patch_version is not None and \
               self.description is not None and \
               self.title is not None
