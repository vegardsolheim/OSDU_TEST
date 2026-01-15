import os
import json
import sys
import openpyxl
from datetime import datetime

from Scripts.ActivityTemplateValidator import ActivityTemplateValidator


class ActivityTemplateParser:
    """Parse ActivityTemplate Excel proposals to OSDU-compliant JSON"""

    def __init__(self):
        self.parameter_kind_mapping = {
            'DataObject': '{{NAMESPACE}}:reference-data--ParameterKind:DataObject:',
            'String': '{{NAMESPACE}}:reference-data--ParameterKind:String:',
            'Double': '{{NAMESPACE}}:reference-data--ParameterKind:Double:',
            'Integer': '{{NAMESPACE}}:reference-data--ParameterKind:Integer:',
            'Boolean': '{{NAMESPACE}}:reference-data--ParameterKind:Boolean:',
            'TimeIndex': '{{NAMESPACE}}:reference-data--ParameterKind:TimeIndex:'
        }
        self.errors = []
        self.warnings = []
        self.schema_root = self.find_schema_root()

    def find_schema_root(self):
        """Find schema root directory"""
        current = os.getcwd()
        while current != os.path.dirname(current):
            if os.path.exists(os.path.join(current, "Scripts", "Constants.py")):
                return current
            current = os.path.dirname(current)
        return os.getcwd()

    def parse_excel_workbook(self, excel_path, namespace="osdu:wks"):
        """Parse Excel workbook to ActivityTemplate JSON"""
        try:
            print(f"📄 Parsing enhanced ActivityTemplate from: {os.path.basename(excel_path)}")

            # Determine template name from excel_path
            if excel_path.endswith('.xlsx'):
                # Extract template name from filename
                # Format: ActivityTemplate_Proposal_TemplateName.xlsx
                filename = os.path.basename(excel_path)
                if filename.startswith('ActivityTemplate_Proposal_'):
                    template_name = filename.replace('ActivityTemplate_Proposal_', '').replace('.xlsx', '')
                else:
                    template_name = filename.replace('.xlsx', '')
                print(f"  ℹ️  Using template name: {template_name}")
            else:
                print(f"❌ Invalid file extension. Expected .xlsx file.")
                return None

            # DEFINE workbook_path HERE (before using it)
            workbook_path = excel_path

            # Read Excel workbook
            workbook_data = self.read_excel_workbook(workbook_path)
            template_data = workbook_data['ActivityTemplate']
            parameters = workbook_data['Parameters']

            # Extract state (NOT included in JSON, passed separately)
            template_state = template_data.get('state', 'Pending')

            # Extract domain information
            domain_l1 = template_data.get('domain_l1', 'Unknown')
            domain_l2 = template_data.get('domain_l2', 'Domain')

            # Create output directory structure
            schema_root = self.find_schema_root()
            domain_folder = f"{domain_l1}.{domain_l2}"
            output_dir = os.path.join(schema_root, "OsduStandardRecords", "ActivityTemplates", domain_folder)
            os.makedirs(output_dir, exist_ok=True)

            # Build JSON filename - use workbook name/version, not Excel filename
            workbook_name = template_data.get('name', template_name)
            workbook_version = template_data.get('version', '1')
            json_filename = f"{workbook_name}.{workbook_version}.json"
            json_path = os.path.join(output_dir, json_filename)

            # Build ActivityTemplate JSON (WITHOUT state field)
            activity_template = self.build_activity_template(
                template_name, template_data, parameters, namespace, domain_l1, domain_l2
            )

            # Save JSON
            with open(json_path, 'w', encoding='utf-8') as f:
                json.dump(activity_template, f, indent=2)

            print(f"\n✅ Generated enhanced JSON: {os.path.relpath(json_path, schema_root)}")

            # Run Phase 1 validation
            print(f"\n🔍 Validating OSDU references...")
            sys.path.insert(0, os.path.join(schema_root, "Scripts"))

            try:
                from ActivityTemplateValidator import ActivityTemplateValidator

                # Create merged validator
                validator = ActivityTemplateValidator()

                # Collect all warnings
                all_warnings = []

                # Validate each parameter
                for param in parameters:
                    param_title = param.get('Title', 'Unknown')

                    # Validate DataObjectContentType
                    content_types = param.get('DataObjectContentType', [])
                    if content_types:
                        for content_type in content_types:
                            result = validator.validate_content_type(content_type, param_title)
                            if result.warnings:
                                all_warnings.extend(result.warnings)

                    # Validate UnitQuantityID
                    unit_id = param.get('UnitQuantityID', '')
                    if unit_id:
                        result = validator.validate_unit_quantity_id(unit_id, param_title)
                        if result.warnings:
                            all_warnings.extend(result.warnings)

                    # Validate PropertyType
                    property_type = param.get('PropertyType', {})
                    if property_type:
                        result = validator.validate_property_type(property_type, param_title)
                        if result.warnings:
                            all_warnings.extend(result.warnings)

                if all_warnings:
                    print(f"\n⚠️  Found {len(all_warnings)} validation warnings:")
                    for warning in all_warnings:
                        print(f"  ⚠️  {warning}")

                    # Save validation report
                    validation_path = json_path.replace('.json', '_validation.json')
                    with open(validation_path, 'w', encoding='utf-8') as f:
                        json.dump({
                            'template': template_name,
                            'validation_date': str(datetime.now()),
                            'warnings': all_warnings
                        }, f, indent=2)
                    print(f"\n📋 Validation report saved: {os.path.relpath(validation_path, schema_root)}")
                else:
                    print(f"\n✅ All OSDU references validated successfully!")

            except ImportError as e:
                print(f"\n⚠️  Warning: Could not run validation: {str(e)}")
            finally:
                sys.path.pop(0)

            # ========================================
            # Phase 2: Auto-generate Activity Example (ALWAYS)
            # ========================================
            print(f"\n🔄 Auto-generating Activity example...")
            try:
                from Scripts.ActivityTemplateExampleGenerator import ActivityExampleGenerator

                example_gen = ActivityExampleGenerator()

                # Extract Activity Example values from parameters (Column AB) - OPTIONAL
                # These provide MORE REALISTIC values when specified
                example_values = {}
                for param_data in parameters:
                    title = param_data.get('Title', '')
                    activity_example = param_data.get('Activity Example', '')
                    if activity_example and str(activity_example).strip():
                        example_values[title] = activity_example
                        print(f"  📝 Using Activity Example for '{title}': {activity_example}")

                # ALWAYS generate Activity example (with or without Activity Example values)
                example_path = example_gen.generate_activity_example(
                    activity_template,
                    json_path,
                    example_values  # Can be empty dict - that's fine!
                )

                if example_values:
                    print(
                        f"✅ Activity example generated with {len(example_values)} realistic values: {os.path.relpath(example_path, schema_root)}")
                else:
                    print(
                        f"✅ Activity example generated with auto-generated values: {os.path.relpath(example_path, schema_root)}")

            except Exception as e:
                print(f"⚠️  Warning: Could not generate Activity example: {str(e)}")
                import traceback
                traceback.print_exc()

            print(f"✅ Parsing completed successfully!")

            return {
                'json_path': json_path,
                'template_data': activity_template,
                'domain_folder': domain_folder,
                'state': template_state
            }

        except Exception as e:
            print(f"❌ Error parsing Excel workbook: {str(e)}")
            import traceback
            traceback.print_exc()
            return None

    def parse_proposal(self, excel_path, namespace="osdu:wks"):
        """Wrapper method for compatibility with workflow"""
        result = self.parse_excel_workbook(excel_path, namespace)
        return result['json_path'] if result else None

    def read_excel_workbook(self, workbook_path):
        """Read Excel workbook and return structured data"""
        workbook = openpyxl.load_workbook(workbook_path, data_only=True)

        result = {}

        # Read ActivityTemplate sheet
        if 'ActivityTemplate' in workbook.sheetnames:
            result['ActivityTemplate'] = self.read_activity_template_sheet(workbook['ActivityTemplate'])
        else:
            raise ValueError("ActivityTemplate sheet not found")

        # Read Parameters sheet
        if 'Parameters' in workbook.sheetnames:
            result['Parameters'] = self.read_parameters_sheet(workbook['Parameters'])
        else:
            raise ValueError("Parameters sheet not found")

        workbook.close()
        return result

    def read_activity_template_sheet(self, sheet):
        """Read ActivityTemplate metadata including State"""
        data = {}

        for row in sheet.iter_rows(min_row=1, max_row=20, min_col=1, max_col=2):
            if row[0].value and row[1].value:
                key = str(row[0].value).strip()
                value = str(row[1].value).strip()

                field_mapping = {
                    'Template Name': 'name',
                    'Domain L1': 'domain_l1',
                    'Domain L2': 'domain_l2',
                    'Description': 'description',
                    'Source': 'source',
                    'Version Creation Reason': 'version_creation_reason',
                    'Schema Namespace': 'namespace',
                    'State': 'state',  # ← NEW
                    'Version': 'version'  # ← FIX 2: Read version
                }

                if key in field_mapping:
                    data[field_mapping[key]] = value

        return data

    def read_parameters_sheet(self, sheet):
        """Read Parameters sheet, handling administrative columns"""
        parameters = []
        headers = []

        # Get headers from first row
        for cell in sheet[1]:
            if cell.value:
                header = str(cell.value).strip()
                # Skip ONLY Item # from JSON (Activity Example is READ but not in JSON)
                if header in ['Item #']:
                    headers.append(None)
                else:
                    headers.append(header)  # Include "Activity Example" in headers
            else:
                headers.append(None)

        # Read parameter rows
        for row in sheet.iter_rows(min_row=2, values_only=True):
            # Title is now in column B (index 1) due to Item # in column A
            if not row[1]:  # Skip if no title
                continue

            title = str(row[1]).strip()

            # Skip instruction rows
            if title.startswith('REQUIRED:') or title.startswith('EXAMPLE:') or title.startswith('NOTE:'):
                print(f"  ℹ️  Skipping instruction row: {title}")
                continue

            # Check state column (second to last column)
            state_index = len(row) - 2
            param_state = ''
            if state_index < len(row) and row[state_index]:
                param_state = str(row[state_index]).strip()

            # Warn if no state
            if not param_state:
                print(f"  ⚠️  WARNING: Parameter '{title}' missing State")
            elif param_state == 'Rejected':
                print(f"  ⊘  Skipping rejected parameter: {title}")
                continue

            # Build parameter data
            param_data = {}
            for i, value in enumerate(row):
                if i < len(headers) and headers[i]:
                    param_data[headers[i]] = value if value is not None else ''

            parameters.append(param_data)
            state_display = f" [{param_state}]" if param_state else ""
            print(f"  ✅ Parsed parameter: {title}{state_display}")

        print(f"✅ Parsed {len(parameters)} parameters")
        return parameters

    def build_activity_template(self, template_name, template_data, parameters, namespace, domain_l1, domain_l2):
        """Build complete ActivityTemplate JSON structure"""
        activity_template = {
            "id": f"{namespace}:master-data--ActivityTemplate:{domain_l1}.{domain_l2}--{template_data.get('name', template_name)}.{template_data.get('version', '1')}:",
            "kind": "osdu:wks:master-data--ActivityTemplate:1.1.0",
            "version": 1,
            "acl": {
                "owners": ["{{DATA_OWNERS_GROUP}}"],
                "viewers": ["{{DATA_VIEWERS_GROUP}}"]
            },
            "legal": {
                "legaltags": ["{{LEGAL_TAG}}"],
                "otherRelevantDataCountries": ["{{ISO_3166_ALPHA_2_CODE}}"]
            },
            "meta": [],
            "data": {
                "Name": template_data.get('name', template_name),
                "Description": template_data.get('description', 'No description provided'),
                "Source": template_data.get('source', 'OSDU Forum'),
                "VersionCreationReason": template_data.get('version_creation_reason', 'Initial version'),
                "Parameters": self.process_parameters(parameters, namespace),
                "ExtensionProperties": {}
            }
        }

        return activity_template

    def process_parameters(self, parameters, namespace):
        """Process and validate parameters"""
        processed = []

        for row_data in parameters:
            try:
                param = self.parse_parameter_row(row_data, namespace)
                processed.append(param)
            except Exception as e:
                print(f"  ⚠️  Error parsing parameter '{row_data.get('Title', 'Unknown')}': {str(e)}")
                self.errors.append(str(e))

        return processed

    def parse_parameter_row(self, row_data, namespace):
        """Parse a single parameter row"""
        param = {
            'Title': self.get_required_field(row_data, 'Title'),
            'AllowedParameterKind': self.convert_parameter_kind(
                row_data.get('Allowed Parameter Kind', ''), namespace
            ),
            'IsInput': self.parse_boolean(row_data.get('Is Input', '')),
            'IsOutput': self.parse_boolean(row_data.get('Is Output', '')),
            'MinOccurs': int(row_data.get('Min Occurs', 1)),
            'MaxOccurs': self.parse_max_occurs(row_data.get('Max Occurs', 1))
        }

        # Add optional fields
        if desc := row_data.get('Description'):
            param['Description'] = str(desc)

        if content_types := row_data.get('Data Object Content Type'):
            param['DataObjectContentType'] = [ct.strip() for ct in str(content_types).split('|') if ct.strip()]

        if unit_id := row_data.get('Unit Quantity ID'):
            param['UnitQuantityID'] = str(unit_id).replace('{{NAMESPACE}}', namespace)

        if prop_id := row_data.get('Property Type ID'):
            if prop_name := row_data.get('Property Type Name'):
                param['PropertyType'] = {
                    'PropertyTypeID': str(prop_id).replace('{{NAMESPACE}}', namespace),
                    'Name': str(prop_name)
                }

        # BUG FIX: Build DefaultValue as an object (not flat fields)
        default_value_type = row_data.get('Default Value Type', '')
        if default_value_type:
            # Build DefaultValue object structure
            default_value = {}

            # Add Title and Selection if present
            if default_title := row_data.get('Default Title'):
                default_value['Title'] = str(default_title).strip()

            if default_selection := row_data.get('Default Selection'):
                default_value['Selection'] = str(default_selection).strip()

            # Map Default Value Type to JSON field name and Excel column
            # Support both old names (IntegerQuantityParameter) and new simplified names (Integer)
            value_field_mapping = {
                # Current workbook dropdown values
                'StringParameter': ('StringParameter', 'Default String Parameter'),
                'DataQuantityParameter': ('DataQuantityParameter', 'Default Data Quantity'),
                'IntegerQuantityParameter': ('IntegerParameter', 'Default Integer'),
                'BooleanParameter': ('BooleanParameter', 'Default Boolean'),
                'DataObjectParameter': ('DataObjectParameter', 'Default Data Object'),
                'TimeIndexParameter': ('TimeIndexParameter', 'Default Time Index'),
                # Simplified dropdown values (for future)
                'String': ('StringParameter', 'Default String Parameter'),
                'DataQuantity': ('DataQuantityParameter', 'Default Data Quantity'),
                'Integer': ('IntegerParameter', 'Default Integer'),
                'Boolean': ('BooleanParameter', 'Default Boolean'),
                'DataObject': ('DataObjectParameter', 'Default Data Object'),
                'TimeIndex': ('TimeIndexParameter', 'Default Time Index')
            }

            if default_value_type in value_field_mapping:
                field_name, excel_col = value_field_mapping[default_value_type]
                if default_val := row_data.get(excel_col):
                    if str(default_val).strip():
                        # Add the value field
                        default_value[field_name] = str(default_val).strip()

            # Add ParameterKindID if present (skip if blank)
            if param_kind := row_data.get('Default Parameter Kind'):
                if str(param_kind).strip():
                    default_value['ParameterKindID'] = str(param_kind).strip().replace('{{NAMESPACE}}', namespace)

            # Add UoMID if present (skip if blank)
            if uom_id := row_data.get('Default UoM ID'):
                if str(uom_id).strip():
                    default_value['DataQuantityParameterUOMID'] = str(uom_id).strip().replace('{{NAMESPACE}}',
                                                                                              namespace)

            # Only add DefaultValue if it has content
            if default_value:
                param['DefaultValue'] = default_value

        return param

    def get_required_field(self, row_data, field_name):
        """Get required field or raise error"""
        value = row_data.get(field_name)
        if not value:
            raise ValueError(f"Required field '{field_name}' is missing")
        return str(value).strip()

    def convert_parameter_kind(self, kind_value, namespace):
        """Convert simple parameter kind to full reference"""
        if not kind_value:
            raise ValueError("Parameter Kind is required")

        kind_str = str(kind_value).strip()

        if kind_str in self.parameter_kind_mapping:
            return self.parameter_kind_mapping[kind_str].replace('{{NAMESPACE}}', namespace)
        else:
            # Already a full reference
            return kind_str.replace('{{NAMESPACE}}', namespace)

    def parse_boolean(self, value):
        """Parse boolean value from Excel"""
        if isinstance(value, bool):
            return value

        str_value = str(value).strip().upper()
        return str_value in ['Y', 'YES', 'TRUE', '1']

    def parse_max_occurs(self, value):
        """Parse MaxOccurs with support for -1 (infinity)"""
        if value == '-1' or value == -1:
            return -1
        try:
            return int(value)
        except:
            return 1

    # ========================================
    # Phase 1: OSDU Reference Validation
    # ========================================

    def validate_osdu_references(self, template_data):
        """Validate OSDU references (Phase 1)"""
        print("\n🔍 Validating OSDU references...")

        validator = ActivityTemplateValidator(self.schema_root)

        warnings = []
        parameters = template_data.get('data', {}).get('Parameters', [])

        for param in parameters:
            param_title = param.get('Title', 'Unknown')

            # Validate DataObjectContentType
            if 'DataObjectContentType' in param:
                for ct in param['DataObjectContentType']:
                    result = validator.validate_content_type(ct, param_title)
                    if not result.is_valid:
                        warnings.append(result.to_dict())

            # Validate UnitQuantityID
            if 'UnitQuantityID' in param:
                result = validator.validate_unit_quantity_id(
                    param['UnitQuantityID'], param_title
                )
                if not result.is_valid:
                    warnings.append(result.to_dict())

            # Validate PropertyType
            if 'PropertyType' in param:
                prop = param['PropertyType']
                if isinstance(prop, dict):
                    result = validator.validate_property_type(
                        prop.get('PropertyTypeID'),
                        prop.get('Name'),
                        param_title
                    )
                    if not result.is_valid:
                        warnings.append(result.to_dict())

        return warnings

    def display_validation_warnings(self, warnings):
        """Display formatted validation warnings"""
        if not warnings:
            print("✅ All OSDU references validated successfully!\n")
            return

        print(f"\n⚠️  Found {len(warnings)} validation warning(s):")
        print("=" * 80)

        for w in warnings:
            print(f"\n📌 Parameter: {w['parameter']}")
            print(f"   Field: {w['field']}")
            for warning in w['warnings']:
                print(f"   ⚠️  {warning}")
            for suggestion in w['suggestions']:
                if suggestion:
                    print(f"   💡 {suggestion}")

        print("\n" + "=" * 80)
        print("ℹ️  These are warnings only - files were still generated\n")

    def save_validation_report(self, warnings, json_path):
        """Save validation report alongside JSON"""
        if not warnings:
            return

        report_path = json_path.replace('.json', '_validation.json')
        report = {
            'timestamp': datetime.now().isoformat(),
            'template': os.path.basename(json_path),
            'total_warnings': len(warnings),
            'warnings': warnings,
            'summary': {
                'content_type_issues': sum(1 for w in warnings if w['field'] == 'DataObjectContentType'),
                'unit_quantity_issues': sum(1 for w in warnings if w['field'] == 'UnitQuantityID'),
                'property_type_issues': sum(1 for w in warnings if w['field'] == 'PropertyType')
            }
        }

        with open(report_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2)

        print(f"📄 Validation report: {os.path.relpath(report_path, self.schema_root)}")


def main():
    """Command-line interface"""
    import argparse

    parser = argparse.ArgumentParser(description="Parse ActivityTemplate proposal")
    parser.add_argument('-excel_path', required=True, help='Path to Excel proposal file')
    parser.add_argument('-namespace', default='osdu:wks', help='Schema namespace')

    args = parser.parse_args()

    if not os.path.exists(args.excel_path):
        print(f"❌ Excel file not found: {args.excel_path}")
        return

    parser_instance = ActivityTemplateParser()
    result = parser_instance.parse_excel_workbook(args.excel_path, args.namespace)

    if result:
        print(f"\n🎉 ActivityTemplate generated successfully!")
        print(f"📁 JSON Location: {result['json_path']}")
    else:
        print(f"\n❌ Failed to generate ActivityTemplate")


if __name__ == "__main__":
    main()