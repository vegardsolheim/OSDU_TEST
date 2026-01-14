"""
ActivityTemplate Validator - Comprehensive Validation
Merged from: ActivityTemplateValidator.py, ActivityTemplateKindValidator.py,
             ActivityTemplateReferenceValidator.py, ActivityTemplateValidationResult.py

Validates ActivityTemplate JSON files for:
- Schema structure compliance
- OSDU kind/content type references
- UnitQuantity and PropertyType manifest references
- Parameter definitions
"""

import os
import json
from datetime import datetime


# ============================================================================
# VALIDATION RESULT STRUCTURE (was: ActivityTemplateValidationResult.py)
# ============================================================================

class ValidationResult:
    """Standard validation result structure"""

    def __init__(self):
        self.is_valid = True
        self.warnings = []
        self.suggestions = []
        self.field = None
        self.parameter = None

    def add_warning(self, message, suggestion=None):
        """Add a warning to the result"""
        self.is_valid = False
        self.warnings.append(message)
        if suggestion:
            self.suggestions.append(suggestion)

    def to_dict(self):
        """Convert to dictionary for JSON serialization"""
        return {
            'is_valid': self.is_valid,
            'parameter': self.parameter,
            'field': self.field,
            'warnings': self.warnings,
            'suggestions': self.suggestions
        }


# ============================================================================
# MAIN VALIDATOR CLASS (Enhanced from ActivityTemplateValidator.py)
# ============================================================================

