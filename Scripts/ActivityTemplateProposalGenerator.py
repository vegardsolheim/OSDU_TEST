import os
import xlsxwriter
from datetime import datetime


class ActivityTemplateProposalGenerator:
    """Enhanced ActivityTemplate proposal generator with full complexity support"""

    def __init__(self):
        self.workbook = None
        self.formats = {}

        # Enhanced parameter kind mapping (simple dropdown -> full OSDU reference)
        self.parameter_kind_mapping = {
            'DataObject': '{NAMESPACE}:reference-data--ParameterKind:DataObject:',
            'String': '{NAMESPACE}:reference-data--ParameterKind:String:',
            'Double': '{NAMESPACE}:reference-data--ParameterKind:Double:',
            'Integer': '{NAMESPACE}:reference-data--ParameterKind:Integer:',
            'Boolean': '{NAMESPACE}:reference-data--ParameterKind:Boolean:',
            'TimeIndex': '{NAMESPACE}:reference-data--ParameterKind:TimeIndex:'
        }

        # Enhanced validation lists
        self.max_occurs_options = ['1', '2', '3', '4', '5', '10', '-1 (Infinity)']
        self.default_value_types = [
            'None', 'StringParameter', 'DataQuantityParameter',
            'IntegerQuantityParameter', 'BooleanParameter',
            'DataObjectParameter', 'TimeIndexParameter'
        ]

        # Enhanced 24-column parameter structure
        self.parameter_columns = [
            'Title', 'Allowed Parameter Kind', 'Description', 'Is Input', 'Is Output',
            'Min Occurs', 'Max Occurs', 'Key Constraints', 'Constraint',
            'Data Object Content Type', 'Unit Quantity ID',
            'Property Type ID', 'Property Type Name',
            'Default Title', 'Default Selection', 'Default Value Type',
            'Default String Parameter', 'Default Data Quantity Parameter',
            'Default Integer Parameter', 'Default Boolean Parameter',
            'Default Data Object Parameter', 'Default Time Index Parameter',
            'Default Parameter Kind', 'Default UoM ID'
        ]

    def create_proposal(self, template_name, domain_l1, domain_l2, description,
                        namespace="osdu:wks", source="OSDU Forum"):
        """Create enhanced proposal workbook with full complexity support"""

        # Use OSDU Proposals folder structure
        schema_root = self.find_schema_root()
        proposals_dir = os.path.join(schema_root, "Proposals", "activity-templates")
        os.makedirs(proposals_dir, exist_ok=True)

        workbook_path = os.path.join(proposals_dir, f"ActivityTemplate_Proposal_{template_name}.xlsx")
        self.workbook = xlsxwriter.Workbook(workbook_path)

        # Create enhanced formats
        self.create_enhanced_formats()

        # Create enhanced validation data
        self.create_validation_sheet()

        # Create ActivityTemplate sheet
        self.create_activity_template_sheet(template_name, domain_l1, domain_l2,
                                            description, namespace, source)

        # Create enhanced 24-column Parameters sheet
        self.create_enhanced_parameters_sheet()

        # Create help/documentation sheet
        self.create_help_sheet()

        self.workbook.close()
        print(f"✅ Created enhanced proposal: {os.path.relpath(workbook_path, schema_root)}")
        return workbook_path

    def find_schema_root(self):
        """Find schema root directory"""
        current = os.getcwd()
        while current != os.path.dirname(current):
            if os.path.exists(os.path.join(current, "Scripts")):
                return current
            current = os.path.dirname(current)
        return os.getcwd()

    def create_enhanced_formats(self):
        """Create comprehensive Excel formatting styles"""
        self.formats = {
            'header': self.workbook.add_format({
                'bold': True,
                'bg_color': '#4F81BD',
                'font_color': 'white',
                'border': 1,
                'text_wrap': True,
                'align': 'center',
                'valign': 'vcenter'
            }),
            'subheader': self.workbook.add_format({
                'bold': True,
                'bg_color': '#B8CCE4',
                'border': 1,
                'text_wrap': True,
                'align': 'center'
            }),
            'data': self.workbook.add_format({
                'border': 1,
                'text_wrap': True,
                'valign': 'top'
            }),
            'required': self.workbook.add_format({
                'border': 1,
                'bg_color': '#FFE6E6',
                'text_wrap': True,
                'valign': 'top'
            }),
            'help': self.workbook.add_format({
                'border': 1,
                'bg_color': '#E6F3FF',
                'text_wrap': True,
                'valign': 'top',
                'font_size': 9
            }),
            'example': self.workbook.add_format({
                'border': 1,
                'bg_color': '#F0F8F0',
                'text_wrap': True,
                'italic': True,
                'font_size': 9
            })
        }

    def create_validation_sheet(self):
        """Create hidden validation sheet with dropdown lists"""

        validation_sheet = self.workbook.add_worksheet('Validation')
        validation_sheet.hide()  # Hide the validation sheet from users

        # Parameter Kind dropdown
        parameter_kinds = list(self.parameter_kind_mapping.keys())
        for i, kind in enumerate(parameter_kinds):
            validation_sheet.write(i, 0, kind)

        # Max Occurs dropdown
        for i, max_occurs in enumerate(self.max_occurs_options):
            validation_sheet.write(i, 1, max_occurs)

        # Default Value Types dropdown
        for i, default_type in enumerate(self.default_value_types):
            validation_sheet.write(i, 2, default_type)

        # Yes/No dropdown
        yes_no = ['Y', 'N']
        for i, yn in enumerate(yes_no):
            validation_sheet.write(i, 3, yn)

        # Define named ranges for validation
        self.workbook.define_name('ParameterKinds', f'=Validation!$A$1:$A${len(parameter_kinds)}')
        self.workbook.define_name('MaxOccursOptions', f'=Validation!$B$1:$B${len(self.max_occurs_options)}')
        self.workbook.define_name('DefaultValueTypes', f'=Validation!$C$1:$C${len(self.default_value_types)}')
        self.workbook.define_name('YesNo', f'=Validation!$D$1:$D$2')

    def create_activity_template_sheet(self, template_name, domain_l1, domain_l2,
                                       description, namespace, source):
        """Create enhanced ActivityTemplate definition sheet"""

        sheet = self.workbook.add_worksheet('ActivityTemplate')

        # Enhanced header information
        headers = [
            ['Template Name', template_name],
            ['Domain L1', domain_l1],
            ['Domain L2', domain_l2],
            ['Full Domain', f'{domain_l1}.{domain_l2}'],
            ['Description', description],
            ['Namespace', namespace],
            ['Source', source],
            ['Creation Date', datetime.now().strftime('%Y-%m-%d')],
            ['OSDU Version', 'ActivityTemplate.1.1.0'],
            ['Version Creation Reason', 'Initial creation']
        ]

        for i, (key, value) in enumerate(headers):
            sheet.write(i, 0, key, self.formats['header'])
            # Use required format for editable placeholder fields
            format_to_use = self.formats['required'] if value in ['YourDomain', 'YourSubDomain',
                                                                  '[Fill in template description]'] else self.formats[
                'data']
            sheet.write(i, 1, value, format_to_use)

        # Add help text
        sheet.write(len(headers) + 1, 0, 'INSTRUCTIONS:', self.formats['subheader'])
        help_text = """1. Fill in the template metadata above
2. Update Domain L1 and L2 to match your use case
3. Provide a meaningful description
4. Go to Parameters sheet to define template parameters
5. Save and run: python ActivityTemplateWorkflow.py parse -name YourTemplateName"""
        sheet.write(len(headers) + 1, 1, help_text, self.formats['help'])

        # Set column widths
        sheet.set_column(0, 0, 25)
        sheet.set_column(1, 1, 50)

    def create_enhanced_parameters_sheet(self):
        """Create enhanced 24-column parameters sheet with validation and examples"""

        sheet = self.workbook.add_worksheet('Parameters')

        # Write enhanced column headers
        for col, header in enumerate(self.parameter_columns):
            sheet.write(0, col, header, self.formats['header'])

        # Add help row explaining each column with clear REQUIRED vs optional guidance
        help_texts = [
            'REQUIRED: Parameter display name',
            'REQUIRED: Dropdown - DataObject, String, Double, Integer, Boolean, TimeIndex',
            'REQUIRED: Detailed description of what this parameter does',
            'REQUIRED: Y if this is an input parameter, N otherwise',
            'REQUIRED: Y if this is an output parameter, N otherwise',
            'REQUIRED: Minimum occurrences (usually 1)',
            'REQUIRED: Maximum occurrences (use -1 for unlimited/infinity)',
            'For array alignment: Parameter name(s) (e.g., "Fluid Phase, Contact Depth")',
            'Text description of constraints (rarely needed)',
            'REQUIRED for DataObject: OSDU kind (e.g., "work-product-component--WellLog")',
            'Either this OR Property Type: Unit quantity reference',
            'Either this OR Unit Quantity: Property type ID',
            'If Property Type ID provided: Property type display name',
            'If default provided: Title or name for the default value',
            'If default provided: Description of how default was selected',
            'If default provided: Type (StringParameter, DataQuantityParameter, etc.)',
            'If StringParameter default: The string value (e.g., "GR")',
            'If DataQuantityParameter default: Value with unit (e.g., "150.0 gAPI")',
            'If IntegerQuantityParameter default: Integer value (e.g., 100)',
            'If BooleanParameter default: true or false',
            'If DataObjectParameter default: Reference to data object',
            'If TimeIndexParameter default: Time index value',
            'If default provided: REQUIRED - Parameter kind for default',
            'If default provided: Unit of measure reference'
        ]

        for col, help_text in enumerate(help_texts):
            sheet.write(1, col, help_text, self.formats['help'])


