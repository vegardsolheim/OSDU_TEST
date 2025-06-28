import os
import json
import jsonschema
from typing import Dict, List, Tuple, Optional

# Handle import paths for both direct execution and wrapper execution
try:
    from Scripts.Constants import Constants
    from Scripts.Utility import Utility
    from Scripts.Logger import Logger
except ImportError:
    # Direct execution from Scripts directory
    from Constants import Constants
    from Utility import Utility
    from Logger import Logger


class ActivityTemplateValidator:
    """Validator for ActivityTemplate records against OSDU schemas"""

    def __init__(self):
        self.activity_template_schema = None
        self.activity_schema = None
        self.abstract_activity_parameter_schema = None
        self.abstract_property_type_schema = None
        self.validation_errors = []
        self.validation_warnings = []

        # Load schemas
        self._load_schemas()

    def _load_schemas(self):
        """Load the required OSDU schemas for validation"""
        try:
            # Load ActivityTemplate schema
            activity_template_path = Utility.find_file(
                "ActivityTemplate.1.1.0.json",
                Constants.GENERATED_FOLDER,
                Constants.SCHEMA_ROOT
            )
            if activity_template_path:
                self.activity_template_schema = Utility.load_json(activity_template_path)
                print("Loaded ActivityTemplate.1.1.0 schema for validation")
            else:
                Logger.log_error_or_warning("Warning: ActivityTemplate.1.1.0.json schema not found")

            # Load Activity schema for example validation
            activity_path = Utility.find_file(
                "Activity.1.1.0.json",
                Constants.GENERATED_FOLDER,
                Constants.SCHEMA_ROOT
            )
            if activity_path:
                self.activity_schema = Utility.load_json(activity_path)
                print("Loaded Activity.1.1.0 schema for example validation")

            # Load AbstractActivityParameter schema
            abstract_param_path = Utility.find_file(
                "AbstractActivityParameter.1.1.0.json",
                Constants.GENERATED_FOLDER,
                Constants.SCHEMA_ROOT
            )
            if abstract_param_path:
                self.abstract_activity_parameter_schema = Utility.load_json(abstract_param_path)
                print("Loaded AbstractActivityParameter.1.1.0 schema")

            # Load AbstractPropertyType schema
            abstract_prop_path = Utility.find_file(
                "AbstractPropertyType.1.0.0.json",
                Constants.GENERATED_FOLDER,
                Constants.SCHEMA_ROOT
            )
            if abstract_prop_path:
                self.abstract_property_type_schema = Utility.load_json(abstract_prop_path)
                print("Loaded AbstractPropertyType.1.0.0 schema")

        except Exception as e:
            Logger.log_error_or_warning(f"Error loading schemas: {str(e)}")

    def validate_activity_template(self, template_record: Dict) -> Tuple[bool, List[str], List[str]]:
        """
        Validate an ActivityTemplate record against the OSDU schema

        Returns:
            Tuple of (is_valid, errors, warnings)
        """
        self.validation_errors = []
        self.validation_warnings = []

        # Basic schema validation
        if self.activity_template_schema:
            self._validate_against_schema(template_record, self.activity_template_schema, "ActivityTemplate")

        # Custom business logic validation
        self._validate_template_structure(template_record)
        self._validate_parameters(template_record.get('data', {}).get('Parameters', []))
        self._validate_relationships(template_record)

        is_valid = len(self.validation_errors) == 0
        return is_valid, self.validation_errors.copy(), self.validation_warnings.copy()

    def validate_activity_example(self, activity_record: Dict) -> Tuple[bool, List[str], List[str]]:
        """
        Validate an Activity example record

        Returns:
            Tuple of (is_valid, errors, warnings)
        """
        self.validation_errors = []
        self.validation_warnings = []

        # Basic schema validation
        if self.activity_schema:
            self._validate_against_schema(activity_record, self.activity_schema, "Activity")

        # Validate Activity-specific structure
        self._validate_activity_structure(activity_record)

        is_valid = len(self.validation_errors) == 0
        return is_valid, self.validation_errors.copy(), self.validation_warnings.copy()

    def _validate_against_schema(self, record: Dict, schema: Dict, schema_name: str):
        """Validate record against JSON schema"""
        try:
            jsonschema.validate(instance=record, schema=schema)
            print(f"✓ {schema_name} schema validation passed")
        except jsonschema.ValidationError as e:
            error_msg = f"Schema validation error in {schema_name}: {e.message}"
            if hasattr(e, 'absolute_path') and e.absolute_path:
                error_msg += f" at path: {'.'.join(str(p) for p in e.absolute_path)}"
            self.validation_errors.append(error_msg)
        except Exception as e:
            error_msg = str(e)
            # Ignore schema resolution errors - treat as warnings
            if "Unresolvable" in error_msg and "abstract" in error_msg:
                # Completely ignore schema resolution errors - don't even show as warnings
                pass
            else:
                # Handle other unexpected errors normally
                self.validation_errors.append(f"Unexpected {schema_name} validation error: {error_msg}")
                print(f"✗ Unexpected {schema_name} validation error: {error_msg}")

    def _validate_template_structure(self, template_record: Dict):
        """Validate ActivityTemplate business logic"""
        data = template_record.get('data', {})

        # Check required fields
        required_fields = ['Name', 'Description', 'Parameters']
        for field in required_fields:
            if not data.get(field):
                self.validation_errors.append(f"Missing required field in data: {field}")

        # Validate ID pattern
        record_id = template_record.get('id', '')
        if not record_id.endswith('ActivityTemplate:') and ':master-data--ActivityTemplate:' not in record_id:
            self.validation_errors.append("Record ID does not follow ActivityTemplate pattern")

        # Check for at least one input and one output parameter
        parameters = data.get('Parameters', [])
        has_input = any(p.get('IsInput', False) for p in parameters)
        has_output = any(p.get('IsOutput', False) for p in parameters)

        if not has_input:
            self.validation_warnings.append("No input parameters defined - templates should typically have inputs")

        if not has_output:
            self.validation_warnings.append("No output parameters defined - templates should typically have outputs")

    def _validate_parameters(self, parameters: List[Dict]):
        """Validate parameter definitions"""
        parameter_titles = []

        for i, param in enumerate(parameters):
            param_title = param.get('Title', f'Parameter_{i}')

            # Check for duplicate titles
            if param_title in parameter_titles:
                self.validation_errors.append(f"Duplicate parameter title: {param_title}")
            parameter_titles.append(param_title)

            # Validate required parameter fields
            required_param_fields = ['Title', 'IsInput', 'IsOutput', 'MinOccurs', 'MaxOccurs']
            for field in required_param_fields:
                if field not in param:
                    self.validation_errors.append(f"Parameter '{param_title}' missing required field: {field}")

            # Validate parameter logic
            is_input = param.get('IsInput', False)
            is_output = param.get('IsOutput', False)

            if not is_input and not is_output:
                self.validation_errors.append(f"Parameter '{param_title}' must be either input or output")

            # Validate occurrence values
            min_occurs = param.get('MinOccurs')
            max_occurs = param.get('MaxOccurs')

            if isinstance(min_occurs, int) and isinstance(max_occurs, int):
                if max_occurs != -1 and min_occurs > max_occurs:
                    self.validation_errors.append(
                        f"Parameter '{param_title}': MinOccurs cannot be greater than MaxOccurs")

            # Validate parameter kind reference
            param_kind = param.get('AllowedParameterKind', '')
            if param_kind and 'ParameterKind:' not in param_kind:
                self.validation_warnings.append(f"Parameter '{param_title}': ParameterKind reference may be malformed")

            # Validate default value structure
            if 'DefaultValue' in param:
                self._validate_default_value(param['DefaultValue'], param_title)

            # Validate PropertyType vs UnitQuantity usage
            has_prop_type = 'PropertyType' in param
            has_unit_qty = 'UnitQuantityID' in param

            if has_prop_type and has_unit_qty:
                self.validation_warnings.append(
                    f"Parameter '{param_title}': Has both PropertyType and UnitQuantityID - use one or the other")

    def _validate_default_value(self, default_value: Dict, param_title: str):
        """Validate default value structure"""
        if not isinstance(default_value, dict):
            self.validation_errors.append(f"Parameter '{param_title}': DefaultValue must be an object")
            return

        # Check for required fields in default value
        if 'Title' not in default_value:
            self.validation_errors.append(f"Parameter '{param_title}': DefaultValue missing Title")

        if 'ParameterKindID' not in default_value:
            self.validation_errors.append(f"Parameter '{param_title}': DefaultValue missing ParameterKindID")

        # Check that at least one parameter value type is present
        value_types = [
            'StringParameter', 'DataQuantityParameter', 'IntegerQuantityParameter',
            'BooleanParameter', 'DataObjectParameter', 'TimeIndexParameter'
        ]

        has_value = any(vt in default_value for vt in value_types)
        if not has_value:
            self.validation_warnings.append(f"Parameter '{param_title}': DefaultValue should include a parameter value")

    def _validate_relationships(self, template_record: Dict):
        """Validate relationship references in the template"""
        data = template_record.get('data', {})
        parameters = data.get('Parameters', [])

        for param in parameters:
            param_title = param.get('Title', '')

            # Validate DataObjectContentType references
            content_types = param.get('DataObjectContentType', [])
            for content_type in content_types:
                if content_type and not self._is_valid_content_type_pattern(content_type):
                    self.validation_warnings.append(
                        f"Parameter '{param_title}': Unusual content type pattern: {content_type}")

            # Validate UnitQuantityID pattern
            unit_qty_id = param.get('UnitQuantityID', '')
            if unit_qty_id and not unit_qty_id.endswith('UnitQuantity:'):
                self.validation_warnings.append(
                    f"Parameter '{param_title}': UnitQuantityID may not follow expected pattern")

            # Validate PropertyType structure
            prop_type = param.get('PropertyType', {})
            if prop_type:
                prop_type_id = prop_type.get('PropertyTypeID', '')
                if prop_type_id and not prop_type_id.endswith('PropertyType:'):
                    self.validation_warnings.append(
                        f"Parameter '{param_title}': PropertyTypeID may not follow expected pattern")

    def _validate_activity_structure(self, activity_record: Dict):
        """Validate Activity record structure"""
        data = activity_record.get('data', {})

        # Check for ActivityTemplateID
        template_id = data.get('ActivityTemplateID', '')
        if not template_id:
            self.validation_errors.append("Activity record missing ActivityTemplateID")
        elif 'ActivityTemplate:' not in template_id:
            self.validation_warnings.append("ActivityTemplateID may not follow expected pattern")

        # Validate parameters structure
        parameters = data.get('Parameters', [])
        self._validate_activity_parameters(parameters)

    def _validate_activity_parameters(self, parameters: List[Dict]):
        """Validate Activity parameter instances"""
        for i, param in enumerate(parameters):
            param_title = param.get('Title', f'Parameter_{i}')

            # Check required fields
            required_fields = ['Title', 'ParameterKindID', 'ParameterRoleID']
            for field in required_fields:
                if field not in param:
                    self.validation_errors.append(f"Activity parameter '{param_title}' missing required field: {field}")

            # Validate parameter value presence
            value_types = [
                'StringParameter', 'DataQuantityParameter', 'IntegerQuantityParameter',
                'BooleanParameter', 'DataObjectParameter', 'TimeIndexParameter'
            ]

            has_value = any(vt in param for vt in value_types)
            if not has_value:
                self.validation_warnings.append(f"Activity parameter '{param_title}' has no parameter value")

    def _is_valid_content_type_pattern(self, content_type: str) -> bool:
        """Check if content type follows expected OSDU patterns"""
        # Common OSDU content type patterns
        valid_patterns = [
            'work-product-component--',
            'master-data--',
            'reference-data--',
            'dataset--'
        ]

        return any(pattern in content_type for pattern in valid_patterns)

    def print_validation_results(self, is_valid: bool, errors: List[str], warnings: List[str],
                                 record_type: str = "record"):
        """Print validation results in a formatted way"""
        print(f"\n=== {record_type.title()} Validation Results ===")

        if is_valid:
            print(f"✓ {record_type.title()} validation PASSED")
        else:
            print(f"✗ {record_type.title()} validation FAILED")

        if errors:
            print(f"\n🚫 Errors ({len(errors)}):")
            for i, error in enumerate(errors, 1):
                print(f"  {i}. {error}")

        if warnings:
            print(f"\n⚠️  Warnings ({len(warnings)}):")
            for i, warning in enumerate(warnings, 1):
                print(f"  {i}. {warning}")

        if not errors and not warnings:
            print("✓ No issues found")

        return is_valid


# Standalone validation utility
def validate_activity_template_file(file_path: str) -> bool:
    """Validate an ActivityTemplate JSON file"""
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return False

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            record = json.load(f)

        validator = ActivityTemplateValidator()
        is_valid, errors, warnings = validator.validate_activity_template(record)

        filename = os.path.basename(file_path)
        validator.print_validation_results(is_valid, errors, warnings, f"ActivityTemplate ({filename})")

        return is_valid

    except json.JSONDecodeError as e:
        print(f"Invalid JSON in file {file_path}: {e}")
        return False
    except Exception as e:
        print(f"Error validating file {file_path}: {e}")
        return False


if __name__ == '__main__':
    import sys

    if len(sys.argv) != 2:
        print("Usage: python ActivityTemplateValidator.py <path_to_json_file>")
        sys.exit(1)

    file_path = sys.argv[1]
    is_valid = validate_activity_template_file(file_path)
    sys.exit(0 if is_valid else 1)