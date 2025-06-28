import os
import json
import argparse
from typing import Dict, List, Any

# Handle import paths for both direct execution and wrapper execution
try:
    from Scripts.Constants import Constants
    from Scripts.Utility import Utility
    from Scripts.Logger import Logger
    from Scripts.OsduProposalTemplate import OsduProposalTemplate
except ImportError:
    # Direct execution from Scripts directory
    from Constants import Constants
    from Utility import Utility
    from Logger import Logger
    from OsduProposalTemplate import OsduProposalTemplate


class ActivityTemplateProposalConstants:
    """Constants specific to ActivityTemplate proposals"""

    # Header constants for ActivityTemplate metadata
    HDR_TEMPLATE_NAME = "Template Name"
    HDR_DESCRIPTION = "Description"
    HDR_SOURCE = "Source"
    HDR_VERSION_REASON = "Version Creation Reason"
    HDR_DOMAIN_L1 = "Domain Level 1"
    HDR_DOMAIN_L2 = "Domain Level 2"
    HDR_NAMESPACE = "Namespace"

    # Parameter property constants
    PARAM_TITLE = "Title"
    PARAM_KIND = "Parameter Kind"
    PARAM_DESCRIPTION = "Description"
    PARAM_IS_INPUT = "Is Input"
    PARAM_IS_OUTPUT = "Is Output"
    PARAM_MIN_OCCURS = "Min Occurs"
    PARAM_MAX_OCCURS = "Max Occurs"
    PARAM_DATA_OBJECT_TYPE = "Data Object Content Type"
    PARAM_UNIT_QUANTITY = "Unit Quantity ID"
    PARAM_PROPERTY_TYPE = "Property Type ID"
    PARAM_PROPERTY_NAME = "Property Type Name"
    PARAM_KEY_CONSTRAINTS = "Key Constraints"
    PARAM_CONSTRAINT = "Constraint"
    PARAM_DEFAULT_VALUE_TYPE = "Default Value Type"
    PARAM_DEFAULT_VALUE = "Default Value"
    PARAM_DEFAULT_SELECTION = "Default Selection"

    # Parameter kinds available
    PARAMETER_KINDS = [
        "DataObject",
        "String",
        "Double",
        "Integer",
        "Boolean",
        "TimeIndex"
    ]

    # Default value types
    DEFAULT_VALUE_TYPES = [
        "None",
        "StringParameter",
        "DataQuantityParameter",
        "IntegerQuantityParameter",
        "BooleanParameter",
        "TimeIndexParameter",
        "DataObjectParameter"
    ]


