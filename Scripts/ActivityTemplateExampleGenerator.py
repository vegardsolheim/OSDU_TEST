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
        domain_full = f"{domain_l1}.{domain_l2}"
        print(f"📋 Domain: {domain_full}")

        # Build Activity record (FIX #1: Pass domain)
        activity_record = self._build_activity_record(
            template_name,
            template_id,
            parameters,
            example_values or {},
            domain_full  # ← NEW: Pass domain
        )

        # Create output directory: Examples/WorkedExamples/OsduStandardActivityExamples/{Domain.L1}.{Domain.L2}/
        output_dir = os.path.join(
            self.schema_root,
            "Examples",
            "WorkedExamples",
            "OsduStandardActivityExamples",
            domain_full
        )
        os.makedirs(output_dir, exist_ok=True)

        # Save Activity example: {TemplateName}_Example.1.json
        example_filename = f"{template_name}_Example.1.json"
        example_path = os.path.join(output_dir, example_filename)

        with open(example_path, 'w', encoding='utf-8') as f:
            json.dump(activity_record, f, indent=2)
            f.write('\n')  # Add trailing newline

        print(f"✅ Generated Activity example: {os.path.relpath(example_path, self.schema_root)}")
        return example_path

    def _build_activity_record(self, template_name, template_id, parameters, example_values, domain):
        """Build complete Activity work product component record"""

        # FIX #1: Include domain in Activity ID
        activity_id = f"{{{{NAMESPACE}}}}:work-product-component--Activity:{domain}--Example-{template_name}-1:"

        # FIX #2: Add trailing colon to ActivityTemplateID if missing
        if not template_id.endswith(':'):
            template_id = f"{template_id}:"

        # Build Activity record matching Activity.1.1.0 schema
        activity = {
            "id": activity_id,  # ← FIX #1: Now includes domain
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
                "ActivityTemplateID": template_id,  # ← FIX #2: Now has trailing colon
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

            # Build activity parameter with correct type field (FIX #3)
            activity_param = self._create_parameter_object(
                template_param,
                kind_type,
                param_kind,
                is_input,
                is_output,
                example_value,
                index=0
            )

            activity_params.append(activity_param)

        return activity_params

    def _create_parameter_object(self, template_param, kind_type, param_kind, is_input, is_output, example_value, index=0):
        """Create parameter object with correct type fields based on ParameterKind (FIX #3)"""

        title = template_param.get('Title', 'UnknownParameter')

        # Base parameter object
        param_obj = {
            "Title": title,
            "Index": index,
            "Selection": self._generate_selection_text(is_input, is_output),
            "ParameterKindID": param_kind,
            "ParameterRoleID": self._get_parameter_role_id(is_input, is_output)
        }

        # FIX #3: Add correct parameter field based on ParameterKind
        if kind_type == 'DataObject':
            value = self._get_dataobject_example(template_param, example_value)
            param_obj["DataObjectParameter"] = value

        elif kind_type == 'Double':
            value = self._get_double_example(template_param, example_value)
            param_obj["DataQuantityParameter"] = value
            # Add UoM if specified in template
            uom_id = template_param.get('DataQuantityParameterUOMID')
            if uom_id:
                param_obj["DataQuantityParameterUOMID"] = uom_id

        elif kind_type == 'Integer':
            value = self._get_integer_example(template_param, example_value)
            param_obj["IntegerQuantityParameter"] = value

        elif kind_type == 'Boolean':
            value = self._get_boolean_example(template_param, example_value)
            param_obj["BooleanParameter"] = value

        elif kind_type == 'TimeIndex':
            value = self._get_timeindex_example(template_param, example_value)
            param_obj["TimeIndexParameter"] = value

        else:  # Default to String
            value = self._get_string_example(template_param, example_value)
            param_obj["StringParameter"] = value

        return param_obj

    def _generate_selection_text(self, is_input, is_output):
        """Generate appropriate Selection text based on parameter role"""
        if is_input and not is_output:
            return "Selected by end-user"
        elif is_output and not is_input:
            return "Computed by the process"
        elif is_input and is_output:
            return "Selected by end-user and updated by process"
        else:
            return "Default"

    def _get_dataobject_example(self, template_param, example_value):
        """Get example DataObject parameter value"""
        if example_value:
            example_str = str(example_value)
            # If it looks like a full ID, use it
            if ':' in example_str and example_str.count(':') >= 2:
                return example_str
            # Otherwise build one
            content_types = template_param.get('DataObjectContentType', [])
            content_type = content_types[0] if content_types else 'work-product-component--Generic'
            return f"{{{{NAMESPACE}}}}:{content_type}:example-{example_str}:"

        # Generate intelligent default
        content_types = template_param.get('DataObjectContentType', [])
        content_type = content_types[0] if content_types else 'work-product-component--Generic'
        title_safe = template_param.get('Title', 'object').lower().replace(' ', '-')
        return f"{{{{NAMESPACE}}}}:{content_type}:example-{title_safe}-1:"

    def _get_double_example(self, template_param, example_value):
        """Get example Double parameter value"""
        if example_value is not None:
            try:
                return float(example_value)
            except (ValueError, TypeError):
                pass

        # Generate intelligent default based on parameter name
        title = template_param.get('Title', '').lower()
        if 'percentile' in title:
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

    def _get_integer_example(self, template_param, example_value):
        """Get example Integer parameter value"""
        if example_value is not None:
            try:
                return int(float(example_value))
            except (ValueError, TypeError):
                pass
        return 1

    def _get_boolean_example(self, template_param, example_value):
        """Get example Boolean parameter value"""
        if example_value is not None:
            if isinstance(example_value, bool):
                return example_value
            return str(example_value).lower() in ['true', 'yes', '1', 'y', 't']
        return False

    def _get_timeindex_example(self, template_param, example_value):
        """Get example TimeIndex parameter value"""
        if example_value:
            return str(example_value)
        return datetime.now().strftime("%Y-%m-%dT%H:%M:%SZ")

    def _get_string_example(self, template_param, example_value):
        """Get example String parameter value"""
        if example_value:
            return str(example_value)

        # Generate intelligent default based on parameter name
        title = template_param.get('Title', '').lower()
        if 'curve' in title:
            return "GR"
        elif 'id' in title or 'identifier' in title:
            return "Example-ID-1"
        elif 'name' in title:
            return "Example Name"
        elif 'wellbore' in title:
            return "WellboreA"
        elif 'well' in title:
            return "WellA"
        else:
            return "Example String Value"

    def _extract_kind_type(self, param_kind):
        """Extract parameter kind type from full reference"""
        # Extract "DataObject" from "osdu:wks:reference-data--ParameterKind:DataObject:"
        if ':ParameterKind:' in param_kind:
            parts = param_kind.split(':ParameterKind:')
            if len(parts) > 1:
                kind_type = parts[-1].rstrip(':').strip()
                return kind_type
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