# # EXAMPLES DISABLED - Users add their own parameters
#        # Add example parameter rows showing REQUIRED fields and default value examples
#        examples = [
#            # Example 1: String with default value (like "Curve ID" from VolumeOfShaleCalculation-GR)
#            [
#                'Curve ID', 'String', 'User selects the relevant Curve ID from the OSDU WellLog', 'Y', 'N',
#                '1', '-1', '', '', '',
#                '', '', '', 'Default Curve ID', 'Most commonly used curve',
#                'StringParameter', 'GR', '', '', '', '', '', 'String', ''
#            ],
#            # Example 2: Double with default value showing number format
#           [
#               'Lower Percentile Distribution', 'Double', 'Lower bound of input measurement distribution (e.g., 5%)',
#               'Y', 'N',
#               '1', '-1', '', '', '',
#               'energistics:eml21:UnitQuantity:1', '', '', 'Default Percentile', 'Standard lower percentile',
#               'DataQuantityParameter', '', '5.0', '', '', '', '', 'Double', 'energistics:eml21:UnitQuantity:1'
#           ],
#           # Example 3: DataObject output with KeyConstraints (no default)
#           [
#               'Fluid Statistics', 'DataObject',
#               'Statistics for calculated fluid volumes, aligned with Fluid Phase input', 'N', 'Y',
#               '1', '-1', 'Fluid Phase', '', 'work-product-component--FluidStatistics',
#               '', '', '', '', '',
#               'None', '', '', '', '', '', '', '', ''
#           ]
#       ]
#
#        for row_idx, example in enumerate(examples, start=2):
#            for col_idx, value in enumerate(example):
#                sheet.write(row_idx, col_idx, value, self.formats['example'])

        # Add validation to dropdown columns
        # Parameter Kind validation (column B, index 1)
        sheet.data_validation(f'B2:B1000', {
            'validate': 'list',
            'source': '=ParameterKinds'
        })

        # Is Input validation (column D, index 3)
        sheet.data_validation(f'D2:D1000', {
            'validate': 'list',
            'source': '=YesNo'
        })

        # Is Output validation (column E, index 4)
        sheet.data_validation(f'E2:E1000', {
            'validate': 'list',
            'source': '=YesNo'
        })

        # Max Occurs validation (column G, index 6)
        sheet.data_validation(f'G2:G1000', {
            'validate': 'list',
            'source': '=MaxOccursOptions'
        })

        # Default Value Type validation (column P, index 15)
        sheet.data_validation(f'P2:P1000', {
            'validate': 'list',
            'source': '=DefaultValueTypes'
        })

        # Set optimal column widths
        widths = [15, 20, 30, 8, 8, 8, 8, 15, 20, 25, 25, 25, 15, 15, 15, 15, 15, 15, 10, 10, 20, 15, 15, 10]
        for col, width in enumerate(widths):
            sheet.set_column(col, col, width)

        # Freeze header rows
        sheet.freeze_panes(2, 0)

    def create_help_sheet(self):
        """Create comprehensive help and documentation sheet"""

        sheet = self.workbook.add_worksheet('Help & Examples')

        help_content = [
            ['ENHANCED ACTIVITYTEMPLATE EXCEL WORKFLOW', ''],
            ['', ''],
            ['Key Features:', ''],
            ['✅ Simple dropdown values → Full OSDU references', ''],
            ['✅ MaxOccurs infinity support (-1)', ''],
            ['✅ Either/or Unit vs Property validation', ''],
            ['✅ Key Constraints for array parameter alignment', ''],
            ['✅ Complex default value support', ''],
            ['✅ 24 enhanced columns with validation', ''],
            ['✅ Based on real OSDU ActivityTemplate examples', ''],
            ['', ''],
            ['Important Rules:', ''],
            ['', ''],
            ['1. REQUIRED FIELDS (Must be filled for every parameter):', ''],
            ['   • Title: Parameter name', ''],
            ['   • Allowed Parameter Kind: Dropdown selection', ''],
            ['   • Description: What the parameter does', ''],
            ['   • Is Input: Y or N', ''],
            ['   • Is Output: Y or N', ''],
            ['   • Min Occurs: Usually 1', ''],
            ['   • Max Occurs: 1, 2, 3... or -1 for unlimited', ''],
            ['   • Data Object Content Type: REQUIRED only for DataObject parameters', ''],
            ['', ''],
            ['2. MaxOccurs Infinity:', ''],
            ['   Use -1 to represent unlimited occurrences', ''],
            ['   Example: -1 = infinite parameters allowed', ''],
            ['', ''],
            ['3. Data Object Content Types (OSDU Kind Patterns):', ''],
            ['   For DataObject parameters only, use OSDU kind patterns:', ''],
            ['   SINGLE VALUE (most common):', ''],
            ['   - work-product-component--SeismicHorizon', ''],
            ['   - work-product-component--WellLog', ''],
            ['   MULTIPLE VALUES (rare, use | separator):', ''],
            ['   - work-product-component--WellLog|work-product-component--WellboreMarker', ''],
            ['   Pattern: <group-type>--<entity-type>', ''],
            ['   ⚠️  Real templates typically use SINGLE content types', ''],
            ['   NOT application/json or MIME types!', ''],
            ['   Leave blank for non-DataObject parameters', ''],
            ['', ''],
            ['4. Either/Or Unit References:', ''],
            ['   Option A - Unit Quantity ID: Fill UnitQuantityID, leave PropertyType empty', ''],
            ['   Option B - Property Type: Fill PropertyTypeID + Name, leave UnitQuantity empty', ''],
            ['   NEVER fill both!', ''],
            ['', ''],
            ['5. Default Values (All Optional):', ''],
            ['   If providing a default value, fill these fields:', ''],
            ['   • Default Title: Name for the default', ''],
            ['   • Default Selection: How it was selected', ''],
            ['   • Default Value Type: REQUIRED if providing default', ''],
            ['   • Corresponding default field (e.g., Default String Parameter)', ''],
            ['   • Default Parameter Kind: REQUIRED if providing default', ''],
            ['   Examples:', ''],
            ['   - String: Default String Parameter = "GR"', ''],
            ['   - Number: Default Data Quantity Parameter = "150.0 gAPI"', ''],
            ['   - Integer: Default Integer Parameter = 100', ''],
            ['   - Boolean: Default Boolean Parameter = true', ''],
            ['', ''],
            ['6. Key Constraints (For Array Parameter Alignment):', ''],
            ['   When to use: Output arrays must match input array indices', ''],
            ['   SINGLE PARAMETER (most common):', ''],
            ['   - Fluid Phase', ''],
            ['   MULTIPLE PARAMETERS (use comma separator):', ''],
            ['   - Fluid Phase, Contact Depth, Wellbore ID', ''],
            ['   Leave blank if no array alignment needed', ''],
            ['', ''],
            ['7. Constraint (Text Description):', ''],
            ['   Additional text description of constraints', ''],
            ['   Rarely needed - leave blank unless specific documentation required', ''],
            ['', ''],
            ['📌 SEPARATOR QUICK REFERENCE:', ''],
            ['   Key Constraints: Use COMMAS → "Fluid Phase, Contact Depth"', ''],
            ['   Data Object Content Type: Use PIPES → "type1|type2" (single most common)', ''],
            ['', ''],
            ['💡 TIPS:', ''],
            ['   • See example rows 3-5 for patterns', ''],
            ['   • Required fields are marked in row 2 (help text)', ''],
            ['   • Most fields can be left blank except the REQUIRED ones', ''],
            ['   • Examples show how to format numbers and strings', ''],
            ['', ''],
            ['Need Help?', ''],
            ['Check the Examples in the Parameters sheet (rows 3-5)', ''],
            ['Each example demonstrates different features and patterns', '']
        ]

        for row, (col1, col2) in enumerate(help_content):
            if col1.startswith('✅') or col1.startswith('ENHANCED'):
                sheet.write(row, 0, col1, self.formats['header'])
            elif col1 and not col1.startswith(' '):
                sheet.write(row, 0, col1, self.formats['subheader'])
            else:
                sheet.write(row, 0, col1, self.formats['data'])
            sheet.write(row, 1, col2, self.formats['data'])

        # Set column widths
        sheet.set_column(0, 0, 60)
        sheet.set_column(1, 1, 20)


if __name__ == "__main__":
    import sys

    generator = ActivityTemplateProposalGenerator()
    if len(sys.argv) >= 4:
        # Command line usage
        template_name = sys.argv[1]
        domain_l1 = sys.argv[2]
        domain_l2 = sys.argv[3]
        description = sys.argv[4] if len(sys.argv) > 4 else f"ActivityTemplate for {domain_l1} {domain_l2}"
        generator.create_proposal(template_name, domain_l1, domain_l2, description)
    else:
        print("Usage: python ActivityTemplateProposalGenerator.py <name> <domain_l1> <domain_l2> [description]")