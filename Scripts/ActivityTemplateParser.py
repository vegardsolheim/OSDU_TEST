import os
import json
import openpyxl
from datetime import datetime

# Phase 1 validation imports
from Scripts.ActivityTemplateKindValidator import ActivityTemplateKindValidator
from Scripts.ActivityTemplateReferenceValidator import ActivityTemplateReferenceValidator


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
            # Determine schema root and paths
            if os.path.isabs(excel_path):
                workbook_path = excel_path
            else:
                workbook_path = os.path.join(self.schema_root, excel_path)

            # Extract template name from filename
            filename = os.path.basename(workbook_path)
            if filename.startswith('ActivityTemplate_Proposal_'):
                template_name = filename.replace('ActivityTemplate_Proposal_', '').replace('.xlsx', '')
            else:
                template_name = filename.replace('.xlsx', '')

            print(f"📄 Parsing enhanced ActivityTemplate: {template_name}")
            print(f"  ℹ️  Using filename as template name: {template_name}")

            # Read Excel workbook
            workbook_data = self.read_excel_workbook(workbook_path)
            template_data = workbook_data['ActivityTemplate']
            parameters = workbook_data['Parameters']

            # Extract domain information
            domain_l1 = template_data.get('domain_l1', 'Unknown')
            domain_l2 = template_data.get('domain_l2', 'Domain')

            # Build ActivityTemplate JSON
            activity_template = self.build_activity_template(
                template_name, template_data, parameters, namespace, domain_l1, domain_l2
            )

            # Determine output path
            domain_folder = f"{domain_l1}.{domain_l2}"
            json_dir = os.path.join(self.schema_root, "OsduStandardRecords", "ActivityTemplates", domain_folder)
            os.makedirs(json_dir, exist_ok=True)

            json_filename = f"{template_name}.1.json"
            json_path = os.path.join(json_dir, json_filename)

            # Save JSON
            with open(json_path, 'w', encoding='utf-8') as f:
                json.dump(activity_template, f, indent=2)

            print(f"✅ Generated enhanced JSON: {os.path.relpath(json_path, self.schema_root)}")

            # Phase 1: OSDU reference validation
            warnings = self.validate_osdu_references(activity_template)
            self.display_validation_warnings(warnings)
            if warnings:  # ← ONLY save if there are warnings
                self.save_validation_report(warnings, json_path)

            print(f"✅ Parsing completed successfully!")

            return {
                'json_path': json_path,
                'template_data': activity_template,
                'domain_folder': domain_folder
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
        """Read ActivityTemplate metadata sheet"""
        data = {}

        for row in sheet.iter_rows(min_row=1, max_row=20, min_col=1, max_col=2):
            if row[0].value and row[1].value:
                key = str(row[0].value).strip()
                value = str(row[1].value).strip()

                field_mapping = {
                    'Template Name': 'name',
                    'Domain L1': 'domain_l1',
                    'Domain L2': 'domain_l2',
                    'Full Domain': 'full_domain',  # ← ADDED (optional)
                    'Description': 'description',
                    'Source': 'source',
                    'Version Creation Reason': 'version_creation_reason',
                    'Schema Namespace': 'namespace',
                    'Namespace': 'namespace'  # ← Added alternate
                }

                if key in field_mapping:
                    data[field_mapping[key]] = value

        return data

    def read_parameters_sheet(self, sheet):
        """Read Parameters sheet"""
        parameters = []
        headers = []

        # Get headers from first row
        for cell in sheet[1]:
            if cell.value:
                headers.append(str(cell.value).strip())
            else:
                headers.append(None)

        # Read parameter rows (start from row 2, skip instruction rows)
        for row in sheet.iter_rows(min_row=2, values_only=True):
            if not row[0]:  # Skip empty rows
                continue

            title = str(row[0]).strip()

            # Skip instruction/template rows
            if title.startswith('REQUIRED:') or title.startswith('EXAMPLE:') or title.startswith('NOTE:'):
                print(f"  ℹ️  Skipping instruction row: {title}")
                continue

            param_data = {}
            for i, value in enumerate(row):
                if i < len(headers) and headers[i]:
                    param_data[headers[i]] = value if value is not None else ''
            parameters.append(param_data)
            print(f"  ✅ Parsed parameter: {param_data.get('Title', 'Unknown')}")

        print(f"✅ Parsed {len(parameters)} parameters")
        return parameters

    def build_activity_template(self, template_name, template_data, parameters, namespace, domain_l1, domain_l2):
        """Build complete ActivityTemplate JSON structure"""
        activity_template = {
            "id": f"{namespace}:master-data--ActivityTemplate:{domain_l1}.{domain_l2}--{template_name}.1",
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

        kind_validator = ActivityTemplateKindValidator(self.schema_root)
        ref_validator = ActivityTemplateReferenceValidator(self.schema_root)

        warnings = []
        parameters = template_data.get('data', {}).get('Parameters', [])

        for param in parameters:
            param_title = param.get('Title', 'Unknown')

            # Validate DataObjectContentType
            if 'DataObjectContentType' in param:
                for ct in param['DataObjectContentType']:
                    result = kind_validator.validate_content_type(ct, param_title)
                    if not result.is_valid:
                        warnings.append(result.to_dict())

            # Validate UnitQuantityID
            if 'UnitQuantityID' in param:
                result = ref_validator.validate_unit_quantity_id(
                    param['UnitQuantityID'], param_title
                )
                if not result.is_valid:
                    warnings.append(result.to_dict())

            # Validate PropertyType
            if 'PropertyType' in param:
                prop = param['PropertyType']
                if isinstance(prop, dict):
                    result = ref_validator.validate_property_type(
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