class ActivityTemplateProposalTemplate(OsduProposalTemplate):
    """Specialized proposal template for ActivityTemplate records"""

    def __init__(self, path: str, status='Pending'):
        super().__init__(path, status)

    def add_activity_template_main_sheet(self, template_info: Dict) -> Any:
        """Add the main ActivityTemplate information sheet"""
        sheet_name = "ActivityTemplate"
        ws = self.wb.add_worksheet(name=sheet_name)

        # Set up the main template information section
        self._setup_template_header_section(ws, template_info)

        # Set column widths
        ws.set_column('A:A', 25)
        ws.set_column('B:B', 50)
        ws.set_column('C:Z', 20)

        ws.activate()
        return ws

    def add_parameters_sheet(self) -> Any:
        """Add the Parameters definition sheet"""
        sheet_name = "Parameters"
        ws = self.wb.add_worksheet(name=sheet_name)

        # Set up parameter headers
        self._setup_parameter_headers(ws)

        # Set column widths for parameters
        ws.set_column('A:A', 20)  # Title
        ws.set_column('B:B', 15)  # Parameter Kind
        ws.set_column('C:C', 40)  # Description
        ws.set_column('D:E', 12)  # Is Input/Output
        ws.set_column('F:G', 15)  # Min/Max Occurs
        ws.set_column('H:H', 30)  # Data Object Content Type
        ws.set_column('I:I', 35)  # Unit Quantity ID
        ws.set_column('J:J', 35)  # Property Type ID
        ws.set_column('K:K', 25)  # Property Type Name
        ws.set_column('L:M', 25)  # Key Constraints, Constraint
        ws.set_column('N:N', 20)  # Default Value Type
        ws.set_column('O:O', 30)  # Default Value
        ws.set_column('P:P', 30)  # Default Selection

        # Add validation
        self._setup_parameter_validations(ws)

        ws.freeze_panes(1, 0)
        return ws

    def _setup_template_header_section(self, ws, template_info: Dict):
        """Set up the template metadata section"""
        headers = [
            ActivityTemplateProposalConstants.HDR_TEMPLATE_NAME,
            ActivityTemplateProposalConstants.HDR_DESCRIPTION,
            ActivityTemplateProposalConstants.HDR_SOURCE,
            ActivityTemplateProposalConstants.HDR_VERSION_REASON,
            ActivityTemplateProposalConstants.HDR_DOMAIN_L1,
            ActivityTemplateProposalConstants.HDR_DOMAIN_L2,
            ActivityTemplateProposalConstants.HDR_NAMESPACE
        ]

        for i, header in enumerate(headers):
            ws.write(i, 0, header, self.r_hdr_blu)
            value = template_info.get(header, "")
            ws.write(i, 1, value, self.r_row_std)

    def _setup_parameter_headers(self, ws):
        """Set up the parameter definition headers"""
        headers = [
            ActivityTemplateProposalConstants.PARAM_TITLE,
            ActivityTemplateProposalConstants.PARAM_KIND,
            ActivityTemplateProposalConstants.PARAM_DESCRIPTION,
            ActivityTemplateProposalConstants.PARAM_IS_INPUT,
            ActivityTemplateProposalConstants.PARAM_IS_OUTPUT,
            ActivityTemplateProposalConstants.PARAM_MIN_OCCURS,
            ActivityTemplateProposalConstants.PARAM_MAX_OCCURS,
            ActivityTemplateProposalConstants.PARAM_DATA_OBJECT_TYPE,
            ActivityTemplateProposalConstants.PARAM_UNIT_QUANTITY,
            ActivityTemplateProposalConstants.PARAM_PROPERTY_TYPE,
            ActivityTemplateProposalConstants.PARAM_PROPERTY_NAME,
            ActivityTemplateProposalConstants.PARAM_KEY_CONSTRAINTS,
            ActivityTemplateProposalConstants.PARAM_CONSTRAINT,
            ActivityTemplateProposalConstants.PARAM_DEFAULT_VALUE_TYPE,
            ActivityTemplateProposalConstants.PARAM_DEFAULT_VALUE,
            ActivityTemplateProposalConstants.PARAM_DEFAULT_SELECTION
        ]

        for i, header in enumerate(headers):
            ws.write(0, i, header, self.r_hdr_blu)

    def _setup_parameter_validations(self, ws):
        """Set up validation for parameter fields"""
        # Parameter Kind validation
        ws.data_validation('B2:B1000', {
            'validate': 'list',
            'source': ActivityTemplateProposalConstants.PARAMETER_KINDS,
            'error_title': 'Invalid Parameter Kind',
            'error_message': 'Please select a valid parameter kind'
        })

        # Is Input/Output validation (Y/N)
        for col in ['D', 'E']:
            ws.data_validation(f'{col}2:{col}1000', {
                'validate': 'list',
                'source': ['Y', 'N'],
                'error_title': 'Invalid Input',
                'error_message': 'Please enter Y or N'
            })

        # Default Value Type validation
        ws.data_validation('N2:N1000', {
            'validate': 'list',
            'source': ActivityTemplateProposalConstants.DEFAULT_VALUE_TYPES,
            'error_title': 'Invalid Default Value Type',
            'error_message': 'Please select a valid default value type'
        })


