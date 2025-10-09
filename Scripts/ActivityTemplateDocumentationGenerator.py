import os
import json
from datetime import datetime


class ActivityTemplateDocumentationGenerator:
    """Generate documentation matching exact OSDU VolumeOfShaleCalculation-GR.1.md format"""

    def generate_documentation(self, json_path):
        """Generate markdown documentation for ActivityTemplate"""

        print(f"📄 Generating documentation for: {os.path.basename(json_path)}")

        # Load the JSON
        with open(json_path, 'r', encoding='utf-8') as f:
            template = json.load(f)

        # Extract template info
        data = template.get('data', {})
        template_name = data.get('Name', 'Unknown Template')
        description = data.get('Description', '')
        source = data.get('Source', '')

        # Extract domain info
        domain = data.get('Domain', {})
        domain_l1 = domain.get('L1', 'Unknown')
        domain_l2 = domain.get('L2', 'Unknown')

        # Get template file name (without path)
        file_basename = os.path.basename(json_path).replace('.json', '')

        # Separate input and output parameters
        parameters = data.get('Parameters', [])
        input_params = [p for p in parameters if p.get('IsInput', False)]
        output_params = [p for p in parameters if p.get('IsOutput', False)]

        # Build markdown documentation
        doc = self._build_markdown_doc(
            template_name, description, source,
            domain_l1, domain_l2, file_basename,
            input_params, output_params, json_path
        )

        # Save documentation in same folder as JSON
        json_dir = os.path.dirname(json_path)
        doc_path = os.path.join(json_dir, f"{file_basename}.md")

        # Write markdown file
        with open(doc_path, 'w', encoding='utf-8') as f:
            f.write(doc)

        print(f"✅ Generated documentation: {doc_path}")
        return doc_path

    def _build_markdown_doc(self, template_name, description, source,
                            domain_l1, domain_l2, file_basename,
                            input_params, output_params, json_path):
        """Build complete markdown documentation"""

        # Build header
        doc = f"""# {template_name}

    **Status:** PUBLISHED  
    **Domain:** {domain_l1}.{domain_l2}  
    **Source:** {source}

    ## Description

    {description}

    ## Record Information

    * **Record ID:** `{{{{NAMESPACE}}}}:master-data--ActivityTemplate:{domain_l1}.{domain_l2}--{file_basename}`
    * **Schema Kind:** `osdu:wks:master-data--ActivityTemplate:1.1.0`
    * **Record Version:** `1`

    ---

    ## Input and Output Parameters

    """

        # Add input parameters section
        if input_params:
            doc += "### Input Parameters\n\n"
            doc += self._build_parameter_table(input_params)
            doc += "\n"
        else:
            doc += "### Input Parameters\n\nNo input parameters defined.\n\n"

        # Add output parameters section
        if output_params:
            doc += "### Output Parameters\n\n"
            doc += self._build_parameter_table(output_params)
            doc += "\n"
        else:
            doc += "### Output Parameters\n\nNo output parameters defined.\n\n"

        # Add footer
        doc += """
    ---

    ## Usage Notes

    * Minimum Occurrence of `1` is a required parameter
    * Maximum Occurrence of `-1` represents infinity (arrays)
    * Default values can be overwritten by the user
    * Parameters can have either a UnitQuantity or a PropertyType

    ---

    ## Copyright Notice

    _**Copyright 2025, The Open Group**_  
    _Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._
    """

        return doc

    def _build_parameter_table(self, parameters):
        """Build markdown table for parameters"""

        # Table header
        table = """| Parameter Name | Parameter Kind | Description | Min Occurs | Max Occurs | Default Value |
    |----------------|----------------|-------------|------------|------------|---------------|
    """

        for param in parameters:
            # Extract parameter details
            name = param.get('Title', param.get('Name', 'Unknown'))

            # Get parameter kind (extract simple name)
            param_kind = param.get('AllowedParameterKind', '')
            if ':ParameterKind:' in param_kind:
                param_kind = param_kind.split(':ParameterKind:')[1].rstrip(':')

            description = param.get('Description', '')
            min_occurs = param.get('MinOccurs', 0)
            max_occurs = param.get('MaxOccurs', 1)

            # Format max occurs (-1 = infinity)
            max_occurs_str = 'Infinity' if max_occurs == -1 else str(max_occurs)

            # Get default value
            default_value = self._format_default_value(param.get('DefaultValue', ''))

            # Add row
            table += f"| `{name}` | {param_kind} | {description} | {min_occurs} | {max_occurs_str} | {default_value} |\n"

        return table

    def _format_default_value(self, default_value):
        """Format default value for display"""

        if not default_value:
            return ""

        if isinstance(default_value, dict):
            # Extract the actual value from the complex default structure
            if 'StringParameter' in default_value:
                return f"`{default_value['StringParameter']}`"
            elif 'DataQuantityParameter' in default_value:
                return f"`{default_value['DataQuantityParameter']}`"
            elif 'IntegerQuantityParameter' in default_value:
                return f"`{default_value['IntegerQuantityParameter']}`"
            elif 'BooleanParameter' in default_value:
                return f"`{default_value['BooleanParameter']}`"
            elif 'DataObjectParameter' in default_value:
                return f"`{default_value['DataObjectParameter']}`"
            elif 'TimeIndexParameter' in default_value:
                return f"`{default_value['TimeIndexParameter']}`"
            else:
                return ""

        return f"`{default_value}`"

    def find_schema_root(self):
        """Find schema root directory"""
        current = os.getcwd()
        while current != os.path.dirname(current):
            if os.path.exists(os.path.join(current, "Scripts")):
                return current
            current = os.path.dirname(current)
        return os.getcwd()

    def build_exact_osdu_documentation(self, template, json_path):
        """Build documentation matching exact VolumeOfShaleCalculation-GR.1.md format"""

        data = template.get('data', {})
        name = data.get('Name', 'Unknown Template')
        description = data.get('Description', 'No description provided')
        domain = data.get('Domain', {})
        parameters = data.get('Parameters', [])

        # Extract domain information
        domain_l1 = domain.get('L1', 'Unknown')
        domain_l2 = domain.get('L2', 'Unknown')

        # Build domain path exactly like the example
        if domain_l1 == 'Subsurface' and domain_l2 == 'GeologyPetrophysics':
            domain_display = "Subsurface.Geology-Petrophysics"
            record_domain = "GeologyPetrophysics"
        else:
            domain_display = f"{domain_l1}.{domain_l2}"
            record_domain = domain_l2

        # Build the documentation exactly matching the format
        doc = f"""<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# {name} <br> [Status: Accepted]
{description}

* Record ID: `{{{{NAMESPACE}}}}:master-data--ActivityTemplate:{record_domain}--{name}.1`
* Record Version: `1`
* Status: `PUBLISHED`
* First deployed with OSDU ActivityTemplate workflow
* Governance Authorities: OSDU
* Schema Kind: `{template.get('kind', 'osdu:wks:master-data--ActivityTemplate:1.1.0')}`
* Link to &rarr; [Authoring Schema ActivityTemplate.1.1.0.json](../../../Authoring/master-data/ActivityTemplate.1.1.0.json)
* Link to &rarr; [Generated Schema ActivityTemplate.1.1.0.json](../../../Generated/master-data/ActivityTemplate.1.1.0.json)
* Link to &rarr; [Community Schema Registration Resource ActivityTemplate.1.1.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/blob/master/SchemaRegistrationResources/shared-schemas/osdu/master-data/ActivityTemplate.1.1.0.json?ref_type=heads)
* Link to &rarr; [Example Record {name}_Example.1.json](../../../Examples/WorkedExamples/OsduStandardActivityExamples/{domain_display}/{name}_Example.1.json)

[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)

---

# Overview Diagram of this Activity Template

![overview diagram](../_diagrams/{domain_display}/{name}.1.png)

**Note:** This diagram is for informational purposes only. For complete details, please refer to the [tables below](#input-and-output-parameters-and-default-values-of-this-activity-template) and the [Activity Template documentation](https://community.opengroup.org/osdu/data/data-definitions/-/blob/master/Examples/WorkedExamples/Activity/README.md). Where arrays of parameters are permitted, the number (or length) of parameter arrays (e.g., index or indices: 0, 1, 2) **must match**. Refer to [Parameter Array Index and Indices Usage](#parameter-array-index-and-indices-usage).

[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)

---

# Input and Output Parameters, and Default values of this Activity Template
Notes:
* Default values can be overwritten by the user
* Minimum Occurrence of `1` is a required property. Infinity is represented by a `-1`
* Parameters can have either a `UnitQuantity` or a PWLS `PropertyType`


"""

        # Separate input and output parameters
        input_params = [p for p in parameters if p.get('IsInput', False)]
        output_params = [p for p in parameters if p.get('IsOutput', False)]

        # Generate input parameters table
        if input_params:
            doc += "## 1. Table of Input Parameters\n\n"
            doc += self.build_exact_parameter_table(input_params)
            doc += "\n\n"

        # Generate output parameters table
        if output_params:
            section_num = "2" if input_params else "1"
            doc += f"## {section_num}. Table of Output Parameters\n\n"
            doc += self.build_exact_parameter_table(output_params)
            doc += "\n\n"

        # Add footer sections exactly like the example
        doc += """[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)

---

# Activity Template Usage

This specialised Activity Template, developed by the OSDU Forum, supports and facilitates standardised processes and workflows across organisations. Activity Templates enhance the OSDU Data Platform's Lineage capability, supporting complex workflows and derived data sets.
The `ExtensionProperties` block is not included with this Activity Template record. Should an organisation choose to customise or extend this provided Activity Template, it is recommended that they create a new record version with a unique and recognisable record `ID`, and register it within their own OSDU Data Platform environment.
The Activity Template record `ID` follows the pattern:`master-data--ActivityTemplate:<OSDU Level 1 Domain>.<OSDU Level 2 Domain>--<Template Name>`. For example: `master-data--ActivityTemplate:Subsurface.GeologyPetrophysics--VolumeOfShaleCalculation-GR`.
Record variables are represented using double curly brackets, e.g., `{{VARIABLE}}`, following the pattern of OSDU Data Platform reference value manifests.

---

### Parameter Array Index and Indices Usage

When working with parameter arrays in this Activity Template, it is essential to maintain consistency in the **number** (or **length**) of arrays across all parameters. Each **index** (or collectively, **indices**) within the arrays represents a specific "sub-activity" or data mapping (e.g., `Index 0` aligns parameters across all arrays for one sub-activity, `Index 1` for the next, and so on).

[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)

---

# Copyright Notice
_**Copyright 2025, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._

"""

        return doc

    def build_exact_parameter_table(self, parameters):
        """Build parameter table exactly matching VolumeOfShaleCalculation-GR format"""

        # Exact table header from the example
        table = """
| Parameter Name                  | Parameter Kind | Description                                                                                                        | Default Value | Data Object Content Type              | Unit Quantity | PWLS Property Name | Minimum Occurrence [Required] | Maximum Occurrence |
|---------------------------------|----------------|--------------------------------------------------------------------------------------------------------------------|---------------|---------------------------------------|---------------|--------------------|-------------------------------|--------------------|"""

        for param in parameters:
            # Parameter name with backticks
            name = f"`{param.get('Name', 'Unknown')}`"

            # Parameter kind - extract simple name from full reference
            param_kind_full = param.get('AllowedParameterKind', '')
            if ':ParameterKind:' in param_kind_full:
                # Extract the parameter kind name
                parts = param_kind_full.split(':ParameterKind:')
                if len(parts) > 1:
                    param_kind = parts[1].rstrip(':')
                else:
                    param_kind = "Unknown"
            else:
                param_kind = param_kind_full.split(':')[-1].rstrip(':') if ':' in param_kind_full else param_kind_full

            # Description
            description = param.get('Description', 'No description provided')
            if len(description) > 100:
                # Wrap long descriptions but keep them readable
                description = description[:97] + "..."

            # Default value
            default_value = self.extract_default_value(param.get('DefaultValue'))

            # Data Object Content Type
            content_types = param.get('DataObjectContentType', [])
            if content_types:
                if isinstance(content_types, list):
                    # Format multiple content types
                    content_type = '`' + '`<br>`'.join(content_types) + '`' if len(
                        content_types) > 1 else f"`{content_types[0]}`"
                else:
                    content_type = f"`{content_types}`"
            else:
                content_type = ""

            # Unit Quantity vs PWLS Property Name
            unit_quantity = ""
            property_name = ""

            if param.get('UnitQuantityID'):
                unit_ref = param['UnitQuantityID']
                # Extract unit from reference
                if ':UnitQuantity:1:' in unit_ref:
                    unit_quantity = "Dimensionless"
                elif 'gamma ray API unit' in unit_ref:
                    unit_quantity = "gAPI"
                elif 'UnitQuantity' in unit_ref:
                    unit_quantity = "Unit Quantity"
                else:
                    unit_quantity = "Dimensionless"

            elif param.get('PropertyType'):
                prop_type = param['PropertyType']
                if isinstance(prop_type, dict):
                    property_name = prop_type.get('Name', '')
                else:
                    property_name = str(prop_type)

            # Occurrences
            min_occurs = param.get('MinOccurs', 1)
            max_occurs = param.get('MaxOccurs', 1)

            # Format exactly like the example
            max_occurs_display = "Infinity" if max_occurs == -1 else str(max_occurs)

            # Add table row with exact spacing
            table += f"\n| {name:<31} | {param_kind:<14} | {description:<114} | {default_value:<13} | {content_type:<37} | {unit_quantity:<13} | {property_name:<18} | {min_occurs:<29} | {max_occurs_display:<18} |"

        return table

    def extract_default_value(self, default_value):
        """Extract default value exactly like the example format"""
        if not default_value:
            return ""

        if isinstance(default_value, dict):
            # Look for the actual parameter value in order of preference
            if 'StringParameter' in default_value:
                return f"`{default_value['StringParameter']}`"
            elif 'DataQuantityParameter' in default_value:
                return f"`{default_value['DataQuantityParameter']}`"
            elif 'IntegerQuantityParameter' in default_value:
                return f"`{default_value['IntegerQuantityParameter']}`"
            elif 'BooleanParameter' in default_value:
                return f"`{default_value['BooleanParameter']}`"
            elif 'DataObjectParameter' in default_value:
                return f"`{default_value['DataObjectParameter']}`"
            elif 'TimeIndexParameter' in default_value:
                return f"`{default_value['TimeIndexParameter']}`"
            else:
                return ""

        return f"`{default_value}`"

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
            generator.generate_documentation(json_path)
        else:
            print(f"Usage: python ActivityTemplateDocumentationGenerator.py <json_file_path>")
            print(f"Error: File not found or not a JSON file: {json_path}")
    else:
        print("Usage: python ActivityTemplateDocumentationGenerator.py <json_file_path>")