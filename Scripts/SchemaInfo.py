class SchemaInfo(object):
    STATUS = 'DEVELOPMENT'

    def __init__(self, kind: str):
        self.kind = kind
        parts = kind.split(':')
        self.authority = parts[0]
        self.source = parts[1]
        self.entity = parts[2]
        versions = parts[3].split('.')
        self.major = int(versions[0])
        self.minor = int(versions[1])
        self.patch = int(versions[2])

    def get_info(self) -> dict:
        si = {
            "schemaIdentity": {
                "authority": self.authority,
                "source": self.source,
                "entityType": self.entity,
                "schemaVersionMajor": self.major,
                "schemaVersionMinor": self.minor,
                "schemaVersionPatch": self.patch,
                "id": self.kind
            },
            "createdBy": "OSDU Data Definition Group",
            "scope": "SHARED",
            "status": self.STATUS
        }
        return si
