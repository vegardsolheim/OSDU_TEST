import os
import json
from datetime import datetime


class ActivityExampleGenerator:
    """Generate Activity work product component examples from ActivityTemplate"""

    def __init__(self):
        self.schema_root = self.find_schema_root()

    def generate_activity_example(self, template_data, template_json_path, example_values=None):
        """
        Generate Activity example record from ActivityTemplate

        Args:
            template_data: ActivityTemplate JSON data (dict)
            template_json_path: Path to ActivityTemplate JSON file
            example_values: Dict mapping parameter Title to Activity Example value (from Column AB)

        Returns:
            Path to generated Activity example JSON
        """

        print(f"\n🎯 Generating Activity Example...")

        # Extract template info
        data = template_data.get('data', {})
        template_name = data.get('Name', 'Unknown')
        template_id = template_data.get('id', '')
        parameters = data.get('Parameters', [])

        print(f"📋 Template: {template_name}")
        print(f"📋 Parameters: {len(parameters)}")

        # Extract domain from template JSON path
        domain_l1, domain_l2 = self._extract_domain_from_path(template_json_path)
        print(f"📋 Domain: {domain_l1}.{domain_l2}")

        # Build Activity record
        activity_record = self._build_activity_record(
            template_name,
            template_id,
            parameters,
            example_values or {}
        )

        # Create output directory: Examples/WorkedExamples/OsduStandardActivityExamples/{Domain.L1}.{Domain.L2}/
        domain_folder = f"{domain_l1}.{domain_l2}"
        output_dir = os.path.join(
            self.schema_root,
            "Examples",
            "WorkedExamples",
            "OsduStandardActivityExamples",
            domain_folder
        )
        os.makedirs(output_dir, exist_ok=True)

        # Save Activity example: {TemplateName}_Example.1.json
        example_filename = f"{template_name}_Example.1.json"
        example_path = os.path.join(output_dir, example_filename)

        with open(example_path, 'w', encoding='utf-8') as f:
            json.dump(activity_record, f, indent=2)

        print(f"✅ Generated Activity example: {os.path.relpath(example_path, self.schema_root)}")
        return example_path

    def _build_activity_record(self, template_name, template_id, parameters, example_values):
        """Build complete Activity work product component record"""

        # Build Activity record matching Activity.1.1.0 schema
        activity = {
            "id": f"{{{{NAMESPACE}}}}:work-product-component--Activity:Example-{template_name}-1:",
            "kind": "osdu:wks:work-product-component--Activity:1.1.0",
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
                "Name": f"Example Activity for {template_name}",
                "Description": f"Demonstration Activity record using the {template_name} ActivityTemplate",
                "ActivityTemplateID": template_id,
                "Parameters": self._build_activity_parameters(parameters, example_values),
                "ExtensionProperties": {}
            }
        }

        return activity

    def _build_activity_parameters(self, template_parameters, example_values):
        """Build Activity parameters from template parameters + Activity Example values"""

        activity_params = []

        for template_param in template_parameters:
            title = template_param.get('Title', '')
            param_kind = template_param.get('AllowedParameterKind', '')
            is_input = template_param.get('IsInput', False)
            is_output = template_param.get('IsOutput', False)

            # Extract parameter kind type (DataObject, String, Double, etc.)
            kind_type = self._extract_kind_type(param_kind)

            # Get example value from Column AB or generate intelligent default
            example_value = example_values.get(title, None)

            # Build activity parameter
            activity_param = {
                "Title": title,
                "Index": 0,  # Simple example uses index 0
                "Selection": f"Example value for {title}",
                "ParameterKindID": param_kind,
                "ParameterRoleID": self._get_parameter_role_id(is_input, is_output)
            }

            # Add type-specific parameter value
            param_value_field = self._get_parameter_value_field(kind_type)
            param_value = self._get_example_value(
                template_param,
                kind_type,
                example_value
            )

            if param_value_field and param_value is not None:
                activity_param[param_value_field] = param_value

            activity_params.append(activity_param)

        return activity_params

    def _extract_kind_type(self, param_kind):
        """Extract parameter kind type from full reference"""
        # Extract "DataObject" from "{{NAMESPACE}}:reference-data--ParameterKind:DataObject:"
        if ':ParameterKind:' in param_kind:
            parts = param_kind.split(':ParameterKind:')
            if len(parts) > 1:
                return parts[-1].rstrip(':').strip()
        return 'String'  # Default

    def _get_parameter_role_id(self, is_input, is_output):
        """Get ParameterRoleID based on input/output flags"""
        if is_input and is_output:
            return "{{NAMESPACE}}:reference-data--ParameterRole:InputOutput:"
        elif is_input:
            return "{{NAMESPACE}}:reference-data--ParameterRole:Input:"
        elif is_output:
            return "{{NAMESPACE}}:reference-data--ParameterRole:Output:"
        else:
            return "{{NAMESPACE}}:reference-data--ParameterRole:Input:"  # Default

    def _get_parameter_value_field(self, kind_type):
        """Map parameter kind to Activity parameter value field"""
        kind_mapping = {
            'DataObject': 'DataObjectParameter',
            'String': 'StringParameter',
            'Double': 'DataQuantityParameter',
            'Integer': 'IntegerQuantityParameter',
            'Boolean': 'BooleanParameter',
            'TimeIndex': 'TimeIndexParameter'
        }
        return kind_mapping.get(kind_type, 'StringParameter')

    def _get_example_value(self, template_param, kind_type, provided_example):
        """Get example value from Activity Example column or generate intelligent default"""

        # If example provided from Column AB, use it
        if provided_example is not None and str(provided_example).strip() != '':
            return self._convert_example_to_type(provided_example, kind_type, template_param)

        # Otherwise, generate intelligent default
        return self._generate_intelligent_default(template_param, kind_type)

    def _convert_example_to_type(self, example_value, kind_type, template_param):
        """Convert Activity Example value from Column AB to appropriate type"""

        if kind_type == 'DataObject':
            # If it looks like a full ID, use it; otherwise build one
            example_str = str(example_value)
            if ':' in example_str and example_str.count(':') >= 2:
                # Already looks like a full ID
                return example_str
            else:
                # Build a DataObject ID from example
                content_types = template_param.get('DataObjectContentType', [])
                content_type = content_types[0] if content_types else 'work-product-component--Generic'
                return f"{{{{NAMESPACE}}}}:{content_type}:example-{example_str}:"

        elif kind_type == 'String':
            return str(example_value)

        elif kind_type == 'Double':
            try:
                return float(example_value)
            except:
                return 1.0

        elif kind_type == 'Integer':
            try:
                return int(float(example_value))
            except:
                return 1

        elif kind_type == 'Boolean':
            if isinstance(example_value, bool):
                return example_value
            return str(example_value).lower() in ['true', 'yes', '1', 'y', 't']

        elif kind_type == 'TimeIndex':
            return str(example_value) if example_value else "2025-01-13T00:00:00Z"

        return str(example_value)

    def _generate_intelligent_default(self, template_param, kind_type):
        """Generate intelligent default value based on parameter name and type"""

        title = template_param.get('Title', '').lower()
        description = template_param.get('Description', '').lower()

        # Check for default value in template
        default_value = template_param.get('DefaultValue', {})
        if default_value:
            value_field = self._get_parameter_value_field(kind_type)
            if value_field in default_value:
                return default_value[value_field]

        # Intelligent defaults based on common patterns
        if kind_type == 'DataObject':
            content_types = template_param.get('DataObjectContentType', [])
            content_type = content_types[0] if content_types else 'work-product-component--Generic'
            return f"{{{{NAMESPACE}}}}:{content_type}:example-data-object-1:"

        elif kind_type == 'String':
            # Common string patterns
            if 'curve' in title or 'curve' in description:
                return "GR"
            elif 'id' in title or 'identifier' in title:
                return "Example-ID-1"
            elif 'name' in title:
                return "Example Name"
            elif 'wellbore' in title or 'wellbore' in description:
                return "WellboreA"
            elif 'well' in title:
                return "WellA"
            else:
                return "Example String Value"

        elif kind_type == 'Double':
            # Common numerical patterns
            if 'percentile' in title or 'percentile' in description:
                return 50.0
            elif 'min' in title or 'minimum' in title:
                return 0.0
            elif 'max' in title or 'maximum' in title:
                return 100.0
            elif 'factor' in title or 'multiplier' in title:
                return 1.0
            elif 'threshold' in title:
                return 0.5
            else:
                return 10.0

        elif kind_type == 'Integer':
            if 'count' in title or 'number' in title:
                return 1
            else:
                return 1

        elif kind_type == 'Boolean':
            return False

        elif kind_type == 'TimeIndex':
            return datetime.now().strftime("%Y-%m-%dT%H:%M:%SZ")

        return "Example Value"

    def _extract_domain_from_path(self, json_path):
        """Extract domain L1 and L2 from JSON file path"""
        # Path format: .../OsduStandardRecords/ActivityTemplates/Subsurface.Testing/...
        path_parts = json_path.replace('\\', '/').split('/')

        for i, part in enumerate(path_parts):
            if part == 'ActivityTemplates' and i + 1 < len(path_parts):
                domain_folder = path_parts[i + 1]
                if '.' in domain_folder:
                    domain_parts = domain_folder.split('.')
                    return domain_parts[0], domain_parts[1] if len(domain_parts) > 1 else 'Unknown'

        return 'Unknown', 'Unknown'

    def find_schema_root(self):
        """Find schema root directory"""
        current = os.getcwd()
        while current != os.path.dirname(current):
            if os.path.exists(os.path.join(current, "Scripts")):
                return current
            current = os.path.dirname(current)
        return os.getcwd()


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        # Command-line usage
        template_path = sys.argv[1]
        if os.path.exists(template_path):
            with open(template_path, 'r', encoding='utf-8') as f:
                template_data = json.load(f)

            generator = ActivityExampleGenerator()
            generator.generate_activity_example(template_data, template_path)
        else:
            print(f"❌ Template not found: {template_path}")
    else:
        print("Usage: python ActivityExampleGenerator.py <template_json_path>")