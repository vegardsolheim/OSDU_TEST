import os
import json
from typing import Dict, List, Any, Optional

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


class ActivityTemplateDocumentationGenerator:
    """Enhanced documentation generator for ActivityTemplate records"""

    def __init__(self, template_record: Dict, template_info: Dict):
        self.template_record = template_record
        self.template_info = template_info
        self.template_name = template_info["Template Name"]
        self.domain_l1 = template_info["Domain Level 1"]
        self.domain_l2 = template_info["Domain Level 2"]
        self.description = template_info["Description"]
        self.source = template_info.get("Source", "OSDU Forum")

        # Separate parameters by type
        self.parameters = template_record.get('data', {}).get('Parameters', [])
        self.input_params = [p for p in self.parameters if p.get("IsInput", False)]
        self.output_params = [p for p in self.parameters if p.get("IsOutput", False)]

    def generate_comprehensive_documentation(self) -> str:
        """Generate comprehensive markdown documentation matching OSDU standards"""

        # Build the complete markdown document
        sections = [
            self._build_header_section(),
            self._build_overview_section(),
            self._build_diagram_section(),
            self._build_parameters_section(),
            self._build_usage_section(),
            self._build_parameter_array_section(),
            self._build_footer_section()
        ]

        return "\n".join(sections)

    def _build_header_section(self) -> str:
        """Build the document header with TOC and metadata"""
        domain_path = f"{self.domain_l1}.{self.domain_l2}"
        record_id = f"{{{{NAMESPACE}}}}:master-data--ActivityTemplate:{domain_path}--{self.template_name}.1"

        return f"""<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# {self.template_name} Activity Template <br> [Status: Accepted]
{self.description}

* Record ID: `{record_id}`
* Record Version: `1`
* Status: `PUBLISHED`
* First deployed with milestone M25, tag v0.28.3
* Governance Authorities: {self.source}
* Schema Kind: `osdu:wks:master-data--ActivityTemplate:1.1.0`
* Link to &rarr; [Authoring Schema ActivityTemplate.1.1.0.json](../../../Authoring/master-data/ActivityTemplate.1.1.0.json)
* Link to &rarr; [Generated Schema ActivityTemplate.1.1.0.json](../../../Generated/master-data/ActivityTemplate.1.1.0.json)
* Link to &rarr; [Community Schema Registration Resource ActivityTemplate.1.1.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/blob/master/SchemaRegistrationResources/shared-schemas/osdu/master-data/ActivityTemplate.1.1.0.json?ref_type=heads)
* Link to &rarr; [Example Record {self.template_name}_Example.1.json](../../../Examples/WorkedExamples/OsduStandardActivityExamples/{domain_path}/{self.template_name}_Example.1.json)

[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)"""

    def _build_overview_section(self) -> str:
        """Build the overview section with activity description"""
        return f"""

---

# Overview Diagram of this Activity Template

![overview diagram](../_diagrams/{self.domain_l1}.{self.domain_l2}/{self.template_name}.1.png)

**Note:** This diagram is for informational purposes only. For complete details, please refer to the [tables below](#input-and-output-parameters-and-default-values-of-this-activity-template) and the [Activity Template documentation](https://community.opengroup.org/osdu/data/data-definitions/-/blob/master/Examples/WorkedExamples/Activity/README.md). Where arrays of parameters are permitted, the number (or length) of parameter arrays (e.g., index or indices: 0, 1, 2) **must match**. Refer to [Parameter Array Index and Indices Usage](#parameter-array-index-and-indices-usage).

[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)"""

    def _build_diagram_section(self) -> str:
        """Build diagram placeholder section"""
        return f"""

---

# Input and Output Parameters, and Default values of this Activity Template
Notes:
* Default values can be overwritten by the user
* Minimum Occurrence of `1` is a required property. Infinity is represented by a `-1`
* Parameters can have either a `UnitQuantity` or a PWLS `PropertyType`"""

    def _build_parameters_section(self) -> str:
        """Build detailed parameter tables"""
        input_table = self._build_parameter_table(self.input_params, "Input")
        output_table = self._build_parameter_table(self.output_params, "Output")

        return f"""

## 1. Table of Input Parameters

{input_table}

[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)

---

## 2. Table of Output Parameters

{output_table}

[Back to TOC](#TOC)"""

    def _build_parameter_table(self, parameters: List[Dict], param_type: str) -> str:
        """Build a detailed parameter table"""
        if not parameters:
            return f"No {param_type.lower()} parameters defined."

        # Table header
        table = """| Parameter Name | Parameter Kind | Description | Default Value | Data Object Content Type | Unit Quantity | PWLS Property Name | Minimum Occurrence [Required] | Maximum Occurrence |
|----------------|----------------|-------------|---------------|-------------------------|---------------|--------------------|-------------------------------|--------------------|"""

        # Table rows
        for param in parameters:
            name = param.get("Title", "")
            param_kind = self._extract_param_kind(param.get("AllowedParameterKind", ""))
            description = param.get("Description", "")
            default_value = self._format_default_value(param.get("DefaultValue"))
            content_types = " | ".join(param.get("DataObjectContentType", []))
            unit_quantity = self._extract_unit_quantity_display(param.get("UnitQuantityID", ""))
            property_name = param.get("PropertyType", {}).get("Name", "")
            min_occurs = param.get("MinOccurs", 1)
            max_occurs = "Infinity" if param.get("MaxOccurs", 1) == -1 else param.get("MaxOccurs", 1)

            table += f"\n| `{name}` | {param_kind} | {description} | `{default_value}` | `{content_types}` | {unit_quantity} | {property_name} | {min_occurs} | {max_occurs} |"

        return table

    def _build_usage_section(self) -> str:
        """Build the usage section with examples and guidance"""
        domain_path = f"{self.domain_l1}.{self.domain_l2}"

        return f"""

---
# Activity Template Usage

This specialised Activity Template, developed by the {self.source}, supports and facilitates standardised processes and workflows across organisations. Activity Templates enhance the OSDU Data Platform's Lineage capability, supporting complex workflows and derived data sets.

The `ExtensionProperties` block is not included with this Activity Template record. Should an organisation choose to customise or extend this provided Activity Template, it is recommended that they create a new record version with a unique and recognisable record `ID`, and register it within their own OSDU Data Platform environment.

The Activity Template record `ID` follows the pattern:`master-data--ActivityTemplate:<OSDU Level 1 Domain>.<OSDU Level 2 Domain>--<Template Name>`.  For example: `master-data--ActivityTemplate:{self.domain_l1}.{self.domain_l2}--{self.template_name}`.

Record variables are represented using double curly brackets, e.g., `{{{{VARIABLE}}}}`, following the pattern of OSDU Data Platform reference value manifests.

---"""

    def _build_parameter_array_section(self) -> str:
        """Build parameter array usage section with examples"""
        # Find array parameters (those with MaxOccurs > 1 or -1)
        array_params = [p for p in self.parameters if p.get("MaxOccurs", 1) != 1]

        if not array_params:
            return ""

        # Build examples for array parameters
        examples_section = """

### Parameter Array Index and Indices Usage

When working with parameter arrays in this Activity Template, it is essential to maintain consistency in the **number** (or **length**) of arrays across all parameters. Each **index** (or collectively, **indices**) within the arrays represents a specific "sub-activity" or data mapping (e.g., `Index 0` aligns parameters across all arrays for one sub-activity, `Index 1` for the next, and so on). An example of matching array parameters can be seen below:"""

        # Generate example parameter objects for array parameters
        for i, param in enumerate(array_params[:2]):  # Show examples for first 2 array parameters
            param_name = param.get("Title", "")
            param_kind = self._extract_param_kind(param.get("AllowedParameterKind", ""))

            for index in range(2):  # Show Index 0 and Index 1
                context_note = self._generate_context_note(param_name, index)

                examples_section += f"""

<details>

<summary markdown="span">{param_kind} parameter object <code>{param_name}</code> for Index {index}{context_note}</summary>

<OsduImportJSON>[Example Activity record, full record](../../../Examples/WorkedExamples/OsduStandardActivityExamples/{self.domain_l1}.{self.domain_l2}/{self.template_name}_Example.1.json#only.data.Parameters[{i + index}])</OsduImportJSON>

```json
{{
  "data": {{
    "Parameters": [
      {{
        "Title": "{param_name}",
        "Index": {index},
        "Selection": "{self._generate_selection_example(param_name, index)}",
        {self._generate_parameter_value_example(param, index)}
        "ParameterKindID": "namespace:reference-data--ParameterKind:{param_kind}:",
        "ParameterRoleID": "namespace:reference-data--ParameterRole:{'Input' if param.get('IsInput') else 'Output'}:"
      }}
    ]
  }}
}}
```

</details>"""

        examples_section += f"""



[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)"""

        return examples_section

    def _build_footer_section(self) -> str:
        """Build the copyright footer"""
        return """

---
# Copyright Notice
_**Copyright 2025, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._"""

    def _extract_param_kind(self, param_kind_id: str) -> str:
        """Extract parameter kind name from full ID"""
        if not param_kind_id:
            return ""
        parts = param_kind_id.split(":")
        if len(parts) >= 3:
            return parts[-2]
        return param_kind_id

    def _format_default_value(self, default_value: Optional[Dict]) -> str:
        """Format default value for display in table"""
        if not default_value:
            return ""

        # Look for the actual value in various parameter types
        value_keys = ["StringParameter", "DataQuantityParameter", "IntegerQuantityParameter",
                      "BooleanParameter", "DataObjectParameter", "TimeIndexParameter"]

        for key in value_keys:
            if key in default_value:
                return str(default_value[key])

        return ""

    def _extract_unit_quantity_display(self, unit_qty_id: str) -> str:
        """Extract display name from UnitQuantity ID"""
        if not unit_qty_id:
            return ""

        # Extract from pattern like "{{NAMESPACE}}:reference-data--UnitQuantity:dimensionless:"
        parts = unit_qty_id.split(":")
        if len(parts) >= 3:
            return parts[-2].replace("--", " ").title()

        return unit_qty_id

    def _generate_context_note(self, param_name: str, index: int) -> str:
        """Generate contextual note for parameter examples"""
        if "welllog" in param_name.lower() or "well" in param_name.lower():
            wellbore_names = ["WB1", "WB2", "WB3"]
            if index < len(wellbore_names):
                return f" (assuming to belong to Wellbore {wellbore_names[index]})"

        return ""

    def _generate_selection_example(self, param_name: str, index: int) -> str:
        """Generate realistic selection text for examples"""
        if index == 0:
            return "Selected by end-user"
        else:
            context = self._generate_context_note(param_name, index).replace(" (assuming to belong to ", "").replace(
                ")", "")
            if context:
                return f"Selected by end-user, {context}"
            else:
                return f"Selected by end-user for index {index}"

    def _generate_parameter_value_example(self, param: Dict, index: int) -> str:
        """Generate example parameter value JSON for documentation"""
        param_kind = self._extract_param_kind(param.get("AllowedParameterKind", ""))
        param_name = param.get("Title", "")

        if param_kind == "DataObject":
            sample_uuids = [
                "4ed87e4f-9919-4011-aa39-499953051cce",
                "5e12a983-c20d-40ed-bc9a-cf04c2ac7cfb",
                "6f23b094-ae3e-5122-bb4a-de05d3bd8dfa"
            ]
            uuid = sample_uuids[index % len(sample_uuids)]
            content_types = param.get("DataObjectContentType", ["work-product-component--DataObject"])
            content_type = content_types[0] if content_types else "work-product-component--DataObject"
            return f'"DataObjectParameter": "namespace:{content_type}:{uuid}:",'

        elif param_kind == "String":
            if "curve" in param_name.lower() and "id" in param_name.lower():
                curve_ids = ["GR", "CGR", "NPHI"]
                curve_id = curve_ids[index % len(curve_ids)]
                return f'"StringParameter": "{curve_id}",'
            else:
                return f'"StringParameter": "Example {param_name} {index + 1}",'

        elif param_kind == "Double":
            base_value = 1.0
            if "percentile" in param_name.lower():
                if "lower" in param_name.lower():
                    base_value = 5.0 + (index * 2.0)
                elif "upper" in param_name.lower():
                    base_value = 95.0 - (index * 2.0)
            elif "gamma" in param_name.lower():
                base_value = 25.0 + (index * 5.0)
            else:
                base_value = 1.0 + (index * 0.5)

            result = f'"DataQuantityParameter": {base_value},'

            # Add UoM if specified
            if uom_id := param.get('UnitQuantityID'):
                result += f'\n        "DataQuantityParameterUOMID": "namespace:reference-data--UnitOfMeasure:dimensionless:",'

            return result

        elif param_kind == "Boolean":
            bool_value = "true" if index == 0 else "false"
            return f'"BooleanParameter": {bool_value},'

        elif param_kind == "Integer":
            int_value = 1 + index
            return f'"IntegerQuantityParameter": {int_value},'

        else:
            return f'"StringParameter": "Example value",'


