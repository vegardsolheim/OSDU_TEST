class ProposalGeneratorConstants(object):
    DEFAULT_SHEET = '1.0.0'

    # Header names including Schema Namespace
    HDR_NAMES = ['Version', 'Object Name', 'Title', 'Description', 'Group Type',
                 'Governance Model', 'Governance Authorities', 'Supported File Formats',
                 'Superseding Kind', 'Schema Namespace']

    HDR_ROW = 1
    HDR_VER = HDR_NAMES[0]
    HDR_NAM = HDR_NAMES[1]
    HDR_TIT = HDR_NAMES[2]
    HDR_DSC = HDR_NAMES[3]
    HDR_GTY = HDR_NAMES[4]
    HDR_GOV = HDR_NAMES[5]
    HDR_AUT = HDR_NAMES[6]
    HDR_SFT = HDR_NAMES[7]
    HDR_SSK = HDR_NAMES[8]
    HDR_SNS = HDR_NAMES[9]  # Schema Namespace

    # Record names for properties
    REC_NAMES = ['Name', 'Title', 'Description', 'Type', 'Format', 'Frame of Reference', 'Constant', 'Example',
                 'Authority', 'Publication', 'Revision', 'Referenced Object', 'RO Version', 'RO Group Type',
                 'Existing Standard', 'Is Required?', 'Is Derived?', 'Is Indexed?', 'Action', 'State',
                 'Additional Comments']
    REC_ROW = 4
    REC_NAM = REC_NAMES[0]
    REC_TIT = REC_NAMES[1]
    REC_DSC = REC_NAMES[2]
    REC_TYP = REC_NAMES[3]
    REC_FMT = REC_NAMES[4]
    REC_FOR = REC_NAMES[5]
    REC_CON = REC_NAMES[6]
    REC_EXA = REC_NAMES[7]
    REC_AUT = REC_NAMES[8]
    REC_PUB = REC_NAMES[9]
    REC_REV = REC_NAMES[10]
    REC_RFO = REC_NAMES[11]
    REC_ROV = REC_NAMES[12]
    REC_RGT = REC_NAMES[13]
    REC_STD = REC_NAMES[14]
    REC_IRQ = REC_NAMES[15]
    REC_IDR = REC_NAMES[16]
    REC_IDX = REC_NAMES[17]
    REC_ACT = REC_NAMES[18]
    REC_STS = REC_NAMES[19]
    REC_ACM = REC_NAMES[20]

    ABSTRACTIONS = ['abstract/AbstractFacility.', 'abstract/AbstractProject.', 'abstract/AbstractWorkProductComponent.',
                    'abstract/AbstractWPCGroupType.', 'abstract/AbstractWPCActivity.', 'abstract/AbstractMaster.',
                    'abstract/AbstractReferenceType.', 'abstract/AbstractCommonResources.']
    GROUP_TYPES = ['master-data', 'master-data/Facility', 'master-data/Project', 'master-data/SideCar',
                   'reference-data', 'abstract', 'work-product',
                   'work-product-component', 'work-product-component/Activity', 'work-product-component/SideCar',
                   'data-collection', 'dataset', 'dataset/File', 'dataset/FileCollection', 'content',
                   'type', 'nested', 'nested-allOf', '<Group Type>']

    # Schema Namespace constants
    DEFAULT_NAMESPACE = 'osdu:wks'
    SUPPORTED_NAMESPACES = ['osdu:wks', 'mining:wks', 'energistics:wks', 'opf:wks', 'custom:wks']

    # Namespace validation pattern (company:wks format)
    NAMESPACE_PATTERN = r'^[a-z0-9-]+:wks$'