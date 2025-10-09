import os
import json
import openpyxl
from datetime import datetime


class ActivityTemplateParser:
    """Enhanced parser for ActivityTemplate proposals with full complexity support"""

    def __init__(self):
        # Enhanced parameter kind mapping (simple dropdown -> full OSDU reference)
        self.parameter_kind_mapping = {
            'DataObject': '{NAMESPACE}:reference-data--ParameterKind:DataObject:',
            'String': '{NAMESPACE}:reference-data--ParameterKind:String:',
            'Double': '{NAMESPACE}:reference-data--ParameterKind:Double:',
            'Integer': '{NAMESPACE}:reference-data--ParameterKind:Integer:',
            'Boolean': '{NAMESPACE}:reference-data--ParameterKind:Boolean:',
            'TimeIndex': '{NAMESPACE}:reference-data--ParameterKind:TimeIndex:'
        }

        # Enhanced column mapping for 24-column structure
        self.column_mapping = {
            'Title': 0,
            'Allowed Parameter Kind': 1,
            'Description': 2,
            'Is Input': 3,
            'Is Output': 4,
            'Min Occurs': 5,
            'Max Occurs': 6,
            'Key Constraints': 7,
            'Constraint': 8,
            'Data Object Content Type': 9,
            'Unit Quantity ID': 10,
            'Property Type ID': 11,
            'Property Type Name': 12,
            'Default Title': 13,
            'Default Selection': 14,
            'Default Value Type': 15,
            'Default String Parameter': 16,
            'Default Data Quantity Parameter': 17,
            'Default Integer Parameter': 18,
            'Default Boolean Parameter': 19,
            'Default Data Object Parameter': 20,
            'Default Time Index Parameter': 21,
            'Default Parameter Kind': 22,
            'Default UoM ID': 23
        }

    def parse_proposal(self, excel_path, namespace="osdu:wks"):
        """Parse enhanced Excel proposal to OSDU-compliant JSON"""

        schema_root = self.find_schema_root()

        # Extract template name from filename
        filename = os.path.basename(excel_path)
        # Remove "ActivityTemplate_Proposal_" prefix and ".xlsx" suffix
        template_name = filename.replace('ActivityTemplate_Proposal_', '').replace('.xlsx', '')

        print(f"📄 Parsing enhanced ActivityTemplate: {template_name}")

        # Read Excel file
        try:
            workbook = openpyxl.load_workbook(excel_path)
        except Exception as e:
            raise Exception(f"Failed to open Excel file: {e}")

        # Parse ActivityTemplate sheet
        if 'ActivityTemplate' not in workbook.sheetnames:
            raise Exception("ActivityTemplate sheet not found in workbook")

        template_sheet = workbook['ActivityTemplate']
        template_info = self.parse_template_info(template_sheet)

        # CRITICAL: Use the filename-based template name if Excel name is missing/unknown
        if not template_info.get('name') or template_info.get('name') == 'Unknown':
            template_info['name'] = template_name
            print(f"  ℹ️  Using filename as template name: {template_name}")

        # Parse enhanced Parameters sheet
        if 'Parameters' not in workbook.sheetnames:
            raise Exception("Parameters sheet not found in workbook")

        params_sheet = workbook['Parameters']
        parameters = self.parse_enhanced_parameters(params_sheet, namespace)

        print(f"✅ Parsed {len(parameters)} parameters with enhanced features")

        # Build enhanced ActivityTemplate JSON
        activity_template = self.build_enhanced_activity_template(template_info, parameters, namespace, template_name)

        # Determine output location using OSDU patterns
        domain_path = f"{template_info['domain_l1']}.{template_info['domain_l2']}"
        output_dir = os.path.join(schema_root, "OsduStandardRecords", "ActivityTemplates", domain_path)
        os.makedirs(output_dir, exist_ok=True)

        # Write JSON file - use filename-based name for consistency
        json_filename = f"{template_name}.1.json"
        json_path = os.path.join(output_dir, json_filename)

        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(activity_template, f, indent=2, ensure_ascii=False)

        print(f"✅ Generated enhanced JSON: {os.path.relpath(json_path, schema_root)}")
        return json_path

    def find_schema_root(self):
        """Find schema root directory"""
        current = os.getcwd()
        while current != os.path.dirname(current):
            if os.path.exists(os.path.join(current, "Scripts")):
                return current
            current = os.path.dirname(current)
        return os.getcwd()

    def parse_template_info(self, sheet):
        """Parse template information from ActivityTemplate sheet"""
        info = {}

        # Read key-value pairs from the template sheet
        for row in range(1, 15):  # Extended range for enhanced info
            try:
                key_cell = sheet.cell(row, 1).value
                value_cell = sheet.cell(row, 2).value

                if key_cell and value_cell:
                    key = key_cell.lower().replace(' ', '_')
                    info[key] = str(value_cell).strip() if value_cell else ''
            except:
                continue

        return info

    def parse_enhanced_parameters(self, sheet, namespace):
        """Parse parameters from enhanced 24-column Parameters sheet"""
        parameters = []

        # Get headers from first row
        headers = []
        for col in range(24):  # 24 enhanced columns
            header = sheet.cell(1, col + 1).value
            headers.append(header if header else f"Column_{col}")

        # Process each parameter row (skip header and help rows)
        for row in range(6, sheet.max_row + 1):  # Start from row 6 (after examples)
            row_data = {}

            # Read all column values
            for col in range(24):
                cell_value = sheet.cell(row, col + 1).value
                row_data[headers[col]] = cell_value if cell_value is not None else ''

            # Skip empty rows
            if not row_data.get('Title', '').strip():
                continue

            try:
                parameter = self.build_enhanced_parameter(row_data, namespace)
                parameters.append(parameter)
                print(f"  ✅ Parsed parameter: {parameter.get('Name', 'Unknown')}")
            except Exception as e:
                print(f"  ❌ Error parsing parameter in row {row}: {e}")
                continue

        return parameters

    def build_enhanced_parameter(self, row_data, namespace):
        """Build enhanced parameter object with full complexity support"""

        # Basic parameter fields
        title = self.get_required_field(row_data, 'Title')
        parameter = {
            "Name": title.replace(' ', ''),  # Remove spaces for parameter name
            "Title": title,
            "Description": row_data.get('Description', ''),
            "AllowedParameterKind": self.convert_parameter_kind(
                row_data.get('Allowed Parameter Kind'), namespace
            ),
            "IsInput": self.parse_boolean_field(row_data.get('Is Input')),
            "IsOutput": self.parse_boolean_field(row_data.get('Is Output')),
            "MinOccurs": self.parse_int_field(row_data.get('Min Occurs', '1')),
            "MaxOccurs": self.parse_max_occurs(row_data.get('Max Occurs', '1'))
        }

        # Add optional constraint fields
        if key_constraints := row_data.get('Key Constraints', '').strip():
            parameter['KeyConstraints'] = [k.strip() for k in key_constraints.split(',') if k.strip()]

        if constraint := row_data.get('Constraint', '').strip():
            parameter['Constraint'] = constraint

        # Add enhanced data object content types (pipe-separated)
        if content_types := row_data.get('Data Object Content Type', '').strip():
            if '|' in content_types:
                parameter['DataObjectContentType'] = [t.strip() for t in content_types.split('|') if t.strip()]
            else:
                parameter['DataObjectContentType'] = [content_types]

        # Add enhanced unit/property references with either/or validation
        self.add_enhanced_unit_property_references(parameter, row_data, namespace)

        # Add enhanced complex default value
        if default_value := self.build_enhanced_default_value(row_data, namespace):
            parameter['DefaultValue'] = default_value

        # Validate enhanced parameter consistency
        self.validate_enhanced_parameter_consistency(parameter, row_data)

        return parameter

    def get_required_field(self, row_data, field_name):
        """Get required field with validation"""
        value = row_data.get(field_name, '').strip()
        if not value:
            raise ValueError(f"{field_name} is required")
        return value

    def convert_parameter_kind(self, simple_kind, namespace):
        """Convert simple dropdown value to full OSDU reference"""
        if not simple_kind:
            raise ValueError("Allowed Parameter Kind is required")

        simple_kind = str(simple_kind).strip()
        if simple_kind not in self.parameter_kind_mapping:
            # If not in mapping, assume it's already a full reference
            return simple_kind

        return self.parameter_kind_mapping[simple_kind].replace('{NAMESPACE}', namespace)

    def parse_boolean_field(self, value):
        """Parse boolean field (Y/N)"""
        if not value:
            return False
        return str(value).strip().upper() == 'Y'

    def parse_int_field(self, value):
        """Parse integer field with default"""
        if not value:
            return 1
        try:
            return int(float(str(value)))  # Handle Excel decimal formatting
        except:
            return 1

    def parse_max_occurs(self, value):
        """Parse max occurs value with infinity support"""
        if not value:
            return 1

        value_str = str(value).strip()

        # Handle infinity cases
        if value_str in ['-1', '-1 (Infinity)', 'unlimited', 'infinity']:
            return -1

        # Handle numeric values
        try:
            return int(float(value_str))
        except:
            return 1

    def add_enhanced_unit_property_references(self, parameter, row_data, namespace):
        """Add enhanced unit/property references with either/or validation"""

        unit_quantity_id = row_data.get('Unit Quantity ID', '').strip()
        property_type_id = row_data.get('Property Type ID', '').strip()
        property_type_name = row_data.get('Property Type Name', '').strip()

        # Either/or validation: cannot specify both Unit Quantity and Property Type
        if unit_quantity_id and (property_type_id or property_type_name):
            raise ValueError("Cannot specify both Unit Quantity ID and Property Type ID/Name")

        if unit_quantity_id:
            # Add unit quantity reference
            parameter['UnitQuantityID'] = unit_quantity_id

        elif property_type_id or property_type_name:
            # Add property type reference
            property_type = {}
            if property_type_id:
                property_type['PropertyTypeID'] = property_type_id
            if property_type_name:
                property_type['Name'] = property_type_name
            parameter['PropertyType'] = property_type

    def build_enhanced_default_value(self, row_data, namespace):
        """Build enhanced complex default value from multiple Excel columns"""

        default_value_type = row_data.get('Default Value Type', '').strip()

        # If no default value type specified, no default value
        if not default_value_type or default_value_type == 'None':
            return None

        # Build complex default value based on type
        default_value = {
            "Title": row_data.get('Default Title', ''),
            "Selection": row_data.get('Default Selection', '')
        }

        # Add type-specific default parameters
        if default_value_type == 'StringParameter':
            string_param = row_data.get('Default String Parameter', '').strip()
            if string_param:
                default_value['StringParameter'] = string_param

        elif default_value_type == 'DataQuantityParameter':
            data_quantity = row_data.get('Default Data Quantity Parameter', '').strip()
            if data_quantity:
                default_value['DataQuantityParameter'] = data_quantity

        elif default_value_type == 'IntegerQuantityParameter':
            integer_param = row_data.get('Default Integer Parameter', '').strip()
            if integer_param:
                try:
                    default_value['IntegerQuantityParameter'] = int(float(integer_param))
                except:
                    default_value['IntegerQuantityParameter'] = integer_param

        elif default_value_type == 'BooleanParameter':
            boolean_param = row_data.get('Default Boolean Parameter', '').strip()
            if boolean_param:
                default_value['BooleanParameter'] = boolean_param.lower() in ['true', 'y', 'yes', '1']

        elif default_value_type == 'DataObjectParameter':
            data_object = row_data.get('Default Data Object Parameter', '').strip()
            if data_object:
                default_value['DataObjectParameter'] = data_object

        elif default_value_type == 'TimeIndexParameter':
            time_index = row_data.get('Default Time Index Parameter', '').strip()
            if time_index:
                default_value['TimeIndexParameter'] = time_index

        # Add parameter kind and UoM if specified
        default_param_kind = row_data.get('Default Parameter Kind', '').strip()
        if default_param_kind:
            if default_param_kind in self.parameter_kind_mapping:
                default_value['ParameterKind'] = self.parameter_kind_mapping[default_param_kind].replace('{NAMESPACE}',
                                                                                                         namespace)
            else:
                default_value['ParameterKind'] = default_param_kind

        default_uom = row_data.get('Default UoM ID', '').strip()
        if default_uom:
            default_value['UoM'] = default_uom

        # Only return default value if it has meaningful content
        meaningful_keys = [k for k in default_value.keys() if k not in ['Title', 'Selection'] and default_value[k]]
        if meaningful_keys:
            return default_value

        return None

    def validate_enhanced_parameter_consistency(self, parameter, row_data):
        """Validate enhanced parameter consistency"""

        # Validate input/output specification
        if not parameter.get('IsInput') and not parameter.get('IsOutput'):
            print(f"  ⚠️  Warning: Parameter '{parameter['Name']}' is neither input nor output")

        # Validate occurrence constraints
        min_occurs = parameter.get('MinOccurs', 0)
        max_occurs = parameter.get('MaxOccurs', 1)

        if max_occurs != -1 and max_occurs < min_occurs:
            raise ValueError(f"MaxOccurs ({max_occurs}) must be >= MinOccurs ({min_occurs}) or -1")

        # Validate default parameter kind requirement
        default_value = parameter.get('DefaultValue')
        if default_value:
            meaningful_params = [k for k in default_value.keys()
                                 if k not in ['Title', 'Selection'] and default_value[k]]
            if meaningful_params and 'ParameterKind' not in default_value:
                print(f"  ⚠️  Warning: Parameter '{parameter['Name']}' has default value but no Default Parameter Kind")

    def build_enhanced_activity_template(self, template_info, parameters, namespace, template_name):
        """Build OSDU-compliant ActivityTemplate JSON matching VolumeOfShaleCalculation format"""

        # Use the display name from Excel (or filename if not set)
        display_name = template_info.get('name', template_name)
        domain_l1 = template_info.get('domain_l1', 'Unknown')
        domain_l2 = template_info.get('domain_l2', 'Unknown')
        description = template_info.get('description', '')
        source = template_info.get('source', 'OSDU Forum')
        version_reason = template_info.get('version_creation_reason', 'Initial creation')

        # Build record ID following OSDU pattern
        # Pattern: {{NAMESPACE}}:master-data--ActivityTemplate:Domain.L1Domain.L2--TemplateName.1
        # CRITICAL: Use template_name (from filename) for ID consistency
        record_id = f"{{{{NAMESPACE}}}}:master-data--ActivityTemplate:{domain_l1}.{domain_l2}--{template_name}.1"

        # Build the ActivityTemplate record
        activity_template = {
            "id": record_id,
            "kind": "osdu:wks:master-data--ActivityTemplate:1.1.0",
            "version": 1,
            "acl": {
                "owners": [
                    "{{DATA_OWNERS_GROUP}}"
                ],
                "viewers": [
                    "{{DATA_VIEWERS_GROUP}}"
                ]
            },
            "legal": {
                "legaltags": [
                    "{{LEGAL_TAG}}"
                ],
                "otherRelevantDataCountries": [
                    "{{ISO_3166_ALPHA_2_CODE}}"
                ]
            },
            "meta": [],
            "data": {
                "Name": display_name,  # Use display name in data
                "Description": description,
                "Source": source,
                "VersionCreationReason": version_reason,
                "Parameters": self._clean_parameters_for_output(parameters),
                "ExtensionProperties": {}
            }
        }

        return activity_template

    def _clean_parameters_for_output(self, parameters):
        """Clean parameters to match OSDU format - remove Name field, keep Title only"""

        cleaned_params = []

        for param in parameters:
            # Create cleaned parameter - IMPORTANT: No "Name" field, only "Title"
            cleaned = {
                "Title": param.get('Title', ''),
                "AllowedParameterKind": param.get('AllowedParameterKind', ''),
                "IsInput": param.get('IsInput', False),
                "IsOutput": param.get('IsOutput', False),
                "MaxOccurs": param.get('MaxOccurs', 1),
                "MinOccurs": param.get('MinOccurs', 1)
            }

            # Add optional fields only if present
            if 'Description' in param and param['Description']:
                cleaned['Description'] = param['Description']

            if 'DataObjectContentType' in param:
                cleaned['DataObjectContentType'] = param['DataObjectContentType']

            if 'UnitQuantityID' in param:
                cleaned['UnitQuantityID'] = param['UnitQuantityID']

            if 'PropertyType' in param:
                cleaned['PropertyType'] = param['PropertyType']

            if 'DefaultValue' in param:
                cleaned['DefaultValue'] = param['DefaultValue']

            if 'KeyConstraints' in param:
                cleaned['KeyConstraints'] = param['KeyConstraints']

            if 'Constraint' in param:
                cleaned['Constraint'] = param['Constraint']

            cleaned_params.append(cleaned)

        return cleaned_params


if __name__ == "__main__":
    import sys

    parser = ActivityTemplateParser()
    if len(sys.argv) > 1:
        result = parser.parse_proposal(sys.argv[1])
        print(f"Enhanced parsing complete: {result}")