class ActivityTemplateDiagramGenerator:
    """Generator for ActivityTemplate workflow diagrams"""

    def __init__(self, template_record: Dict, template_info: Dict):
        self.template_record = template_record
        self.template_info = template_info
        self.template_name = template_info["Template Name"]
        self.domain_l1 = template_info["Domain Level 1"]
        self.domain_l2 = template_info["Domain Level 2"]

        self.parameters = template_record.get('data', {}).get('Parameters', [])
        self.input_params = [p for p in self.parameters if p.get("IsInput", False)]
        self.output_params = [p for p in self.parameters if p.get("IsOutput", False)]

    def generate_mermaid_diagram(self) -> str:
        """Generate a Mermaid flowchart diagram for the ActivityTemplate"""

        # Build the Mermaid diagram
        diagram_lines = [
            "```mermaid",
            "graph TD",
            "    %% Input Parameters"
        ]

        # Add input nodes
        for i, param in enumerate(self.input_params):
            node_id = f"IN{i + 1}"
            param_name = param.get("Title", "Input")
            param_kind = self._extract_param_kind(param.get("AllowedParameterKind", ""))

            # Style nodes based on parameter type
            if param_kind == "DataObject":
                style = "fill:#e1f5fe,stroke:#01579b,stroke-width:2px"
                shape = f"{node_id}[(\"{param_name}<br/>({param_kind})\")]"
            else:
                style = "fill:#f3e5f5,stroke:#4a148c,stroke-width:2px"
                shape = f"{node_id}[\"{param_name}<br/>({param_kind})\"]"

            diagram_lines.append(f"    {shape}")
            diagram_lines.append(f"    style {node_id} {style}")

        # Add the central activity template
        activity_node = "ACTIVITY"
        diagram_lines.extend([
            "    %% Activity Template",
            f"    {activity_node}" + "{\"" + self.template_name + "<br/>Activity Template\"}",
            f"    style {activity_node} fill:#fff3e0,stroke:#e65100,stroke-width:3px"
        ])

        # Add output nodes
        diagram_lines.append("    %% Output Parameters")
        for i, param in enumerate(self.output_params):
            node_id = f"OUT{i + 1}"
        param_name = param.get("Title", "Output")
        param_kind = self._extract_param_kind(param.get("AllowedParameterKind", ""))

        if param_kind == "DataObject":
            style = "fill:#e8f5e8,stroke:#1b5e20,stroke-width:2px"
            shape = f'{node_id}[("{param_name}<br/>({param_kind})")]'
        else:
            style = "fill:#fff8e1,stroke:#e65100,stroke-width:2px"
            shape = f'{node_id}["{param_name}<br/>({param_kind})"]'

        diagram_lines.append(f"    {shape}")
        diagram_lines.append(f"    style {node_id} {style}")

        # Add connections
        diagram_lines.append("    %% Connections")

        # Input to activity
        for i in range(len(self.input_params)):
            diagram_lines.append(f"    IN{i + 1} --> {activity_node}")

        # Activity to output
        for i in range(len(self.output_params)):
            diagram_lines.append(f"    {activity_node} --> OUT{i + 1}")

        diagram_lines.append("```")

        return "\n".join(diagram_lines)

    def generate_diagram_placeholder(self) -> str:
        """Generate a placeholder for diagram file creation"""
        domain_path = f"{self.domain_l1}.{self.domain_l2}"
        diagram_path = f"../_diagrams/{domain_path}/{self.template_name}.1.png"

        return f"""# Diagram Generation Instructions

To create the diagram for this ActivityTemplate:

1. **Mermaid Diagram Code:**

{self.generate_mermaid_diagram()}

2. **Save Location:**
   - Create directory: `_diagrams/{domain_path}/`
   - Save as: `{self.template_name}.1.png`
   - Full path: `{diagram_path}`

3. **Generation Options:**
   - Use Mermaid Live Editor: https://mermaid.live/
   - Use Mermaid CLI: `mmdc -i diagram.mmd -o {self.template_name}.1.png`
   - Use VS Code Mermaid extension
   - Use online Mermaid to PNG converters

4. **Diagram Guidelines:**
   - Use consistent colors for parameter types
   - DataObject parameters use cylinder shapes
   - String/Numeric parameters use rectangle shapes
   - Activity Template uses hexagon shape
   - Include parameter types in labels

The diagram should show the flow from input parameters through the ActivityTemplate to output parameters.
"""

    def _extract_param_kind(self, param_kind_id: str) -> str:
        """Extract parameter kind name from full ID"""
        if not param_kind_id:
            return "String"
        parts = param_kind_id.split(":")
        if len(parts) >= 3:
            return parts[-2]
        return param_kind_id


def generate_comprehensive_documentation(template_record: Dict, template_info: Dict, output_dir: str,
                                         template_name: str) -> str:
    """Generate comprehensive documentation with diagrams"""

    # Generate main documentation
    doc_generator = ActivityTemplateDocumentationGenerator(template_record, template_info)
    markdown_content = doc_generator.generate_comprehensive_documentation()

    # Save main documentation
    doc_filename = f"{template_name}.1.md"
    doc_path = os.path.join(output_dir, doc_filename)

    with open(doc_path, 'w', encoding='utf-8') as f:
        f.write(markdown_content)

    # Generate diagram instructions
    diagram_generator = ActivityTemplateDiagramGenerator(template_record, template_info)
    diagram_instructions = diagram_generator.generate_diagram_placeholder()

    # Save diagram instructions
    diagram_instructions_path = os.path.join(output_dir, f"{template_name}_DiagramInstructions.md")
    with open(diagram_instructions_path, 'w', encoding='utf-8') as f:
        f.write(diagram_instructions)

    print(f"Generated comprehensive documentation: {doc_filename}")
    print(f"Generated diagram instructions: {template_name}_DiagramInstructions.md")

    return doc_path