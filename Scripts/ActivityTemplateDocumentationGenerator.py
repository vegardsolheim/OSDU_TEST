import os
import json
from datetime import datetime


class ActivityTemplateDocumentationGenerator:
    """Generate markdown documentation matching VolumeOfShaleCalculation format"""

    def __init__(self):
        pass

    def generate_documentation(self, template_data, json_path, state='Pending'):
        """
        Generate markdown documentation for ActivityTemplate with state from workbook

        Args:
            template_data: The ActivityTemplate JSON data (already loaded)
            json_path: Path to the JSON file (for output path)
            state: Template state from Excel workbook (Accepted, Pending, Rejected, Deferred)

        Returns:
            Path to generated markdown file
        """

        print(f"📄 Generating documentation for: {os.path.basename(json_path)}")

        # Extract template info (template_data is already loaded, no need to read file)
        data = template_data.get('data', {})
        template_name = data.get('Name', 'Unknown Template')
        description = data.get('Description', '')
        source = data.get('Source', '')
        record_id = template_data.get('id', '')
        template_kind = template_data.get('kind', '')
        template_version = template_data.get('version', 1)

        # Extract domain info from record ID
        domain_l1, domain_l2 = self._extract_domain_from_id(record_id)

        # Get template file name
        file_basename = os.path.basename(json_path).replace('.json', '')

        # Separate input and output parameters
        parameters = data.get('Parameters', [])
        input_params = [p for p in parameters if p.get('IsInput', False)]
        output_params = [p for p in parameters if p.get('IsOutput', False)]

        # Build complete documentation WITH STATE
        doc = self._build_complete_documentation(
            template_name, description, source, record_id,
            domain_l1, domain_l2, file_basename,
            input_params, output_params,
            template_kind, template_version,
            state  # ← NEW: Pass state
        )

        # Save documentation in same folder as JSON
        json_dir = os.path.dirname(json_path)
        doc_path = os.path.join(json_dir, f"{file_basename}.md")

        # Write markdown file
        with open(doc_path, 'w', encoding='utf-8') as f:
            f.write(doc)

        print(f"✅ Generated documentation: {doc_path}")
        return doc_path

    def _extract_domain_from_id(self, record_id):
        """Extract domain L1 and L2 from record ID"""
        try:
            # Pattern: namespace:master-data--ActivityTemplate:Domain.L1Domain.L2--TemplateName.1
            parts = record_id.split('ActivityTemplate:')
            if len(parts) > 1:
                domain_part = parts[1].split('--')[0]
                domain_parts = domain_part.split('.')
                if len(domain_parts) >= 2:
                    return domain_parts[0], domain_parts[1]
        except:
            pass
        return 'Unknown', 'Unknown'

    def _build_complete_documentation(self, template_name, description, source, record_id,
                                      domain_l1, domain_l2, file_basename,
                                      input_params, output_params,
                                      template_kind, template_version,
                                      state):  # ← NEW: Accept state parameter
        """Build complete markdown documentation matching VolumeOfShaleCalculation format"""

        # Build full documentation with STATE from workbook
        doc = f"""<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# {template_name} <br> [Status: {state}]
{description}

* Record ID: `{record_id}`
* Record Version: `{template_version}`
* Status: `{state.upper()}`
* Governance Authorities: OSDU
* Schema Kind: `{template_kind}`
* Link to &rarr; [Authoring Schema ActivityTemplate.1.1.0.json](../../../Authoring/master-data/ActivityTemplate.1.1.0.json)
* Link to &rarr; [Generated Schema ActivityTemplate.1.1.0.json](../../../Generated/master-data/ActivityTemplate.1.1.0.json)
* Link to &rarr; [Community Schema Registration Resource ActivityTemplate.1.1.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/blob/master/SchemaRegistrationResources/shared-schemas/osdu/master-data/ActivityTemplate.1.1.0.json?ref_type=heads)

[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)

---

# Overview Diagram of this Activity Template

![overview diagram](../_diagrams/{domain_l1}.{domain_l2}/{file_basename}.png)

**Note:** This diagram is for informational purposes only. For complete details, please refer to the [tables below](#input-and-output-parameters-and-default-values-of-this-activity-template) and the [Activity Template documentation](https://community.opengroup.org/osdu/data/data-definitions/-/blob/master/Examples/WorkedExamples/Activity/README.md). Where arrays of parameters are permitted, the number (or length) of parameter arrays (e.g., index or indices: 0, 1, 2) **must match**. Refer to [Parameter Array Index and Indices Usage](#parameter-array-index-and-indices-usage).

[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)

---

# Input and Output Parameters, and Default values of this Activity Template
Notes:
* Default values can be overwritten by the user
* Minimum Occurrence of `1` is a required property. Infinity is represented by a `-1`
* Parameters can have either a `UnitQuantity` or a PWLS `PropertyType`


"""

        # Add input parameters
        if input_params:
            doc += "## 1. Table of Input Parameters\n\n\n"
            doc += self._build_osdu_parameter_table(input_params)
            doc += "\n[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)\n\n\n---\n\n"

        # Add output parameters
        if output_params:
            doc += "## 2. Table of Output Parameters\n\n"
            doc += self._build_osdu_parameter_table(output_params)
            doc += "\n[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)\n\n---\n"

        # Add usage section
        doc += self._build_usage_section(domain_l1, domain_l2)

        # Add copyright
        doc += """
---
# Copyright Notice
_**Copyright 2025, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._"""

        return doc

    def _build_osdu_parameter_table(self, parameters):
        """Build parameter table matching OSDU format exactly"""

        # Full OSDU table header
        table = """| Parameter Name                  | Parameter Kind | Description                                                                                                        | Default Value | Data Object Content Type              | Unit Quantity | PWLS Property Name | Minimum Occurrence [Required] | Maximum Occurrence |
    |---------------------------------|----------------|--------------------------------------------------------------------------------------------------------------------|---------------|---------------------------------------|---------------|--------------------|-------------------------------|--------------------|
    """

        for param in parameters:
            # Extract values
            title = param.get('Title', 'Unknown')

            # Get Parameter Kind - SINGLE clean extraction
            param_kind_full = param.get('AllowedParameterKind', '')
            param_kind = 'Unknown'

            if param_kind_full and 'ParameterKind:' in param_kind_full:
                # Split on 'ParameterKind:' and take everything after it
                # Example: "osdu:wks:reference-data--ParameterKind:DataObject:" -> "DataObject"
                parts = param_kind_full.split('ParameterKind:')
                if len(parts) > 1:
                    param_kind = parts[-1].strip(':').strip()
            elif param_kind_full:
                param_kind = param_kind_full

            description = param.get('Description', '')

            # Default value
            default_value = self._format_default_value(param.get('DefaultValue', {}))

            # Data Object Content Type
            content_types = param.get('DataObjectContentType', [])
            content_type_str = ''
            if content_types:
                content_type_str = ', '.join([f'`{ct}`' for ct in content_types])

            # Unit Quantity - extract name from ID
            unit_quantity = ''
            if 'UnitQuantityID' in param:
                unit_id = param['UnitQuantityID']
                if ':UnitQuantity:' in unit_id:
                    unit_name = unit_id.split(':UnitQuantity:')[1].rstrip(':')
                    if unit_name == '1':
                        unit_quantity = 'Dimensionless'
                    else:
                        unit_quantity = unit_name

            # Property Type Name
            property_name = ''
            if 'PropertyType' in param:
                property_name = param['PropertyType'].get('Name', '')

            # Min/Max Occurs
            min_occurs = param.get('MinOccurs', 1)
            max_occurs = param.get('MaxOccurs', 1)
            max_occurs_str = 'Infinity' if max_occurs == -1 else str(max_occurs)

            # Build row with proper padding (31 chars for parameter name)
            title_padded = f"{title:<31}"

            table += f"| `{title_padded}` | {param_kind:<14} | {description:<114} | {default_value:<13} | {content_type_str:<37} | {unit_quantity:<13} | {property_name:<18} | {min_occurs:<29} | {max_occurs_str:<18} |\n"

        return table

    def _format_default_value(self, default_value):
        """Format default value for display"""

        if not default_value or not isinstance(default_value, dict):
            return ""

        # Extract the actual value
        if 'StringParameter' in default_value:
            return f"`{default_value['StringParameter']}`"
        elif 'DataQuantityParameter' in default_value:
            return f"`{default_value['DataQuantityParameter']}`"
        elif 'IntegerQuantityParameter' in default_value:
            return f"`{default_value['IntegerQuantityParameter']}`"
        elif 'BooleanParameter' in default_value:
            return f"`{default_value['BooleanParameter']}`"
        elif 'DataObjectParameter' in default_value:
            # Extract just the value part
            param_value = default_value['DataObjectParameter']
            if ':' in param_value:
                param_value = param_value.split(':')[-2]
            return f"`{param_value}`"

        return ""

    def _build_usage_section(self, domain_l1, domain_l2):
        """Build Activity Template usage section"""

        return f"""
# Activity Template Usage

This specialised Activity Template, developed by the OSDU Forum, supports and facilitates standardised processes and workflows across organisations. Activity Templates enhance the OSDU Data Platform's Lineage capability, supporting complex workflows and derived data sets.

The `ExtensionProperties` block is not included with this Activity Template record. Should an organisation choose to customise or extend this provided Activity Template, it is recommended that they create a new record version with a unique and recognisable record `ID`, and register it within their own OSDU Data Platform environment.

The Activity Template record `ID` follows the pattern:`master-data--ActivityTemplate:<OSDU Level 1 Domain>.<OSDU Level 2 Domain>--<Template Name>`.  For example: `master-data--ActivityTemplate:{domain_l1}.{domain_l2}--<TemplateName>`.

Record variables are represented using double curly brackets, e.g., `{{{{VARIABLE}}}}`, following the pattern of OSDU Data Platform reference value manifests.

---

### Parameter Array Index and Indices Usage

When working with parameter arrays in this Activity Template, it is essential to maintain consistency in the **number** (or **length**) of arrays across all parameters. Each **index** (or collectively, **indices**) within the arrays represents a specific "sub-activity" or data mapping (e.g., `Index 0` aligns parameters across all arrays for one sub-activity, `Index 1` for the next, and so on).

[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)

"""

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

    generator = ActivityTemplateDocumentationGenerator()
    if len(sys.argv) > 1:
        json_path = sys.argv[1]
        if os.path.exists(json_path) and json_path.endswith('.json'):
            # For command-line usage, load the JSON and use default state
            with open(json_path, 'r', encoding='utf-8') as f:
                template_data = json.load(f)
            generator.generate_documentation(template_data, json_path, state='Pending')
        else:
            print(f"Usage: python ActivityTemplateDocumentationGenerator.py <json_file_path>")
            print(f"Error: File not found or not a JSON file: {json_path}")
    else:
        print("Usage: python ActivityTemplateDocumentationGenerator.py <json_file_path>")