import json
import os
from datetime import datetime

class ActivityTemplateValidator:
    """Enhanced validator for ActivityTemplate compliance"""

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
        self.validate_osdu_patterns(template)

        # Report results
        self.report_validation_results()

        return len(self.validation_errors) == 0

    def validate_structure(self, template):
        """Validate basic template structure"""

        required_root_fields = ['$schema', 'kind', 'acl', 'legal', 'data']
        for field in required_root_fields:
            if field not in template:
                self.validation_errors.append(f"Missing required root field: {field}")

        data = template.get('data', {})
        required_data_fields = ['Name', 'Description', 'Domain', 'Parameters']
        for field in required_data_fields:
            if field not in data:
                self.validation_errors.append(f"Missing required data field: {field}")

        # Validate domain structure
        domain = data.get('Domain', {})
        if not isinstance(domain, dict):
            self.validation_errors.append("Domain must be an object")
        else:
            for level in ['L1', 'L2']:
                if level not in domain:
                    self.validation_errors.append(f"Missing domain level: {level}")

    def validate_schema_compliance(self, template):
        """Validate OSDU schema compliance"""

        # Check schema reference
        schema_ref = template.get('$schema', '')
        if 'ActivityTemplate' not in schema_ref:
            self.validation_warnings.append("Schema reference should contain 'ActivityTemplate'")

        # Check kind format
        kind = template.get('kind', '')
        if not kind.endswith('ActivityTemplate:1.1.0'):
            self.validation_warnings.append("Kind should end with 'ActivityTemplate:1.1.0'")

        # Check ACL structure
        acl = template.get('acl', {})
        for field in ['viewers', 'owners']:
            if field not in acl:
                self.validation_errors.append(f"Missing ACL field: {field}")
            elif not isinstance(acl[field], list):
                self.validation_errors.append(f"ACL {field} must be a list")

        # Check legal structure
        legal = template.get('legal', {})
        required_legal = ['legaltags', 'otherRelevantDataCountries', 'status']
        for field in required_legal:
            if field not in legal:
                self.validation_errors.append(f"Missing legal field: {field}")

    def validate_parameters(self, parameters):
        """Validate parameter definitions"""

        if not isinstance(parameters, list):
            self.validation_errors.append("Parameters must be a list")
            return

        if len(parameters) == 0:
            self.validation_warnings.append("No parameters defined")

        parameter_names = []

        for i, param in enumerate(parameters):
            param_name = param.get('Name', f'Parameter_{i}')
            parameter_names.append(param_name)

            # Required parameter fields
            required_param_fields = [
                'Name', 'Title', 'Description', 'AllowedParameterKind',
                'IsInput', 'IsOutput', 'MinOccurs', 'MaxOccurs'
            ]

            for field in required_param_fields:
                if field not in param:
                    self.validation_errors.append(f"Parameter '{param_name}': missing field '{field}'")

            # Validate parameter types
            if 'IsInput' in param and not isinstance(param['IsInput'], bool):
                self.validation_errors.append(f"Parameter '{param_name}': IsInput must be boolean")

            if 'IsOutput' in param and not isinstance(param['IsOutput'], bool):
                self.validation_errors.append(f"Parameter '{param_name}': IsOutput must be boolean")

            # Validate occurrence constraints
            min_occurs = param.get('MinOccurs', 0)
            max_occurs = param.get('MaxOccurs', 1)

            if not isinstance(min_occurs, int) or min_occurs < 0:
                self.validation_errors.append(f"Parameter '{param_name}': MinOccurs must be non-negative integer")

            if max_occurs != -1 and (not isinstance(max_occurs, int) or max_occurs < min_occurs):
                self.validation_errors.append(f"Parameter '{param_name}': MaxOccurs must be >= MinOccurs or -1")

            # Check for input/output specification
            is_input = param.get('IsInput', False)
            is_output = param.get('IsOutput', False)

            if not is_input and not is_output:
                self.validation_warnings.append(f"Parameter '{param_name}': neither input nor output")

        # Check for duplicate parameter names
        if len(parameter_names) != len(set(parameter_names)):
            duplicates = [name for name in parameter_names if parameter_names.count(name) > 1]
            self.validation_errors.append(f"Duplicate parameter names: {set(duplicates)}")

    def validate_osdu_patterns(self, template):
        """Validate OSDU naming and structure patterns"""

        data = template.get('data', {})

        # Check naming patterns
        name = data.get('Name', '')
        if not name:
            self.validation_errors.append("Template name is required")
        elif ' ' in name:
            self.validation_warnings.append("Template name should not contain spaces")

        # Check domain naming
        domain = data.get('Domain', {})
        l1 = domain.get('L1', '')
        l2 = domain.get('L2', '')

        if l1 and not l1[0].isupper():
            self.validation_warnings.append("Domain L1 should start with uppercase letter")

        if l2 and not l2[0].isupper():
            self.validation_warnings.append("Domain L2 should start with uppercase letter")

        # Check creation timestamp format
        creation_time = data.get('CreationDateTime', '')
        if creation_time:
            try:
                datetime.fromisoformat(creation_time.replace('Z', '+00:00'))
            except:
                self.validation_warnings.append("CreationDateTime should be ISO format")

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
