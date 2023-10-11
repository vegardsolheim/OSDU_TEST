from Scripts.Constants import Constants


class ProposalConstants(object):
    HDR_OBJ_ROW = 1
    HDR_PRP_ROW = 4
    HDR_OBJ = ['Version', 'Object Name', 'Title', 'Description', 'Group Type',
               'Governance Model', 'Governance Authorities', 'Supported File Formats', 'Superseding Kind']
    HDR_VERSION = 0
    HDR_ENTITY_TYPE = 1
    HDR_TITLE = 2
    HDR_DESCRIPTION = 3
    HDR_GROUP_TYPE = 4
    HDR_GOV_MODEL = 5
    HDR_GOV_AUTHORITIES = 6
    HDR_OBJ_REQUIRED = HDR_GOV_AUTHORITIES
    HDR_SUPPORTED_FORMATS = 7
    HDR_SUPERSEDING_KIND = 8
    HDR_PRP = ['Name', 'Title', 'Description', 'Type', 'Format', 'Constant', 'Example', 'Referenced Object',
               'RO Version', 'RO Group Type', 'Is Required?', 'Is Derived?', 'Is Indexed?', 'State', 'Action',
               'Frame of Reference', 'Authority', 'Publication', 'Revision', 'Existing Standard']
    HDR_REVIEW = ['Proposal', 'Operators', 'Additional Comments']
    HDR_PRP_NAM = 0
    HDR_PRP_TIT = 1
    HDR_PRP_DSC = 2
    HDR_PRP_TYP = 3
    HDR_PRP_FMT = 4
    HDR_PRP_CON = 5
    HDR_PRP_EXP = 6
    HDR_PRP_RFO = 7
    HDR_PRP_ROV = 8
    HDR_PRP_GRP = 9
    HDR_PRP_REQ = 10
    HDR_PRP_DRV = 11
    HDR_PRP_IDX = 12
    HDR_PRP_STS = 13
    HDR_PRP_ACT = 14
    HDR_PRP_FOR = 15
    HDR_PRP_ATA = 16
    HDR_PRP_ATP = 17
    HDR_PRP_ATR = 18
    HDR_PRP_EST = 19
    STATE = HDR_PRP[HDR_PRP_STS]
    ACTION = HDR_PRP[HDR_PRP_ACT]
    PRIMITIVES = ['object', 'string', 'number', 'integer', 'boolean', 'const']
    VALIDATION_SHEET = 'Validation'
    VIRTUAL_PROPERTIES_SHEET = 'VirtualPropertiesSpecification'
    INCLUDED_FRAGMENTS_SHEET = 'IncludedSchemaFragments'
    PROPOSAL_TEMPLATE = Constants.PROPOSAL_TEMPLATE
