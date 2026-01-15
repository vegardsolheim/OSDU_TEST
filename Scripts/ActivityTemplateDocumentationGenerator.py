import os
import json
from datetime import datetime
from typing import Dict, List, Tuple


class ActivityTemplateDocumentationGenerator:
    """
    Generate markdown documentation for ActivityTemplates with two types:
    1. Type 1: Template documentation (sits with JSON in OsduStandardRecords/ActivityTemplates/)
    2. Type 2: WorkedExamples index (Examples/WorkedExamples/OsduStandardActivityExamples/README.md)
    """

    def __init__(self, schema_root=None):
        self.schema_root = schema_root or self.find_schema_root()

    def generate_all_documentation(self, template_json_path: str, example_json_path: str = None, state='Pending') -> \
            Dict[str, str]:
        """
        Generate both types of documentation for an ActivityTemplate

        Args:
            template_json_path: Path to ActivityTemplate JSON
            example_json_path: Optional path to example Activity record
            state: Template state from workbook (Accepted, Pending, Rejected, Deferred)

        Returns:
            Dictionary with paths to generated documentation files
        """
        results = {}

        # Load template data
        with open(template_json_path, 'r', encoding='utf-8') as f:
            template_data = json.load(f)

        # Generate Type 1: Template documentation
        template_doc_path = self.generate_template_documentation(
            template_data, template_json_path, state
        )
        results['template_documentation'] = template_doc_path

        # Generate Type 2: Update WorkedExamples README
        if example_json_path and os.path.exists(example_json_path):
            readme_path = self.update_worked_examples_readme(
                template_json_path, example_json_path, template_data
            )
            results['worked_examples_readme'] = readme_path

        return results

    def generate_template_documentation(self, template_data: dict, json_path: str, state='Pending') -> str:
        """
        Generate Type 1 documentation: ActivityTemplate documentation (sits with JSON)

        Args:
            template_data: The ActivityTemplate JSON data (already loaded)
            json_path: Path to the JSON file (for output path)
            state: Template state from Excel workbook

        Returns:
            Path to generated markdown file
        """
        print(f"📄 Generating template documentation for: {os.path.basename(json_path)}")

        # Extract template info
        data = template_data.get('data', {})
        template_name = data.get('Name', 'Unknown Template')
        description = data.get('Description', '')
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

        # Build complete documentation
        doc = self._build_template_documentation(
            template_name, description, record_id,
            domain_l1, domain_l2, file_basename,
            input_params, output_params,
            template_kind, template_version, state
        )

        # Save documentation in same folder as JSON
        json_dir = os.path.dirname(json_path)
        doc_path = os.path.join(json_dir, f"{file_basename}.md")

        # Check if file exists and content is unchanged
        if os.path.exists(doc_path):
            with open(doc_path, 'r', encoding='utf-8') as f:
                existing_content = f.read()

            if existing_content == doc:
                print(f"⏭️  Skipped template documentation (unchanged): {os.path.basename(doc_path)}")
                return doc_path

        # Write markdown file (only if new or changed)
        with open(doc_path, 'w', encoding='utf-8') as f:
            f.write(doc)

        print(f"✅ Generated template documentation: {os.path.basename(doc_path)}")
        return doc_path

    def update_worked_examples_readme(self, template_json_path: str, example_json_path: str,
                                      template_data: dict) -> str:
        """
        Generate/Update Type 2 documentation: WorkedExamples index README

        Args:
            template_json_path: Path to ActivityTemplate JSON
            example_json_path: Path to example Activity record JSON
            template_data: Loaded template data

        Returns:
            Path to updated README.md
        """
        print(f"📝 Updating WorkedExamples README...")

        # Extract info
        data = template_data.get('data', {})
        template_name = data.get('Name', 'Unknown Template')
        record_id = template_data.get('id', '')
        domain_l1, domain_l2 = self._extract_domain_from_id(record_id)
        file_basename = os.path.basename(template_json_path).replace('.json', '')
        example_basename = os.path.basename(example_json_path)

        # Paths for links (relative to Examples/WorkedExamples/OsduStandardActivityExamples/)
        template_rel_path = f"../../../OsduStandardRecords/ActivityTemplates/{domain_l1}.{domain_l2}/{file_basename}.json"
        example_rel_path = f"{domain_l1}.{domain_l2}/{example_basename}"

        # Get or create README
        readme_dir = os.path.join(self.schema_root, 'Examples', 'WorkedExamples', 'OsduStandardActivityExamples')
        readme_path = os.path.join(readme_dir, 'README.md')

        # Ensure directory exists
        os.makedirs(readme_dir, exist_ok=True)

        # Load existing README or create new
        if os.path.exists(readme_path):
            with open(readme_path, 'r', encoding='utf-8') as f:
                existing_content = f.read()
        else:
            existing_content = self._create_initial_readme()

        # Update README with new entry
        updated_content = self._insert_or_update_template_entry(
            existing_content, domain_l1, domain_l2, template_name,
            template_rel_path, example_rel_path, file_basename, example_basename
        )

        # Check if content is unchanged
        if existing_content == updated_content:
            print(f"⏭️  Skipped WorkedExamples README (unchanged): {os.path.basename(readme_path)}")
            return readme_path

        # Write updated README (only if changed)
        with open(readme_path, 'w', encoding='utf-8') as f:
            f.write(updated_content)

        print(f"✅ Updated WorkedExamples README: {os.path.basename(readme_path)}")
        return readme_path

    def _extract_domain_from_id(self, record_id: str) -> Tuple[str, str]:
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

    def _build_template_documentation(self, template_name: str, description: str, record_id: str,
                                      domain_l1: str, domain_l2: str, file_basename: str,
                                      input_params: List[dict], output_params: List[dict],
                                      template_kind: str, template_version: int, state: str) -> str:
        """Build complete Type 1 markdown documentation"""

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
            doc += self._build_parameter_table(input_params)
            doc += "\n[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)\n\n\n---\n\n"

        # Add output parameters
        if output_params:
            doc += "## 2. Table of Output Parameters\n\n"
            doc += self._build_parameter_table(output_params)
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

    def _build_parameter_table(self, parameters: List[dict]) -> str:
        """Build parameter table matching OSDU format exactly"""

        # Full OSDU table header
        table = """| Parameter Name                  | Parameter Kind | Description                                                                                                        | Default Value | Data Object Content Type              | Unit Quantity | PWLS Property Name | Minimum Occurrence [Required] | Maximum Occurrence |
|---------------------------------|----------------|--------------------------------------------------------------------------------------------------------------------|---------------|---------------------------------------|---------------|--------------------|-------------------------------|--------------------|
"""

        for param in parameters:
            # Extract values
            title = param.get('Title', 'Unknown')

            # Get Parameter Kind
            param_kind_full = param.get('AllowedParameterKind', '')
            param_kind = 'Unknown'
            if param_kind_full and 'ParameterKind:' in param_kind_full:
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

            # Unit Quantity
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

            # Build row with proper padding
            title_padded = f"{title:<31}"

            table += f"| `{title_padded}` | {param_kind:<14} | {description:<114} | {default_value:<13} | {content_type_str:<37} | {unit_quantity:<13} | {property_name:<18} | {min_occurs:<29} | {max_occurs_str:<18} |\n"

        return table

    def _format_default_value(self, default_value: dict) -> str:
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
            param_value = default_value['DataObjectParameter']
            if ':' in param_value:
                param_value = param_value.split(':')[-2]
            return f"`{param_value}`"

        return ""

    def _build_usage_section(self, domain_l1: str, domain_l2: str) -> str:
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

    def _create_initial_readme(self) -> str:
        """Create initial WorkedExamples README structure"""
        return """<a name="TOC"></a>

[[_TOC_]]

# OSDU Standard Records - Activity Template Worked Examples

The OSDU Forum has developed standardised Activity Templates for common industry workflows and processes within the OSDU Data Platform. These templates are stored in the [OsduStandardRecords/ActivityTemplates](../../../OsduStandardRecords/ActivityTemplates) folder, organised by the OSDU Domain classification using the `<Level 1>`**.**`<Level 2>` hierarchy as outlined [here](../../../E-R/Domains.md). 

Accompanying **WorkedExample** records for these Activity Templates can be found in this folder, following the same OSDU Domain classification. Below is a summary list of currently available Activity Templates and their accompanying WorkedExamples.

---

## List of Available Activity Templates by Domain

[Back to TOC](#TOC)

---"""

    def _insert_or_update_template_entry(self, existing_content: str, domain_l1: str, domain_l2: str,
                                         template_name: str, template_rel_path: str, example_rel_path: str,
                                         file_basename: str, example_basename: str) -> str:
        """Insert or update a template entry in the WorkedExamples README"""

        # Create the entry
        entry = f"""   - [{file_basename}.json]({template_rel_path})  
     Link to Activity Template **WorkedExample** → [{example_basename}]({example_rel_path})  """

        # Find or create domain section
        domain_header = f"1. **{domain_l1}**"
        subdomain_header = f"   1. {domain_l2}  "

        lines = existing_content.split('\n')
        result_lines = []
        in_domain = False
        in_subdomain = False
        entry_added = False

        i = 0
        while i < len(lines):
            line = lines[i]

            # Check if we're entering our target domain
            if line.strip().startswith(domain_header):
                in_domain = True
                result_lines.append(line)
                i += 1
                continue

            # Check if we're in our subdomain
            if in_domain and line.strip().startswith(subdomain_header):
                in_subdomain = True
                result_lines.append(line)
                # Add our entry after subdomain header
                result_lines.append(entry)
                entry_added = True
                i += 1
                continue

            # If we hit a new domain/subdomain and haven't added entry, we need to create our section
            if in_domain and not entry_added and (
                    line.strip().startswith('1. **') or line.strip().startswith('[Back to TOC]')):
                # We need to add our subdomain if not found
                if not in_subdomain:
                    result_lines.append(subdomain_header)
                    result_lines.append(entry)
                    entry_added = True
                in_domain = False
                in_subdomain = False

            result_lines.append(line)
            i += 1

        # If we never added the entry, add domain section at the end
        if not entry_added:
            # Find where to insert (before the final "---")
            insert_idx = len(result_lines) - 1
            while insert_idx > 0 and not result_lines[insert_idx].strip():
                insert_idx -= 1
            if result_lines[insert_idx].strip() == '---':
                insert_idx -= 1

            result_lines.insert(insert_idx + 1, domain_header)
            result_lines.insert(insert_idx + 2, subdomain_header)
            result_lines.insert(insert_idx + 3, entry)

        return '\n'.join(result_lines)

    def find_schema_root(self) -> str:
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
        state = sys.argv[2] if len(sys.argv) > 2 else 'Pending'
        example_path = sys.argv[3] if len(sys.argv) > 3 else None

        if os.path.exists(json_path) and json_path.endswith('.json'):
            results = generator.generate_all_documentation(json_path, example_path, state)
            print(f"\n✅ Documentation generated:")
            for doc_type, path in results.items():
                print(f"  - {doc_type}: {path}")
        else:
            print(
                f"Usage: python ActivityTemplateDocumentationGenerator.py <template_json_path> [state] [example_json_path]")
            print(f"Error: File not found or not a JSON file: {json_path}")
    else:
        print(
            "Usage: python ActivityTemplateDocumentationGenerator.py <template_json_path> [state] [example_json_path]")