class ActivityTemplateProposalGenerator:
    """Generator for ActivityTemplate proposal workbooks"""

    def __init__(self, arguments=None):
        if arguments is None:
            arguments = self._parse_arguments()

        self.arguments = arguments
        self.template_name = arguments.template_name
        self.domain_l1 = arguments.domain_l1
        self.domain_l2 = arguments.domain_l2
        self.namespace = arguments.namespace or "osdu:wks"
        self.description = arguments.description
        self.source = arguments.source or "OSDU Forum"
        self.version_reason = arguments.version_reason or "Initial ActivityTemplate"

        self._create_proposal_workbook()

    def _parse_arguments(self):
        """Parse command line arguments"""
        parser = argparse.ArgumentParser(
            description="Create an ActivityTemplate proposal workbook.")

        parser.add_argument('-template_name', type=str, required=True,
                            help='The name of the ActivityTemplate (e.g., VolumeOfShaleCalculation-GR)')
        parser.add_argument('-domain_l1', type=str, required=True,
                            help='Domain Level 1 (e.g., Subsurface)')
        parser.add_argument('-domain_l2', type=str, required=True,
                            help='Domain Level 2 (e.g., GeologyPetrophysics)')
        parser.add_argument('-description', type=str, required=True,
                            help='Description of the ActivityTemplate')
        parser.add_argument('-namespace', type=str, default="osdu:wks",
                            help='Schema namespace (default: osdu:wks)')
        parser.add_argument('-source', type=str, default="OSDU Forum",
                            help='Source organization (default: OSDU Forum)')
        parser.add_argument('-version_reason', type=str,
                            default="Initial ActivityTemplate creation",
                            help='Reason for version creation')
        parser.add_argument('-overwrite', action='store_true', default=False,
                            help='Overwrite existing proposal file')

        return parser.parse_args()

    def _create_proposal_workbook(self):
        """Create the ActivityTemplate proposal workbook"""

        # Create workbook path
        filename = f"ActivityTemplate_Proposal_{self.template_name}.xlsx"
        proposals_dir = os.path.join(Constants.SCHEMA_ROOT, "Proposals", "activity-templates")
        os.makedirs(proposals_dir, exist_ok=True)
        workbook_path = os.path.join(proposals_dir, filename)

        # Check if file exists
        if os.path.exists(workbook_path) and not self.arguments.overwrite:
            Logger.error_abort(f"Proposal file already exists: {workbook_path}")

        # Create the proposal template
        proposal = ActivityTemplateProposalTemplate(workbook_path)

        # Template information
        template_info = {
            ActivityTemplateProposalConstants.HDR_TEMPLATE_NAME: self.template_name,
            ActivityTemplateProposalConstants.HDR_DESCRIPTION: self.description,
            ActivityTemplateProposalConstants.HDR_SOURCE: self.source,
            ActivityTemplateProposalConstants.HDR_VERSION_REASON: self.version_reason,
            ActivityTemplateProposalConstants.HDR_DOMAIN_L1: self.domain_l1,
            ActivityTemplateProposalConstants.HDR_DOMAIN_L2: self.domain_l2,
            ActivityTemplateProposalConstants.HDR_NAMESPACE: self.namespace
        }

        # Add sheets
        proposal.add_activity_template_main_sheet(template_info)
        proposal.add_parameters_sheet()

        # Save the workbook
        proposal.save()

        print(f"\nActivityTemplate proposal workbook created: {workbook_path}")
        print(f"Template Name: {self.template_name}")
        print(f"Domain: {self.domain_l1}.{self.domain_l2}")
        print(f"Namespace: {self.namespace}")
        print("\nNext steps:")
        print("1. Open the workbook in Excel")
        print("2. Fill in the Parameters sheet with your parameter definitions")
        print("3. Save the workbook")
        print("4. Run the ActivityTemplate parser to generate the JSON record")


if __name__ == '__main__':
    ActivityTemplateProposalGenerator()