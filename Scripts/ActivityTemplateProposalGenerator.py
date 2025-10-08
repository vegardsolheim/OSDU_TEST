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
        validation_sheet.hide()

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

        # Add help row explaining each column
        help_texts = [
            'Parameter display name',
            'Simple dropdown: DataObject, String, Double, etc.',
            'Detailed parameter description',
            'Y if parameter is input to activity',
            'Y if parameter is output from activity',
            'Minimum required occurrences (usually 1)',
            'Maximum allowed occurrences (use -1 for infinity)',
            'OPTIONAL: Parameter name(s) this depends on (for array alignment)',
            'OPTIONAL: Text description of additional constraints (rarely used)',
            'OSDU kind pattern: work-product-component--SeismicHorizon',
            'Unit quantity reference (either this OR Property Type)',
            'Property type ID (either this OR Unit Quantity)',
            'Property type display name',
            'Default value title/name',
            'Default value selection criteria',
            'Type: StringParameter, DataQuantityParameter, etc.',
            'Default string value',
            'Default data quantity with UoM',
            'Default integer value',
            'Default boolean (true/false)',
            'Default data object reference',
            'Default time index value',
            'Parameter kind for default value',
            'Unit of measure for default value'
        ]

        for col, help_text in enumerate(help_texts):
            sheet.write(1, col, help_text, self.formats['help'])

        # Add example parameter rows matching real OSDU examples
        examples = [
            # Example 1: Input DataObject (like "Horizon Above Contact" in Simple/NonTrivial examples)
            [
                'Horizon Above Contact', 'DataObject', 'User selects the seismic horizon above the fluid contact', 'Y',
                'N',
                '1', '-1', '', '', 'work-product-component--SeismicHorizon',
                '', '', '', '', '',
                'None', '', '', '', '', '', '', '', ''
            ],
            # Example 2: Input Double with Property Type (like "Contact Depth" in Simple example)
            [
                'Contact Depth', 'Double', 'Depth of the fluid contact', 'Y', 'N',
                '1', '-1', '', '', '',
                '', 'namespace:reference-data--PropertyType:4364b378-899a-403a-8401-b06abd4fc0cf', 'depth',
                '', '', 'None', '', '', '', '', '', '', '', ''
            ],
            # Example 3: Output with KeyConstraints (like "Fluid Statistics" in NonTrivial example)
            [
                'Fluid Statistics', 'DataObject', 'Statistics for the calculated fluid volumes', 'N', 'Y',
                '1', '-1', 'Fluid Phase', '', 'work-product-component--FluidStatistics',
                '', '', '', '', '',
                'None', '', '', '', '', '', '', '', ''
            ]
        ]

        for row_idx, example in enumerate(examples, start=2):
            for col_idx, value in enumerate(example):
                sheet.write(row_idx, col_idx, value, self.formats['example'])

        # Add validation to dropdown columns
        # Parameter Kind validation (column B, index 1)
        sheet.data_validation(f'B6:B1000', {
            'validate': 'list',
            'source': '=ParameterKinds'
        })

        # Is Input validation (column D, index 3)
        sheet.data_validation(f'D6:D1000', {
            'validate': 'list',
            'source': '=YesNo'
        })

        # Is Output validation (column E, index 4)
        sheet.data_validation(f'E6:E1000', {
            'validate': 'list',
            'source': '=YesNo'
        })

        # Max Occurs validation (column G, index 6)
        sheet.data_validation(f'G6:G1000', {
            'validate': 'list',
            'source': '=MaxOccursOptions'
        })

        # Default Value Type validation (column P, index 15)
        sheet.data_validation(f'P6:P1000', {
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
            ['1. Parameter Kind Conversion:', ''],
            ['   DataObject → {NAMESPACE}:reference-data--ParameterKind:DataObject:', ''],
            ['   String → {NAMESPACE}:reference-data--ParameterKind:String:', ''],
            ['   Double → {NAMESPACE}:reference-data--ParameterKind:Double:', ''],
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
            ['5. Complex Default Values:', ''],
            ['   Specify Default Value Type + corresponding default parameter', ''],
            ['   Example: StringParameter + Default String Parameter = "GR"', ''],
            ['', ''],
            ['6. Key Constraints (For Array Parameter Alignment):', ''],
            ['   Purpose: Ensures array parameters align correctly', ''],
            ['   SINGLE PARAMETER (most common):', ''],
            ['   - Fluid Phase', ''],
            ['   MULTIPLE PARAMETERS (use , separator):', ''],
            ['   - Fluid Phase, Contact Depth, Wellbore ID', ''],
            ['   Usage: Enter parameter name(s) this parameter depends on', ''],
            ['   Real Example: Output arrays must match input array indices', ''],
            ['   Leave blank if no array alignment needed', ''],
            ['', ''],
            ['7. Constraint (Text Description - Rarely Used):', ''],
            ['   Additional text description of constraints', ''],
            ['   Not used in standard OSDU templates', ''],
            ['', ''],
            ['📌 SEPARATOR QUICK REFERENCE:', ''],
            ['   Key Constraints: Use COMMAS for multiple parameter names', ''],
            ['   Data Object Content Type: Use PIPES | for multiple types (rare)', ''],
            ['', ''],
            ['Need Help?', ''],
            ['Check the Examples in the Parameters sheet (rows 2-4)', ''],
            ['Each example demonstrates different complexity features', '']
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