class ActivityTemplateValidator:
    """
    Enhanced validator for ActivityTemplate compliance

    Validates:
    1. OSDU schema structure and compliance
    2. DataObjectContentType references (against Generated schemas)
    3. UnitQuantity references (against OSDU manifests)
    4. PropertyType references (against OSDU manifests)
    5. Parameter definitions
    """

    def __init__(self, schema_root=None):
        self.validation_errors = []
        self.validation_warnings = []

        # Initialize schema root
        self.schema_root = schema_root or self.find_schema_root()

        # Initialize kind/type validation (was: KindValidator)
        self.type_cache = {}
        self.load_generated_schemas()

        # Initialize reference validation (was: ReferenceValidator)
        self.unit_quantities = {}
        self.property_types = {}
        self.load_manifests()

    @staticmethod
    def find_schema_root():
        """Find schema root directory"""
        current = os.getcwd()
        while current != os.path.dirname(current):
            if os.path.exists(os.path.join(current, "Scripts")):
                return current
            current = os.path.dirname(current)
        return os.getcwd()

    # ========================================================================
    # GENERATED SCHEMA LOADING (was: ActivityTemplateKindValidator)
    # ========================================================================

    def load_generated_schemas(self):
        """Load all Generated schema types for DataObjectContentType validation"""
        print("📚 Loading OSDU schema types...")
        generated_dir = os.path.join(self.schema_root, "Generated")

        if not os.path.exists(generated_dir):
            print(f"⚠️  Generated directory not found: {generated_dir}")
            return

        # Walk through all group-type folders
        for group_type in os.listdir(generated_dir):
            group_path = os.path.join(generated_dir, group_type)
            if not os.path.isdir(group_path):
                continue

            # Load all JSON schemas in this group
            for filename in os.listdir(group_path):
                if not filename.endswith('.json'):
                    continue

                # Extract entity type from filename
                # Handle formats like: WellLog.1.0.0.json or WellLog.1.json
                name_parts = filename.split('.')
                if len(name_parts) >= 2:
                    entity_type = name_parts[0]

                    # Store with multiple key formats for flexible matching
                    key1 = f"{group_type}--{entity_type}"
                    key2 = entity_type  # Also store just the entity name

                    self.type_cache[key1] = os.path.join(group_path, filename)
                    self.type_cache[key2] = os.path.join(group_path, filename)

        print(f"  ✅ Loaded {len(self.type_cache)} schema type entries")

    # ========================================================================
    # MANIFEST LOADING (was: ActivityTemplateReferenceValidator)
    # ========================================================================

    def load_manifests(self):
        """Load UnitQuantity and PropertyType manifests"""
        print("📚 Loading OSDU reference manifests...")

        # Path to OPEN manifests (user-contributed reference data)
        manifest_base = os.path.join(
            self.schema_root,
            "ReferenceValues",
            "Manifests",
            "reference-data",
            "OPEN"
        )

        # Load UnitQuantity manifest
        uq_path = os.path.join(manifest_base, "UnitQuantity.1.json")
        if os.path.exists(uq_path):
            self.load_unit_quantities(uq_path)
        else:
            print(f"⚠️  UnitQuantity manifest not found: {uq_path}")

        # Load PropertyType manifest
        prop_path = os.path.join(manifest_base, "PropertyType.1.json")
        if os.path.exists(prop_path):
            self.load_property_types(prop_path)
        else:
            print(f"⚠️  PropertyType manifest not found: {prop_path}")

    def load_unit_quantities(self, manifest_path):
        """Load UnitQuantity references from manifest"""
        try:
            with open(manifest_path, 'r', encoding='utf-8') as f:
                manifest = json.load(f)

            ref_data = manifest.get('ReferenceData', [])

            for record in ref_data:
                data = record.get('data', {})
                name = data.get('Name', '')
                unit_id = data.get('ID', '')
                record_id = record.get('id', '')

                if name:
                    # Store by name (e.g., "dimensionless")
                    self.unit_quantities[name.lower()] = {
                        'id': record_id,
                        'name': name,
                        'unit_id': unit_id
                    }

                    # ALSO store by ID (e.g., "1")
                    if unit_id:
                        self.unit_quantities[unit_id] = {
                            'id': record_id,
                            'name': name,
                            'unit_id': unit_id
                        }

            print(f"  ✅ Loaded {len(ref_data)} Unit Quantities")

        except Exception as e:
            print(f"  ❌ Error loading UnitQuantity manifest: {e}")

    def load_property_types(self, manifest_path):
        """Load PropertyType references from manifest"""
        try:
            with open(manifest_path, 'r', encoding='utf-8') as f:
                manifest = json.load(f)

            ref_data = manifest.get('ReferenceData', [])

            for record in ref_data:
                data = record.get('data', {})
                name = data.get('Name', '')
                record_id = record.get('id', '')

                if name:
                    # Store by name (e.g., "gamma ray")
                    self.property_types[name.lower()] = {
                        'id': record_id,
                        'name': name
                    }

            print(f"  ✅ Loaded {len(self.property_types)} Property Types")

        except Exception as e:
            print(f"  ❌ Error loading PropertyType manifest: {e}")

    # ========================================================================
    # MAIN VALIDATION ENTRY POINT
    # ========================================================================

    def validate_template(self, json_path):
        """
        Comprehensive validation of ActivityTemplate

        Returns:
            bool: True if validation passed (may have warnings), False if errors
        """

        self.validation_errors = []
        self.validation_warnings = []

        print(f"🔍 Validating ActivityTemplate: {os.path.basename(json_path)}")

        try:
            with open(json_path, 'r', encoding='utf-8') as f:
                template = json.load(f)
        except Exception as e:
            self.validation_errors.append(f"Failed to parse JSON: {e}")
            self.report_validation_results()
            return False

        # Run all validation checks
        self.validate_structure(template)
        self.validate_schema_compliance(template)
        self.validate_parameters(template.get('data', {}).get('Parameters', []))

        # Report results
        self.report_validation_results()

        return len(self.validation_errors) == 0

    # ========================================================================
    # STRUCTURE VALIDATION
    # ========================================================================

    def validate_structure(self, template):
        """Validate basic template structure - match OSDU format"""

        # Required root fields
        required_root_fields = ['id', 'kind', 'version', 'acl', 'legal', 'meta', 'data']
        for field in required_root_fields:
            if field not in template:
                self.validation_errors.append(f"Missing required root field: {field}")

        # Required data fields
        data = template.get('data', {})
        required_data_fields = ['Name', 'Description', 'Source', 'VersionCreationReason',
                               'Parameters', 'ExtensionProperties']
        for field in required_data_fields:
            if field not in data:
                self.validation_errors.append(f"Missing required data field: {field}")

    # ========================================================================
    # SCHEMA COMPLIANCE VALIDATION
    # ========================================================================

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

        # Check legal structure
        legal = template.get('legal', {})
        required_legal = ['legaltags', 'otherRelevantDataCountries']
        for field in required_legal:
            if field not in legal:
                self.validation_errors.append(f"Missing legal field: {field}")

        # Check meta is array
        meta = template.get('meta')
        if not isinstance(meta, list):
            self.validation_errors.append("Meta must be an array")

    # ========================================================================
    # PARAMETER VALIDATION (with OSDU reference checks)
    # ========================================================================

    def validate_parameters(self, parameters):
        """Validate parameter definitions with OSDU reference validation"""

        if not isinstance(parameters, list):
            self.validation_errors.append("Parameters must be a list")
            return

        if len(parameters) == 0:
            self.validation_warnings.append("No parameters defined")

        parameter_titles = []

        for i, param in enumerate(parameters):
            param_title = param.get('Title', f'Parameter_{i}')
            parameter_titles.append(param_title)

            # Required parameter fields
            required_param_fields = [
                'Title', 'AllowedParameterKind',
                'IsInput', 'IsOutput', 'MinOccurs', 'MaxOccurs'
            ]

            for field in required_param_fields:
                if field not in param:
                    self.validation_errors.append(
                        f"Parameter '{param_title}': missing field '{field}'"
                    )

            # Validate parameter types
            if 'IsInput' in param and not isinstance(param['IsInput'], bool):
                self.validation_errors.append(
                    f"Parameter '{param_title}': IsInput must be boolean"
                )

            if 'IsOutput' in param and not isinstance(param['IsOutput'], bool):
                self.validation_errors.append(
                    f"Parameter '{param_title}': IsOutput must be boolean"
                )

            # Validate occurrence constraints
            min_occurs = param.get('MinOccurs', 0)
            max_occurs = param.get('MaxOccurs', 1)

            if not isinstance(min_occurs, int) or min_occurs < 0:
                self.validation_errors.append(
                    f"Parameter '{param_title}': MinOccurs must be non-negative integer"
                )

            if max_occurs != -1 and (not isinstance(max_occurs, int) or max_occurs < min_occurs):
                self.validation_errors.append(
                    f"Parameter '{param_title}': MaxOccurs must be >= MinOccurs or -1"
                )

            # Check for input/output specification
            is_input = param.get('IsInput', False)
            is_output = param.get('IsOutput', False)

            if not is_input and not is_output:
                self.validation_warnings.append(
                    f"Parameter '{param_title}': neither input nor output"
                )

            # Warn if Name field is present (shouldn't be in OSDU format)
            if 'Name' in param:
                self.validation_warnings.append(
                    f"Parameter '{param_title}': has 'Name' field (should only have 'Title' in OSDU format)"
                )

            # ============================================================
            # OSDU REFERENCE VALIDATION (New comprehensive checks)
            # ============================================================

            # Validate DataObjectContentType
            if 'DataObjectContentType' in param:
                for content_type in param['DataObjectContentType']:
                    result = self.validate_content_type(content_type, param_title)
                    if not result.is_valid:
                        for warning in result.warnings:
                            self.validation_warnings.append(
                                f"Parameter '{param_title}': {warning}"
                            )

            # Validate UnitQuantityID
            if 'UnitQuantityID' in param:
                result = self.validate_unit_quantity_id(
                    param['UnitQuantityID'],
                    param_title
                )
                if not result.is_valid:
                    for warning in result.warnings:
                        self.validation_warnings.append(
                            f"Parameter '{param_title}': {warning}"
                        )

            # Validate PropertyType
            if 'PropertyType' in param:
                prop_type = param['PropertyType']
                result = self.validate_property_type(
                    prop_type.get('PropertyTypeID', ''),
                    prop_type.get('Name', ''),
                    param_title
                )
                if not result.is_valid:
                    for warning in result.warnings:
                        self.validation_warnings.append(
                            f"Parameter '{param_title}': {warning}"
                        )

        # Check for duplicate parameter titles
        if len(parameter_titles) != len(set(parameter_titles)):
            duplicates = [name for name in parameter_titles if parameter_titles.count(name) > 1]
            self.validation_errors.append(f"Duplicate parameter titles: {set(duplicates)}")

    # ========================================================================
    # CONTENT TYPE VALIDATION (was: ActivityTemplateKindValidator)
    # ========================================================================

    def validate_content_type(self, content_type: str, parameter_title: str = None):
        """
        Validates DataObjectContentType format and existence

        Args:
            content_type: e.g., "work-product-component--FluidStatistics"
            parameter_title: Name of parameter (for reporting)

        Returns:
            ValidationResult
        """
        result = ValidationResult()
        result.parameter = parameter_title
        result.field = "DataObjectContentType"

        # Validate format
        if '--' not in content_type:
            result.add_warning(
                f"Invalid format: '{content_type}'",
                "Use format: group-type--EntityType (e.g., work-product-component--WellLog)"
            )
            return result

        parts = content_type.split('--')
        if len(parts) != 2:
            result.add_warning(
                f"Invalid format: '{content_type}' has multiple '--' separators",
                "Use format: group-type--EntityType"
            )
            return result

        group_type, entity_type = parts

        # Check if type exists in cache
        if content_type not in self.type_cache:
            # Type not found - provide suggestions
            similar = self.find_similar_types(entity_type)

            if similar:
                result.add_warning(
                    f"Type '{content_type}' not found in OSDU schemas",
                    f"Did you mean: {', '.join(similar[:3])}"
                )
            else:
                result.add_warning(
                    f"Type '{content_type}' not found in OSDU schemas",
                    "Check spelling or verify this is a custom type"
                )

        return result

    def find_similar_types(self, entity_type: str, max_results=5):
        """Find similar entity types using simple string matching"""
        similar = []
        entity_lower = entity_type.lower()

        for full_type in self.type_cache.keys():
            # Only check keys with '--' (full format keys)
            if '--' not in full_type:
                continue

            _, existing_entity = full_type.split('--')
            existing_lower = existing_entity.lower()

            # Check for partial matches
            if entity_lower in existing_lower or existing_lower in entity_lower:
                similar.append(full_type)
            # Check for similar starting characters
            elif existing_lower.startswith(entity_lower[:3]):
                similar.append(full_type)

        return similar[:max_results]

    # ========================================================================
    # UNIT QUANTITY VALIDATION (was: ActivityTemplateReferenceValidator)
    # ========================================================================

    def validate_unit_quantity_id(self, unit_id: str, parameter_title: str = None):
        """Validates UnitQuantityID format and reference (ID format only)"""
        result = ValidationResult()
        result.parameter = parameter_title
        result.field = "UnitQuantityID"

        if not unit_id:
            return result  # Empty is valid (optional field)

        # Validate format
        if ':reference-data--UnitQuantity:' not in unit_id:
            result.add_warning(
                f"Invalid UnitQuantityID format: '{unit_id}'",
                "Expected format: {{NAMESPACE}}:reference-data--UnitQuantity:ID: (e.g., {{NAMESPACE}}:reference-data--UnitQuantity:1:)"
            )
            return result

        # Extract the unit ID (numeric code)
        parts = unit_id.split(':')
        if len(parts) >= 3:
            extracted_id = parts[-2] if parts[-1] == '' else parts[-1]

            # Check if it's a valid numeric ID
            if not extracted_id.isdigit():
                result.add_warning(
                    f"UnitQuantityID should use numeric ID, not name: '{extracted_id}'",
                    "Use ID format from manifest (e.g., '1' for dimensionless, not 'dimensionless')"
                )
                return result

            # Validate ID exists in manifest
            if extracted_id not in self.unit_quantities:
                result.add_warning(
                    f"Unit ID '{extracted_id}' not found in OSDU UnitQuantity manifest",
                    "Verify the ID matches the manifest or check if this is a custom unit"
                )
                # Try to suggest based on similar IDs
                if int(extracted_id) <= 200:  # Common IDs are usually low numbers
                    result.suggestions.append("Common IDs: 1=dimensionless, 2=length, 3=mass, 4=time")

        return result

    # ========================================================================
    # PROPERTY TYPE VALIDATION (was: ActivityTemplateReferenceValidator)
    # ========================================================================

    def validate_property_type(self, prop_type_id: str, prop_type_name: str,
                               parameter_title: str = None):
        """Validates PropertyType ID and Name consistency"""
        result = ValidationResult()
        result.parameter = parameter_title
        result.field = "PropertyType"

        if not prop_type_id and not prop_type_name:
            return result  # Both empty is valid

        # Check if both are provided
        if prop_type_id and not prop_type_name:
            result.add_warning(
                "PropertyType ID provided without Name",
                "PropertyType requires both ID and Name"
            )
            return result

        if prop_type_name and not prop_type_id:
            result.add_warning(
                "PropertyType Name provided without ID",
                "PropertyType requires both ID and Name"
            )
            return result

        # Validate format - accept both {{NAMESPACE}} and actual namespace
        if ':reference-data--PropertyType:' not in prop_type_id:
            result.add_warning(
                f"Invalid PropertyType ID format: '{prop_type_id}'",
                "Expected format: {{NAMESPACE}}:reference-data--PropertyType:guid: or namespace:reference-data--PropertyType:guid:"
            )
            return result

        # Check if property name exists
        if prop_type_name:
            name_lower = prop_type_name.lower()
            if name_lower not in self.property_types:
                similar = self.find_similar_properties(name_lower)
                if similar:
                    result.add_warning(
                        f"PropertyType '{prop_type_name}' not found in OSDU manifest",
                        f"Did you mean: {', '.join(similar[:3])}"
                    )
                else:
                    result.add_warning(
                        f"PropertyType '{prop_type_name}' not found in OSDU manifest",
                        "Verify spelling or check if this is a custom property type"
                    )

        return result

    def find_similar_properties(self, prop_name: str, max_results=5):
        """Find similar property type names"""
        similar = []
        for name in self.property_types.keys():
            if prop_name in name or name in prop_name:
                similar.append(self.property_types[name]['name'])
        return similar[:max_results]

    # ========================================================================
    # REPORTING
    # ========================================================================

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


# ============================================================================
# COMMAND-LINE USAGE
# ============================================================================

if __name__ == "__main__":
    import sys

    validator = ActivityTemplateValidator()

    if len(sys.argv) > 1:
        json_path = sys.argv[1]
        if os.path.exists(json_path):
            validator.validate_template(json_path)
        else:
            print(f"❌ File not found: {json_path}")
            print(f"Usage: python ActivityTemplateValidator.py <json_file_path>")
    else:
        print("Usage: python ActivityTemplateValidator.py <json_file_path>")