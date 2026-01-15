import os
import xlsxwriter


class ActivityTemplateProposalGenerator:
    """Generate ActivityTemplate proposal workbooks with administrative columns"""

    def __init__(self):
        self.workbook = None
        self.formats = {}

    def create_proposal(self, template_name, version, domain_l1, domain_l2,
                        output_dir=None, namespace="osdu:wks", source="OSDU Forum"):
        """
        Create ActivityTemplate proposal workbook

        Args:
            template_name: Name of the template (e.g., "TestWorkflow")
            version: Semantic version (e.g., "1.0.0")
            domain_l1: Domain Level 1 (e.g., "Subsurface")
            domain_l2: Domain Level 2 (e.g., "Geophysics")
            output_dir: Optional output directory (defaults to Proposals/activity-templates/{L1}.{L2}/)
            namespace: OSDU namespace (default: "osdu:wks")
            source: Source attribution (default: "OSDU Forum")

        Returns:
            Path to created workbook
        """
        # Auto-generate description
        description = f'{template_name} ActivityTemplate for {domain_l1}.{domain_l2}'

        # Determine output directory
        if output_dir is None:
            # Find schema root
            schema_root = self.find_schema_root()
            domain_folder = f'{domain_l1}.{domain_l2}'
            output_dir = os.path.join(schema_root, 'Proposals', 'activity-templates', domain_folder)

        # Create directory if needed
        os.makedirs(output_dir, exist_ok=True)

        # Create filename with version
        filename = f'ActivityTemplate_Proposal_{template_name}.{version}.xlsx'
        workbook_path = os.path.join(output_dir, filename)

        # Create workbook
        self.workbook = xlsxwriter.Workbook(workbook_path)

        # Create all formats FIRST
        self.create_formats()

        # Extract OSDU version from semantic version
        # If version is "1.0.0", extract "1" as OSDU version
        osdu_version = version.split('.')[0]  # "1.0.0" -> "1"

        # Create ActivityTemplate sheet with OSDU version
        self.create_activity_template_sheet(template_name, osdu_version, domain_l1, domain_l2,
                                            description, namespace, source)

        # Create Parameters sheet with administrative columns
        self.create_enhanced_parameters_sheet()

        # Create validation named ranges
        self.create_validation_ranges()

        self.workbook.close()

        # Calculate relative path for cleaner output
        schema_root = self.find_schema_root()
        rel_path = os.path.relpath(workbook_path, schema_root)
        print(f"✅ Created proposal: {rel_path}")

        return workbook_path

    def find_schema_root(self):
        """Find schema root directory"""
        current = os.getcwd()
        while current != os.path.dirname(current):
            if os.path.exists(os.path.join(current, "Scripts")):
                return current
            current = os.path.dirname(current)
        return os.getcwd()

    def create_formats(self):
        """Create ALL Excel formats needed"""

        self.formats = {
            # Header formats with color coding
            'type_header': self.workbook.add_format({
                'bold': True,
                'bg_color': '#d9d9d9',  # Gray
                'border': 1,
                'text_wrap': True,
                'valign': 'vcenter',
                'font_size': 10
            }),

            'required_header': self.workbook.add_format({
                'bold': True,
                'bg_color': '#ddebf7',  # Blue
                'border': 1,
                'text_wrap': True,
                'valign': 'vcenter',
                'font_size': 10
            }),

            'optional_header': self.workbook.add_format({
                'bold': True,
                'bg_color': '#e2efda',  # Green
                'border': 1,
                'text_wrap': True,
                'valign': 'vcenter',
                'font_size': 10
            }),

            'reference_header': self.workbook.add_format({
                'bold': True,
                'bg_color': '#fff2cc',  # Yellow
                'border': 1,
                'text_wrap': True,
                'valign': 'vcenter',
                'font_size': 10
            }),

            'default_header': self.workbook.add_format({
                'bold': True,
                'bg_color': '#fce4d6',  # Light orange
                'border': 1,
                'text_wrap': True,
                'valign': 'vcenter',
                'font_size': 10
            }),

            'data_standard': self.workbook.add_format({
                'border': 1,
                'text_wrap': True,
                'valign': 'top',
                'font_size': 10
            }),

            'help_text': self.workbook.add_format({
                'border': 1,
                'bg_color': '#f0f0f0',
                'italic': True,
                'font_size': 9,
                'text_wrap': True
            }),

            'instruction': self.workbook.add_format({
                'bold': True,
                'italic': True,
                'font_color': '#0000FF',
                'font_size': 10
            })
        }

    def create_activity_template_sheet(self, template_name, version, domain_l1, domain_l2,
                                       description, namespace, source):
        """Create ActivityTemplate metadata sheet with State field"""
        ws = self.workbook.add_worksheet('ActivityTemplate')

        # Set column widths
        ws.set_column('A:A', 25)
        ws.set_column('B:B', 50)

        # Create inline formats for this sheet
        header_format = self.workbook.add_format({
            'bold': True,
            'bg_color': '#4472C4',
            'font_color': 'white',
            'border': 1,
            'text_wrap': True
        })

        value_format = self.workbook.add_format({
            'bg_color': '#F0F8FF',
            'border': 1,
            'text_wrap': True
        })

        # Add template metadata
        metadata = [
            ('Template Name', template_name),
            ('Version', version),
            ('Domain L1', domain_l1),
            ('Domain L2', domain_l2),
            ('Description', description),
            ('Source', source),
            ('Schema Namespace', namespace),
            ('Version Creation Reason', 'Initial version'),
            ('State', 'Pending')
        ]

        for row, (key, value) in enumerate(metadata):
            ws.write(row, 0, key, header_format)
            ws.write(row, 1, value, value_format)

        # Add State dropdown (row 7, Excel row 8)
        ws.data_validation('B9:B9', {
            'validate': 'list',
            'source': ['Accepted', 'Pending', 'Rejected', 'Deferred'],
            'input_title': 'Template State',
            'input_message': 'Select overall template approval status'
        })

        # Add instructions
        ws.write(len(metadata) + 2, 0, 'Instructions:', header_format)
        ws.write(len(metadata) + 3, 0,
                 'Fill in values in column B, select overall State, then switch to Parameters sheet.',
                 value_format)

        return ws

    def create_enhanced_parameters_sheet(self):
        """Create Parameters sheet with Item#, Comments, State, Activity Example"""
        sheet = self.workbook.add_worksheet('Parameters')

        # Define ALL columns including administrative ones
        columns = [
            # Administrative - Item Number
            {'name': 'Item #', 'width': 8, 'format': 'type_header',
             'help': 'Auto-generated row number'},

            # Required Basic Info
            {'name': 'Title', 'width': 25, 'format': 'required_header',
             'help': 'REQUIRED: Unique parameter name'},
            {'name': 'Allowed Parameter Kind', 'width': 20, 'format': 'required_header',
             'help': 'REQUIRED: Select from dropdown'},
            {'name': 'Description', 'width': 40, 'format': 'required_header',
             'help': 'REQUIRED: Detailed description'},

            # Required Input/Output
            {'name': 'Is Input', 'width': 10, 'format': 'required_header',
             'help': 'REQUIRED: Y or N'},
            {'name': 'Is Output', 'width': 10, 'format': 'required_header',
             'help': 'REQUIRED: Y or N'},

            # Required Occurrence
            {'name': 'Min Occurs', 'width': 12, 'format': 'required_header',
             'help': 'REQUIRED: Usually 1'},
            {'name': 'Max Occurs', 'width': 12, 'format': 'required_header',
             'help': 'REQUIRED: -1 for unlimited'},

            # Optional Constraints
            {'name': 'Key Constraints', 'width': 20, 'format': 'optional_header',
             'help': 'Optional: Comma-separated parameter titles'},
            {'name': 'Constraint', 'width': 25, 'format': 'optional_header',
             'help': 'Optional: Constraint description'},

            # Reference Fields
            {'name': 'Data Object Content Type', 'width': 35, 'format': 'reference_header',
             'help': 'For DataObject: OSDU kind (pipe-separated)'},
            {'name': 'Unit Quantity ID', 'width': 30, 'format': 'reference_header',
             'help': 'Either this OR Property Type (use ID like "1")'},
            {'name': 'Property Type ID', 'width': 30, 'format': 'reference_header',
             'help': 'Either this OR Unit Quantity (GUID format)'},
            {'name': 'Property Type Name', 'width': 25, 'format': 'reference_header',
             'help': 'Required if Property Type ID provided'},

            # Default Value Fields
            {'name': 'Default Title', 'width': 20, 'format': 'default_header',
             'help': 'Optional: Title for default value'},
            {'name': 'Default Selection', 'width': 30, 'format': 'default_header',
             'help': 'Optional: Selection description'},
            {'name': 'Default Value Type', 'width': 20, 'format': 'default_header',
             'help': 'Optional: Select from dropdown'},
            {'name': 'Default String Parameter', 'width': 20, 'format': 'default_header',
             'help': 'If DefaultValueType=StringParameter'},
            {'name': 'Default Data Quantity', 'width': 20, 'format': 'default_header',
             'help': 'If DefaultValueType=DataQuantityParameter'},
            {'name': 'Default Integer', 'width': 15, 'format': 'default_header',
             'help': 'If DefaultValueType=IntegerQuantityParameter'},
            {'name': 'Default Boolean', 'width': 15, 'format': 'default_header',
             'help': 'If DefaultValueType=BooleanParameter'},
            {'name': 'Default Data Object', 'width': 30, 'format': 'default_header',
             'help': 'If DefaultValueType=DataObjectParameter'},
            {'name': 'Default Time Index', 'width': 20, 'format': 'default_header',
             'help': 'If DefaultValueType=TimeIndexParameter'},
            {'name': 'Default Parameter Kind', 'width': 20, 'format': 'default_header',
             'help': 'REQUIRED if default value provided'},
            {'name': 'Default UoM ID', 'width': 25, 'format': 'default_header',
             'help': 'Optional: Unit of measure reference'},

            # Administrative Columns
            {'name': 'Comments', 'width': 40, 'format': 'optional_header',
             'help': 'Optional: Design notes (not in JSON)'},
            {'name': 'State', 'width': 12, 'format': 'required_header',
             'help': 'REQUIRED: Accepted, Pending, Rejected, Deferred'},
            {'name': 'Activity Example', 'width': 35, 'format': 'optional_header',
             'help': 'NOT IN RECORD - Reference value for Activity work product components. Enter realistic example values (e.g., "GR", "1.15", "100", "GWC"). Used for example purposes only.'}
        ]

        # Write headers (row 0) and help text (row 1)
        for col, column_def in enumerate(columns):
            sheet.write(0, col, column_def['name'], self.formats[column_def['format']])
            sheet.write(1, col, column_def['help'], self.formats['help_text'])
            sheet.set_column(col, col, column_def['width'])

        # Add Item # auto-formula (Column A, starting row 2)
        for row in range(2, 102):
            sheet.write_formula(row, 0, f'=ROW()-2', self.formats['data_standard'])

        # Add validation dropdowns
        self.add_parameter_validations(sheet, len(columns))

        return sheet

    def add_parameter_validations(self, sheet, num_columns):
        """Add dropdown validations to Parameters sheet"""

        # Parameter Kind validation (column B, index 2)
        sheet.data_validation('C3:C1000', {
            'validate': 'list',
            'source': '=ParameterKinds'
        })

        # Is Input validation (column E, index 4)
        sheet.data_validation('E3:E1000', {
            'validate': 'list',
            'source': '=YesNo'
        })

        # Is Output validation (column F, index 5)
        sheet.data_validation('F3:F1000', {
            'validate': 'list',
            'source': '=YesNo'
        })

        # Max Occurs validation (column H, index 7)
        sheet.data_validation('H3:H1000', {
            'validate': 'list',
            'source': '=MaxOccursOptions'
        })

        # Default Value Type validation (column Q, index 16)
        sheet.data_validation('Q3:Q1000', {
            'validate': 'list',
            'source': '=DefaultValueTypes'
        })

        # State validation (second to last column, index num_columns-2)
        state_col = num_columns - 2
        state_col_letter = chr(65 + state_col) if state_col < 26 else f"A{chr(65 + state_col - 26)}"
        sheet.data_validation(f'{state_col_letter}3:{state_col_letter}1000', {
            'validate': 'list',
            'source': ['Accepted', 'Pending', 'Rejected', 'Deferred'],
            'input_title': 'Parameter State',
            'input_message': 'Select approval status'
        })

        last_col_letter = self.col_to_letter(num_columns - 1)
        for row in range(2, 102):  # Rows 2-101 (100 parameter rows)
            for col in range(1, num_columns):  # Skip column 0 (Item #) as it already has format
                sheet.write(row, col, '', self.formats['data_standard'])

    def col_to_letter(self, col):
        """Convert column index to Excel letter (0=A, 25=Z, 26=AA, 27=AB, etc.)"""
        if col < 26:
            return chr(65 + col)
        else:
            return f"A{chr(65 + col - 26)}"

    def create_validation_ranges(self):
        """Create named ranges for dropdown validations"""
        validation_sheet = self.workbook.add_worksheet('Validation')
        validation_sheet.hide()

        # Parameter Kinds
        parameter_kinds = ['DataObject', 'String', 'Double', 'Integer', 'Boolean', 'TimeIndex']
        for i, kind in enumerate(parameter_kinds):
            validation_sheet.write(i, 0, kind)
        self.workbook.define_name('ParameterKinds', f'=Validation!$A$1:$A${len(parameter_kinds)}')

        # Yes/No
        yes_no = ['Y', 'N']
        for i, val in enumerate(yes_no):
            validation_sheet.write(i, 1, val)
        self.workbook.define_name('YesNo', f'=Validation!$B$1:$B${len(yes_no)}')

        # Max Occurs Options
        max_occurs = ['1', '2', '3', '4', '5', '10', '-1']
        for i, val in enumerate(max_occurs):
            validation_sheet.write(i, 2, val)
        self.workbook.define_name('MaxOccursOptions', f'=Validation!$C$1:$C${len(max_occurs)}')

        # Default Value Types
        default_types = ['None', 'StringParameter', 'DataQuantityParameter',
                         'IntegerQuantityParameter', 'BooleanParameter',
                         'DataObjectParameter', 'TimeIndexParameter']
        for i, val in enumerate(default_types):
            validation_sheet.write(i, 3, val)
        self.workbook.define_name('DefaultValueTypes', f'=Validation!$D$1:$D${len(default_types)}')

    def create_instructions_sheet(self):
        """Create Instructions tab with guidance for users"""
        sheet = self.workbook.add_worksheet('Instructions')

        # Create instruction format
        title_format = self.workbook.add_format({
            'bold': True,
            'font_size': 14,
            'font_color': '#0070C0',
            'bottom': 2
        })

        heading_format = self.workbook.add_format({
            'bold': True,
            'font_size': 12,
            'font_color': '#0070C0',
            'top': 1,
            'bottom': 1
        })

        text_format = self.workbook.add_format({
            'font_size': 11,
            'text_wrap': True,
            'valign': 'top'
        })

        example_format = self.workbook.add_format({
            'font_size': 10,
            'bg_color': '#F0F0F0',
            'font_family': 'Courier New',
            'text_wrap': True
        })

        # Set column width
        sheet.set_column('A:A', 100)

        row = 0

        # Title
        sheet.write(row, 0, 'ActivityTemplate Proposal Workbook - Instructions', title_format)
        row += 2

        # Overview
        sheet.write(row, 0, 'Overview', heading_format)
        row += 1
        sheet.write(row, 0,
                    'This workbook helps you create OSDU ActivityTemplate records. Complete the ActivityTemplate sheet first, then add parameters in the Parameters sheet.',
                    text_format)
        row += 3

        # ActivityTemplate Sheet
        sheet.write(row, 0, '1. ActivityTemplate Sheet', heading_format)
        row += 1
        sheet.write(row, 0, 'Fill in the template metadata:', text_format)
        row += 1
        sheet.write(row, 0, '  • Template Name: Unique name for your template (e.g., "VolumeOfShaleCalculation-GR")',
                    text_format)
        row += 1
        sheet.write(row, 0, '  • Domain L1: OSDU Level 1 domain (e.g., "Subsurface")', text_format)
        row += 1
        sheet.write(row, 0, '  • Domain L2: OSDU Level 2 domain (e.g., "GeologyPetrophysics")', text_format)
        row += 1
        sheet.write(row, 0, '  • Description: What this template does', text_format)
        row += 1
        sheet.write(row, 0, '  • State: Overall approval status (Pending → Accepted when ready)', text_format)
        row += 3

        # Parameters Sheet
        sheet.write(row, 0, '2. Parameters Sheet', heading_format)
        row += 1
        sheet.write(row, 0, 'Define your parameters with color-coded column groups:', text_format)
        row += 2

        sheet.write(row, 0, 'Blue Columns (REQUIRED):', text_format)
        row += 1
        sheet.write(row, 0, '  • Title, Parameter Kind, Description, Is Input/Output, Min/Max Occurs, State',
                    text_format)
        row += 2

        sheet.write(row, 0, 'Yellow Columns (References - Use One OR the Other):', text_format)
        row += 1
        sheet.write(row, 0, '  • EITHER: Unit Quantity ID (e.g., {{NAMESPACE}}:reference-data--UnitQuantity:1:)',
                    text_format)
        row += 1
        sheet.write(row, 0, '  • OR: Property Type ID + Property Type Name (e.g., GUID + "gamma ray")', text_format)
        row += 2

        sheet.write(row, 0, 'Orange Columns (Optional Defaults):', text_format)
        row += 1
        sheet.write(row, 0,
                    '  • If providing a default value, fill Default Value Type and the corresponding parameter column',
                    text_format)
        row += 2

        sheet.write(row, 0, 'Green Columns (Optional/Administrative):', text_format)
        row += 1
        sheet.write(row, 0, '  • Comments: Internal notes (not in JSON output)', text_format)
        row += 1
        sheet.write(row, 0, '  • Activity Example: Reference values for Activity records (not in JSON output)',
                    text_format)
        row += 3

        # Parameter States
        sheet.write(row, 0, '3. Parameter States', heading_format)
        row += 1
        sheet.write(row, 0, 'Each parameter has a State that controls parsing:', text_format)
        row += 1
        sheet.write(row, 0, '  • Pending: Parameter is being designed (will be included in JSON)', text_format)
        row += 1
        sheet.write(row, 0, '  • Accepted: Parameter is approved (will be included in JSON)', text_format)
        row += 1
        sheet.write(row, 0, '  • Rejected: Parameter is rejected (will be SKIPPED during parsing)', text_format)
        row += 1
        sheet.write(row, 0, '  • Deferred: Parameter is postponed (will be included in JSON)', text_format)
        row += 3

        # Activity Example Column
        sheet.write(row, 0, '4. Activity Example Column (Column AB)', heading_format)
        row += 1
        sheet.write(row, 0,
                    'This column is for planning Activity work product components. Enter realistic example values that could be used when creating Activity records that reference this template.',
                    text_format)
        row += 2
        sheet.write(row, 0,
                    'IMPORTANT: These values are NOT included in the ActivityTemplate JSON. They are reference values only.',
                    text_format)
        row += 2
        sheet.write(row, 0, 'Example:', text_format)
        row += 1
        sheet.write(row, 0,
                    '  Parameter: Curve ID\n  Activity Example: "GR" or "NPHI" or "RHOB"\n\n  This helps you remember what real-world values this parameter would have.',
                    example_format)
        row += 3

        # Workflow
        sheet.write(row, 0, '5. Workflow', heading_format)
        row += 1
        sheet.write(row, 0, '1. Fill ActivityTemplate sheet (set State to "Pending" initially)', text_format)
        row += 1
        sheet.write(row, 0, '2. Add parameters in Parameters sheet (set each State)', text_format)
        row += 1
        sheet.write(row, 0, '3. Review and update States (Accepted/Rejected)', text_format)
        row += 1
        sheet.write(row, 0, '4. Save the workbook', text_format)
        row += 1
        sheet.write(row, 0, '5. Parse: python ActivityTemplateWorkflow.py parse -name YourTemplateName', text_format)
        row += 1
        sheet.write(row, 0, '6. Review generated JSON and documentation', text_format)
        row += 1
        sheet.write(row, 0, '7. Update template State to "Accepted" when ready for production', text_format)

        return sheet


if __name__ == "__main__":
    generator = ActivityTemplateProposalGenerator()
    path = generator.create_proposal(
        'TestTemplate',
        'Subsurface',
        'Testing',
        'Test template for validation'
    )
    print(f"Created: {path}")