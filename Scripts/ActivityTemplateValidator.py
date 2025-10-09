import json
import os
from datetime import datetime

class ActivityTemplateValidator:
    """Enhanced validator for ActivityTemplate compliance matching OSDU format"""

    def __init__(self):
        self.validation_errors = []
        self.validation_warnings = []

    def validate_template(self, json_path):
        """Comprehensive validation of ActivityTemplate"""

        self.validation_errors = []
        self.validation_warnings = []

        print(f"🔍 Validating ActivityTemplate: {os.path.basename(json_path)}")

        try:
            with open(json_path, 'r', encoding='utf-8') as f:
                template = json.load(f)
        except Exception as e:
            self.validation_errors.append(f"Failed to parse JSON: {e}")
            return False

        # Run validation checks
        self.validate_structure(template)
        self.validate_schema_compliance(template)
        self.validate_parameters(template.get('data', {}).get('Parameters', []))

        # Report results
        self.report_validation_results()

        return len(self.validation_errors) == 0

    def validate_structure(self, template):
        """Validate basic template structure - match VolumeOfShaleCalculation format"""

        # Required root fields (based on VolumeOfShaleCalculation-GR.1.json)
        required_root_fields = ['id', 'kind', 'version', 'acl', 'legal', 'meta', 'data']
        for field in required_root_fields:
            if field not in template:
                self.validation_errors.append(f"Missing required root field: {field}")

        # Required data fields (NO Domain field in actual OSDU format!)
        data = template.get('data', {})
        required_data_fields = ['Name', 'Description', 'Source', 'VersionCreationReason', 'Parameters', 'ExtensionProperties']
        for field in required_data_fields:
            if field not in data:
                self.validation_errors.append(f"Missing required data field: {field}")

    def validate_schema_compliance(self, template):
        """Validate OSDU schema compliance"""

        # Check id format
        record_id = template.get('id', '')
        if 'ActivityTemplate' not in record_id:
            self.validation_warnings.append("Record ID should contain 'ActivityTemplate'")

        # Check kind format
        kind = template.get('kind', '')
        if not kind.endswith('master-data--ActivityTemplate:1.1.0'):
            self.validation_warnings.append("Kind should end with 'master-data--ActivityTemplate:1.1.0'")

        # Check version is integer
        version = template.get('version')
        if not isinstance(version, int):
            self.validation_errors.append("Version must be an integer")

        # Check ACL structure
        acl = template.get('acl', {})
        for field in ['viewers', 'owners']:
            if field not in acl:
                self.validation_errors.append(f"Missing ACL field: {field}")
            elif not isinstance(acl[field], list):
                self.validation_errors.append(f"ACL {field} must be a list")

        # Check legal structure (based on actual OSDU format)
        legal = template.get('legal', {})
        required_legal = ['legaltags', 'otherRelevantDataCountries']
        for field in required_legal:
            if field not in legal:
                self.validation_errors.append(f"Missing legal field: {field}")

        # Check meta is array
        meta = template.get('meta')
        if not isinstance(meta, list):
            self.validation_errors.append("Meta must be an array")

    def validate_parameters(self, parameters):
        """Validate parameter definitions - match OSDU format (NO Name field!)"""

        if not isinstance(parameters, list):
            self.validation_errors.append("Parameters must be a list")
            return

        if len(parameters) == 0:
            self.validation_warnings.append("No parameters defined")

        parameter_titles = []

        for i, param in enumerate(parameters):
            param_title = param.get('Title', f'Parameter_{i}')
            parameter_titles.append(param_title)

            # Required parameter fields (based on VolumeOfShaleCalculation)
            # NOTE: NO "Name" field in actual OSDU format!
            required_param_fields = [
                'Title', 'AllowedParameterKind',
                'IsInput', 'IsOutput', 'MinOccurs', 'MaxOccurs'
            ]

            for field in required_param_fields:
                if field not in param:
                    self.validation_errors.append(f"Parameter '{param_title}': missing field '{field}'")

            # Validate parameter types
            if 'IsInput' in param and not isinstance(param['IsInput'], bool):
                self.validation_errors.append(f"Parameter '{param_title}': IsInput must be boolean")

            if 'IsOutput' in param and not isinstance(param['IsOutput'], bool):
                self.validation_errors.append(f"Parameter '{param_title}': IsOutput must be boolean")

            # Validate occurrence constraints
            min_occurs = param.get('MinOccurs', 0)
            max_occurs = param.get('MaxOccurs', 1)

            if not isinstance(min_occurs, int) or min_occurs < 0:
                self.validation_errors.append(f"Parameter '{param_title}': MinOccurs must be non-negative integer")

            if max_occurs != -1 and (not isinstance(max_occurs, int) or max_occurs < min_occurs):
                self.validation_errors.append(f"Parameter '{param_title}': MaxOccurs must be >= MinOccurs or -1")

            # Check for input/output specification
            is_input = param.get('IsInput', False)
            is_output = param.get('IsOutput', False)

            if not is_input and not is_output:
                self.validation_warnings.append(f"Parameter '{param_title}': neither input nor output")

            # Warn if Name field is present (shouldn't be in OSDU format)
            if 'Name' in param:
                self.validation_warnings.append(f"Parameter '{param_title}': has 'Name' field (should only have 'Title' in OSDU format)")

        # Check for duplicate parameter titles
        if len(parameter_titles) != len(set(parameter_titles)):
            duplicates = [name for name in parameter_titles if parameter_titles.count(name) > 1]
            self.validation_errors.append(f"Duplicate parameter titles: {set(duplicates)}")

    def report_validation_results(self):
        """Report validation results"""

        print(f"\n📊 Validation Results:")
        print(f"  ❌ Errors: {len(self.validation_errors)}")
        print(f"  ⚠️  Warnings: {len(self.validation_warnings)}")

        if self.validation_errors:
            print(f"\n❌ Validation Errors:")
            for error in self.validation_errors:
                print(f"  • {error}")

        if self.validation_warnings:
            print(f"\n⚠️  Validation Warnings:")
            for warning in self.validation_warnings:
                print(f"  • {warning}")

        if not self.validation_errors and not self.validation_warnings:
            print(f"\n✅ Validation passed with no issues!")
        elif not self.validation_errors:
            print(f"\n✅ Validation passed (with warnings)")
        else:
            print(f"\n❌ Validation failed")

if __name__ == "__main__":
    import sys
    validator = ActivityTemplateValidator()
    if len(sys.argv) > 1:
        validator.validate_template(sys.argv[1])