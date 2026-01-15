import os
import json
import uuid
from datetime import datetime


class ActivityExampleGenerator:
    """
    Generates Activity example JSON files from ActivityTemplate definitions.

    - ALWAYS generates examples (not conditional on Activity Example values)
    - Uses Activity Example column values when provided (more realistic)
    - Auto-generates values for parameters without Activity Example values
    - Saves to Examples/WorkedExamples/OsduStandardActivityExamples/{domain}/
    """

    def __init__(self):
        self.namespace = "osdu:wks"

    def generate_activity_example(self, activity_template, template_json_path, activity_example_values=None):
        """
        Generate Activity example JSON from ActivityTemplate.

        Args:
            activity_template: The ActivityTemplate JSON
            template_json_path: Path to the ActivityTemplate JSON file
            activity_example_values: Optional dict of {parameter_title: example_value} from Activity Example column

        Returns:
            Path to generated Activity example JSON file
        """
        activity_example_values = activity_example_values or {}

        # Extract template info
        template_data = activity_template.get('data', {})
        template_name = template_data.get('Name', 'Unknown')
        template_id = activity_template.get('id', '')
        parameters = template_data.get('Parameters', [])

        print(f"    Template Name: {template_name}")
        print(f"    Template ID: {template_id}")
        print(f"    Parameters: {len(parameters)}")

        # Extract domain from template ID
        # Format: osdu:wks:master-data--ActivityTemplate:Domain.SubDomain--TemplateName.1:
        try:
            # Split by '--' to get parts
            parts = template_id.split('--')
            if len(parts) >= 2:
                # Get the middle part: 'ActivityTemplate:Domain.SubDomain'
                middle = parts[1]
                # Split by ':' and get the last part: 'Domain.SubDomain'
                domain_with_version = middle.split(':')[-1]
                # Remove version if present
                domain_part = domain_with_version.split('--')[0] if '--' in domain_with_version else domain_with_version
                # Split by '.'
                if '.' in domain_part:
                    domain_parts = domain_part.split('.')
                    domain_l1 = domain_parts[0]
                    domain_l2 = domain_parts[1]
                else:
                    domain_l1 = domain_part
                    domain_l2 = 'Domain'
            else:
                domain_l1 = 'Unknown'
                domain_l2 = 'Domain'
        except Exception as e:
            print(f"Warning: Could not extract domain from template ID: {e}")
            domain_l1 = 'Unknown'
            domain_l2 = 'Domain'

        # Determine output directory
        schema_root = self._find_schema_root()
        output_dir = os.path.join(
            schema_root,
            'Examples',
            'WorkedExamples',
            'OsduStandardActivityExamples',
            f'{domain_l1}.{domain_l2}'
        )

        print(f"    Domain: {domain_l1}.{domain_l2}")
        print(f"    Output directory: {output_dir}")

        os.makedirs(output_dir, exist_ok=True)
        print(f"    ✅ Directory created/verified")

        # Build example filename
        example_filename = f"{template_name}_Example.1.json"
        example_path = os.path.join(output_dir, example_filename)

        print(f"    Output file: {example_filename}")

        # Generate Activity example JSON
        activity_example = self._build_activity_example(
            template_id,
            template_name,
            parameters,
            activity_example_values,
            domain_l1,
            domain_l2
        )

        print(f"    ✅ Activity JSON built")

        # Check if file exists and content is unchanged (ignoring timestamps)
        if os.path.exists(example_path):
            with open(example_path, 'r', encoding='utf-8') as f:
                existing_example = json.load(f)

            # Compare structure ignoring timestamps
            if self._are_examples_equivalent(existing_example, activity_example):
                print(f"    ⏭️  Skipped Activity example (unchanged): {example_filename}")
                return example_path

        # Save to file (only if new or changed)
        with open(example_path, 'w', encoding='utf-8') as f:
            json.dump(activity_example, f, indent=2)

        print(f"    ✅ File written: {example_path}")

        return example_path

    def _find_schema_root(self):
        """Find schema root directory"""
        current = os.getcwd()
        while current != os.path.dirname(current):
            if os.path.exists(os.path.join(current, "Scripts", "Constants.py")):
                return current
            current = os.path.dirname(current)
        return os.getcwd()

    def _build_activity_example(self, template_id, template_name, parameters,
                                activity_example_values, domain_l1, domain_l2):
        """Build complete Activity example JSON"""

        # Generate unique ID for Activity example
        activity_id = f"{self.namespace}:work-product-component--Activity:{domain_l1}{domain_l2}--{template_name}-example"

        # Build Parameters array
        example_parameters = []
        for param in parameters:
            param_title = param.get('Title', '')

            # Build parameter example
            param_example = self._build_parameter_example(param, activity_example_values)
            example_parameters.append(param_example)

        # Build Activity JSON structure
        activity_example = {
            "id": activity_id,
            "kind": "osdu:wks:work-product-component--Activity:1.4.0",
            "version": 1,
            "acl": {
                "owners": ["{{DATA_OWNERS_GROUP}}"],
                "viewers": ["{{DATA_VIEWERS_GROUP}}"]
            },
            "legal": {
                "legaltags": ["{{LEGAL_TAG}}"],
                "otherRelevantDataCountries": ["{{ISO_3166_ALPHA_2_CODE}}"],
                "status": "compliant"
            },
            "tags": {},
            "createTime": datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3] + 'Z',
            "createUser": "example-user@company.com",
            "modifyTime": datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3] + 'Z',
            "modifyUser": "example-user@company.com",
            "ancestry": {
                "parents": []
            },
            "meta": [],
            "data": {
                "Source": "OSDU Forum",
                "ExistenceKind": f"{self.namespace}:reference-data--ExistenceKind:Actual:",
                "IsExtendedLoad": False,
                "IsDiscoverable": True,
                "Name": f"{template_name} example activity instance",
                "Description": f"Example activity record demonstrating the use of the '{template_name}' Activity Template.",
                "CreationDateTime": datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3] + 'Z',
                "LineageAssertions": [],
                "ActivityTemplateID": template_id,
                "ParentProjectID": f"{self.namespace}:master-data--Project:ExampleProject:",
                "Parameters": example_parameters,
                "ExtensionProperties": {}
            }
        }

        return activity_example

    def _build_parameter_example(self, param, activity_example_values):
        """Build a single parameter example"""

        param_title = param.get('Title', '')
        param_kind = param.get('AllowedParameterKind', '')
        is_input = param.get('IsInput', True)
        is_output = param.get('IsOutput', False)
        has_default_value = 'DefaultValue' in param

        # Determine ParameterRoleID
        if is_output:
            role_id = f"{self.namespace}:reference-data--ParameterRole:Output:"
        else:
            role_id = f"{self.namespace}:reference-data--ParameterRole:Input:"

        # Determine if using Activity Example, DefaultValue, or auto-generated
        using_activity_example = param_title in activity_example_values
        using_default_value = False

        # Get value from Activity Example column OR DefaultValue OR auto-generate
        if using_activity_example:
            # Use value from Activity Example column (highest priority - most realistic!)
            example_value = activity_example_values[param_title]
            selection = "Example value from Activity Example column"
        elif has_default_value:
            # Use value from DefaultValue
            example_value = self._extract_value_from_default(param['DefaultValue'])
            using_default_value = True
            # Get Selection from DefaultValue if present, else use "Default"
            default_value_obj = param['DefaultValue']
            if 'Selection' in default_value_obj:
                selection = default_value_obj['Selection']
            else:
                selection = "Default"
        else:
            # Auto-generate value based on parameter kind
            example_value = self._auto_generate_value(param)
            selection = "Auto-generated example value"

        # Base parameter structure
        param_example = {
            "Title": param_title,
            "Index": 0,
            "Selection": selection,
            "ParameterKindID": param_kind,
            "ParameterRoleID": role_id
        }

        # Add value field based on parameter kind
        if 'String' in param_kind:
            param_example['StringParameter'] = str(example_value)
        elif 'Double' in param_kind or 'DataQuantity' in param_kind:
            param_example['DataQuantityParameter'] = float(example_value) if isinstance(example_value,
                                                                                        (int, float, str)) else 12345.6
            # Add UoM if parameter has UnitQuantityID
            if 'UnitQuantityID' in param:
                param_example['DataQuantityParameterUOMID'] = param['UnitQuantityID']
            # Or from DefaultValue
            elif using_default_value and 'DefaultValue' in param:
                default_value_obj = param['DefaultValue']
                if 'DataQuantityParameterUOMID' in default_value_obj:
                    param_example['DataQuantityParameterUOMID'] = default_value_obj['DataQuantityParameterUOMID']
        elif 'Integer' in param_kind:
            param_example['IntegerParameter'] = int(example_value) if isinstance(example_value, (int, str)) else 100
        elif 'Boolean' in param_kind:
            param_example['BooleanParameter'] = bool(example_value) if isinstance(example_value, bool) else True
        elif 'DataObject' in param_kind:
            # Use provided value or generate OSDU ID
            if isinstance(example_value, str) and example_value.startswith('osdu:'):
                param_example['DataObjectParameter'] = example_value
            else:
                # Auto-generate OSDU ID based on DataObjectContentType
                content_types = param.get('DataObjectContentType', [])
                if content_types:
                    content_type = content_types[0]
                    param_example['DataObjectParameter'] = f"{self.namespace}:{content_type}:example-{uuid.uuid4()}:"
                else:
                    param_example[
                        'DataObjectParameter'] = f"{self.namespace}:work-product-component--GenericDataObject:example-{uuid.uuid4()}:"
        elif 'TimeIndex' in param_kind:
            param_example['TimeIndexParameter'] = datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3] + 'Z'
        else:
            # Fallback
            param_example['StringParameter'] = str(example_value)

        return param_example

    def _extract_value_from_default(self, default_value_obj):
        """Extract the actual value from a DefaultValue object"""
        if 'StringParameter' in default_value_obj:
            return default_value_obj['StringParameter']
        elif 'DataQuantityParameter' in default_value_obj:
            return default_value_obj['DataQuantityParameter']
        elif 'IntegerParameter' in default_value_obj:
            return default_value_obj['IntegerParameter']
        elif 'BooleanParameter' in default_value_obj:
            return default_value_obj['BooleanParameter']
        elif 'DataObjectParameter' in default_value_obj:
            return default_value_obj['DataObjectParameter']
        elif 'TimeIndexParameter' in default_value_obj:
            return default_value_obj['TimeIndexParameter']
        else:
            return "Default Value"

    def _auto_generate_value(self, param):
        """Auto-generate a value based on parameter kind (fallback when no DefaultValue or Activity Example)"""

        param_kind = param.get('AllowedParameterKind', '')
        param_title = param.get('Title', 'Parameter')

        # Auto-generate based on parameter kind
        if 'String' in param_kind:
            return f"Example {param_title}"
        elif 'Double' in param_kind or 'DataQuantity' in param_kind:
            return 12345.6
        elif 'Integer' in param_kind:
            return 100
        elif 'Boolean' in param_kind:
            return True
        elif 'DataObject' in param_kind:
            # Generate OSDU ID
            content_types = param.get('DataObjectContentType', [])
            if content_types:
                content_type = content_types[0]
                return f"{self.namespace}:{content_type}:example-{uuid.uuid4()}:"
            else:
                return f"{self.namespace}:work-product-component--GenericDataObject:example-{uuid.uuid4()}:"
        elif 'TimeIndex' in param_kind:
            return datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3] + 'Z'
        else:
            return f"Example {param_title}"

    def _are_examples_equivalent(self, existing_example, new_example):
        """
        Compare two Activity examples to see if they're structurally equivalent.
        Ignores timestamp fields and UUIDs that always change.

        Returns True if the examples are equivalent (no regeneration needed).
        """
        try:
            # Create copies to avoid modifying originals
            import copy
            import re
            existing = copy.deepcopy(existing_example)
            new = copy.deepcopy(new_example)

            # Remove timestamp fields that always change
            timestamp_fields = ['createTime', 'modifyTime', 'createUser', 'modifyUser']
            for field in timestamp_fields:
                existing.pop(field, None)
                new.pop(field, None)

            # Also remove CreationDateTime from data section
            if 'data' in existing:
                existing['data'].pop('CreationDateTime', None)
            if 'data' in new:
                new['data'].pop('CreationDateTime', None)

            # Normalize UUIDs in DataObjectParameter fields (they're randomly generated)
            # Pattern: example-XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX
            uuid_pattern = re.compile(r'example-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}')

            def normalize_uuids(obj):
                """Replace all UUIDs with a placeholder for comparison"""
                if isinstance(obj, dict):
                    return {k: normalize_uuids(v) for k, v in obj.items()}
                elif isinstance(obj, list):
                    return [normalize_uuids(item) for item in obj]
                elif isinstance(obj, str):
                    # Replace UUIDs with placeholder
                    return uuid_pattern.sub('example-UUID-PLACEHOLDER', obj)
                else:
                    return obj

            existing = normalize_uuids(existing)
            new = normalize_uuids(new)

            # Compare the remaining structure
            are_equal = existing == new

            # DEBUG: If not equal, show what's different
            if not are_equal:
                print(f"    🔍 DEBUG: Examples are NOT equivalent")
                # Try to find differences
                if json.dumps(existing, sort_keys=True) != json.dumps(new, sort_keys=True):
                    print(f"    🔍 JSON comparison shows differences")
                    # Save normalized versions for manual inspection
                    print(f"    💡 Tip: Check if Parameters array order or values changed")

            return are_equal

        except Exception as e:
            # If comparison fails, assume changed (regenerate to be safe)
            print(f"    ⚠️  Warning: Could not compare examples: {e}")
            import traceback
            traceback.print_exc()
            return False