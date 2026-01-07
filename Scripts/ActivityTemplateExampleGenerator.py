import os
import json
from datetime import datetime
import uuid
import re


class ActivityTemplateExampleGenerator:
    """Generate Activity examples and maintain README catalog"""

    def __init__(self):
        self.schema_root = self.find_schema_root()
        self.readme_path = os.path.join(
            self.schema_root, "Examples", "WorkedExamples",
            "OsduStandardActivityExamples", "README.md"
        )

    def generate_example(self, template_json_path, namespace="osdu:wks"):
        """Generate Activity example and update README catalog"""

        print(f"📄 Template: {os.path.basename(template_json_path)}")

        # Load the ActivityTemplate
        with open(template_json_path, 'r', encoding='utf-8') as f:
            template = json.load(f)

        # Extract template information
        data = template.get('data', {})
        template_name = data.get('Name', 'Unknown')
        parameters = data.get('Parameters', [])

        # Extract domain info
        domain_l1, domain_l2 = self.extract_domain_info(
            data, template_json_path
        )

        print(f"📋 Domain: {domain_l1}.{domain_l2}")
        print(f"📋 Generating {len(parameters)} parameter examples...")

        # Build example Activity record
        activity = self.build_activity_record(
            template, template_name, domain_l1, domain_l2,
            parameters, namespace
        )

        # Determine output path with L1.L2 classification
        domain_folder = f"{domain_l1}.{domain_l2}"
        output_dir = os.path.join(
            self.schema_root, "Examples", "WorkedExamples",
            "OsduStandardActivityExamples", domain_folder
        )

        # Create folder if needed
        if not os.path.exists(output_dir):
            os.makedirs(output_dir, exist_ok=True)
            print(f"📁 Created new domain folder: {domain_folder}")
        else:
            print(f"📁 Using existing domain folder: {domain_folder}")

        # Write Activity example
        example_filename = f"{template_name}_Example.1.json"
        example_path = os.path.join(output_dir, example_filename)

        with open(example_path, 'w', encoding='utf-8') as f:
            json.dump(activity, f, indent=2, ensure_ascii=False)

        rel_path = os.path.relpath(example_path, self.schema_root)
        print(f"✅ Generated Activity example: {rel_path}")

        # Update README catalog
        print(f"\n📝 Updating README catalog...")
        self.update_readme_catalog(
            domain_l1, domain_l2, template_name, domain_folder
        )

        return example_path

    def extract_domain_info(self, data, template_json_path):
        """Extract domain L1 and L2 from various sources"""

        # Method 1: Domain object in data
        domain = data.get('Domain', {})
        if isinstance(domain, dict) and 'L1' in domain and 'L2' in domain:
            return domain['L1'], domain['L2']

        # Method 2: Separate Domain.L1 and Domain.L2 keys
        if 'Domain.L1' in data and 'Domain.L2' in data:
            return data['Domain.L1'], data['Domain.L2']

        # Method 3: Extract from file path
        path_parts = template_json_path.replace('\\', '/').split('/')
        for part in path_parts:
            if '.' in part and not part.endswith('.json'):
                domain_parts = part.split('.', 1)
                if len(domain_parts) == 2:
                    print(f"ℹ️  Extracted domain from path: {part}")
                    return domain_parts[0], domain_parts[1]

        print(f"⚠️  Could not determine domain, using: Unknown.Unknown")
        return 'Unknown', 'Unknown'

    def update_readme_catalog(self, domain_l1, domain_l2, template_name,
                              domain_folder):
        """Update README.md with new template entry"""

        if not os.path.exists(self.readme_path):
            print(f"⚠️  README not found, creating new one...")
            self.create_readme_template()

        # Read existing README
        with open(self.readme_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        # Convert domain_l2 for display
        display_l2 = domain_l2.replace('-', '/')

        # Build the catalog entry
        catalog = self.build_catalog_structure(lines)

        # Add or update entry
        self.add_or_update_catalog_entry(
            catalog, domain_l1, display_l2, template_name, domain_folder
        )

        # Write back
        new_content = self.rebuild_readme_from_catalog(lines, catalog)
        with open(self.readme_path, 'w', encoding='utf-8') as f:
            f.write(new_content)

        print(f"✅ Updated README catalog")

    def build_catalog_structure(self, lines):
        """Parse README and build catalog structure"""
        catalog = {}
        current_l1 = None
        current_l2 = None

        in_list_section = False

        for line in lines:
            # Find the list section
            if '## List of Available' in line:
                in_list_section = True
                continue

            if not in_list_section:
                continue

            # Stop at the end marker
            if line.strip() == '[Back to TOC]' or line.strip().startswith('---'):
                break

            # Parse L1 domain
            l1_match = re.match(r'^\d+\.\s+\*\*(.+?)\*\*', line)
            if l1_match:
                current_l1 = l1_match.group(1)
                if current_l1 not in catalog:
                    catalog[current_l1] = {}
                continue

            # Parse L2 subdomain
            l2_match = re.match(r'^\s+\d+\.\s+(.+?)\s*$', line)
            if l2_match and current_l1:
                current_l2 = l2_match.group(1).strip()
                if current_l2 not in catalog[current_l1]:
                    catalog[current_l1][current_l2] = []
                continue

            # Parse template entry (starts with -)
            if line.strip().startswith('-') and current_l1 and current_l2:
                # Extract template name AND domain folder from the line
                # Format: - [TemplateName.1.json](../../../OsduStandardRecords/ActivityTemplates/Domain.SubDomain/TemplateName.1.json)
                template_match = re.search(
                    r'\[(.+?)\.1\.json\]\(\.\.\/\.\.\/\.\.\/OsduStandardRecords\/ActivityTemplates\/(.+?)\/(.+?)\.1\.json\)',
                    line)
                if template_match:
                    template_name = template_match.group(1)
                    domain_folder = template_match.group(2)

                    # Check if template already exists in this subdomain
                    existing = [t for t in catalog[current_l1][current_l2] if t[0] == template_name]
                    if not existing:
                        catalog[current_l1][current_l2].append(
                            (template_name, domain_folder, domain_folder)
                        )

        return catalog

    def add_or_update_catalog_entry(self, catalog, domain_l1, display_l2,
                                    template_name, domain_folder):
        """Add or update a template entry in the catalog structure"""

        # Ensure L1 exists
        if domain_l1 not in catalog:
            catalog[domain_l1] = {}

        # Ensure L2 exists
        if display_l2 not in catalog[domain_l1]:
            catalog[domain_l1][display_l2] = []
            print(f"ℹ️  Created new subdomain: {display_l2}")

        # Check if template exists
        templates = catalog[domain_l1][display_l2]
        exists = any(t[0] == template_name for t in templates)

        if exists:
            print(f"ℹ️  Template already in catalog, updating...")
            # Remove old entry
            catalog[domain_l1][display_l2] = [
                t for t in templates if t[0] != template_name
            ]
        else:
            print(f"ℹ️  Adding new template to catalog...")

        # Add the entry
        catalog[domain_l1][display_l2].append(
            (template_name, domain_folder, domain_folder)
        )

    def rebuild_readme_from_catalog(self, original_lines, catalog):
        """Rebuild README content from catalog structure"""

        # Find where to insert the catalog
        header_lines = []
        footer_lines = []

        in_header = True
        in_footer = False

        for line in original_lines:
            if '## List of Available' in line:
                header_lines.append(line)
                header_lines.append('\n')
                in_header = False
                continue

            if in_header:
                header_lines.append(line)
            elif '[Back to TOC]' in line or (line.strip().startswith('---') and not in_header):
                in_footer = True
                footer_lines.append(line)
            elif in_footer:
                footer_lines.append(line)

        # Build catalog section
        catalog_lines = []
        l1_num = 1

        # Sort L1 domains alphabetically
        for l1_domain in sorted(catalog.keys()):
            catalog_lines.append(f"{l1_num}. **{l1_domain}**\n")
            l2_num = 1

            # Sort L2 subdomains alphabetically (case-insensitive)
            for l2_subdomain in sorted(catalog[l1_domain].keys(), key=str.lower):
                catalog_lines.append(f"    {l2_num}. {l2_subdomain}  \n")

                # Sort templates alphabetically within each subdomain
                sorted_templates = sorted(
                    catalog[l1_domain][l2_subdomain],
                    key=lambda x: x[0].lower()  # Sort by template name, case-insensitive
                )

                # Add all templates for this subdomain
                for template_name, domain_folder, _ in sorted_templates:
                    template_path = (
                        f"../../../OsduStandardRecords/ActivityTemplates/"
                        f"{domain_folder}/{template_name}.1.json"
                    )
                    example_path = (
                        f"{domain_folder}/{template_name}_Example.1.json"
                    )
                    catalog_lines.append(
                        f"       - [{template_name}.1.json]({template_path})  \n"
                    )
                    catalog_lines.append(
                        f"         Link to Activity Template **WorkedExample** → "
                        f"[{template_name}_Example.1.json]({example_path})  \n"
                    )

                l2_num += 1
            l1_num += 1

        # Combine all parts
        return ''.join(header_lines + catalog_lines + footer_lines)

    def create_readme_template(self):
        """Create initial README if it doesn't exist"""

        template = """<a name="TOC"></a>

[[_TOC_]]

# OSDU Standard Records - Activity Template Worked Examples

The OSDU Forum has developed standardised Activity Templates for common industry workflows and processes within the OSDU Data Platform. These templates are stored in the [OsduStandardRecords/ActivityTemplates](../../../OsduStandardRecords/ActivityTemplates) folder, organised by the OSDU Domain classification using the `<Level 1>`**.**`<Level 2>` hierarchy as outlined [here](../../../E-R/Domains.md). 

Accompanying **WorkedExample** records for these Activity Templates can be found in this folder, following the same OSDU Domain classification. Below is a summary list of currently available Activity Templates and their accompanying WorkedExamples.

---

## List of Available Activity Templates by Domain

[Back to TOC](#TOC)

---
"""
        os.makedirs(os.path.dirname(self.readme_path), exist_ok=True)
        with open(self.readme_path, 'w', encoding='utf-8') as f:
            f.write(template)

    def build_activity_record(self, template, template_name, domain_l1,
                              domain_l2, parameters, namespace):
        """Build complete Activity record"""

        if 'id' in template:
            template_id = template['id']
        else:
            template_id = (
                f"{{{{NAMESPACE}}}}:master-data--ActivityTemplate:"
                f"{domain_l2}--{template_name}.1"
            )

        activity = {
            "id": (
                f"{{{{NAMESPACE}}}}:work-product-component--Activity:"
                f"{template_name}Example-{str(uuid.uuid4())}:"
            ),
            "kind": f"{namespace}:work-product-component--Activity:1.1.0",
            "version": 1,
            "acl": {
                "viewers": [
                    f"data.default.viewers@{{{{PARTITION}}}}.dataservices.energy"
                ],
                "owners": [
                    f"data.default.owners@{{{{PARTITION}}}}.dataservices.energy"
                ]
            },
            "legal": {
                "legaltags": [f"{{{{PARTITION}}}}-public-domain-data-{{{{RANDOM}}}}"],
                "otherRelevantDataCountries": ["US"],
                "status": "compliant"
            },
            "data": {
                "ActivityTemplateID": template_id,
                "Name": f"{template_name} Activity Example",
                "ActivityStart": datetime.now().isoformat() + "Z",
                "ActivityEnd": datetime.now().isoformat() + "Z",
                "Parameters": self.generate_parameters(parameters, namespace),
                "ExtensionProperties": {}
            }
        }

        return activity

    def generate_parameters(self, template_parameters, namespace):
        """Generate example parameter values"""

        activity_parameters = []

        for param in template_parameters:
            title = param.get('Title', 'Unknown')
            param_kind = param.get('AllowedParameterKind', '')
            is_input = param.get('IsInput', False)
            is_output = param.get('IsOutput', False)
            max_occurs = param.get('MaxOccurs', 1)

            num_values = 1
            if max_occurs == -1:
                num_values = 2
            elif max_occurs > 1:
                num_values = min(max_occurs, 2)

            if ':ParameterKind:' in param_kind:
                kind_type = param_kind.split(':ParameterKind:')[-1].rstrip(':')
            else:
                kind_type = 'String'

            parameter_values = []
            for i in range(num_values):
                value = self.generate_parameter_value(param, kind_type, i, namespace)
                parameter_values.append({"index": i, "value": value})

            activity_param = {
                "Title": title,
                "ParameterKindID": param_kind,
                "ParameterRoleID": self.get_parameter_role(is_input, is_output, namespace),
                "ParameterValue": parameter_values
            }

            activity_parameters.append(activity_param)

        return activity_parameters

    def generate_parameter_value(self, param, kind_type, index, namespace):
        """Generate dummy value"""

        title = param.get('Title', 'Parameter')
        default_value = param.get('DefaultValue')

        if default_value:
            if 'StringParameter' in default_value:
                return default_value['StringParameter']
            elif 'DataQuantityParameter' in default_value:
                return default_value['DataQuantityParameter']
            elif 'IntegerQuantityParameter' in default_value:
                return default_value['IntegerQuantityParameter']
            elif 'BooleanParameter' in default_value:
                return default_value['BooleanParameter']
            elif 'DataObjectParameter' in default_value:
                return default_value['DataObjectParameter']

        if kind_type == 'DataObject':
            content_types = param.get('DataObjectContentType', ['work-product-component--Unknown'])
            content_type = content_types[0] if content_types else 'work-product-component--Unknown'
            entity_type = content_type.split('--')[-1].rstrip(':')
            return f"{{{{NAMESPACE}}}}:{content_type}:{entity_type}Example{index + 1}-{str(uuid.uuid4())}:"
        elif kind_type == 'String':
            return f"Example{title.replace(' ', '')}Value{index + 1}"
        elif kind_type == 'Double':
            return 100.5 + index * 10.0
        elif kind_type == 'Integer':
            return 100 + index * 10
        elif kind_type == 'Boolean':
            return index % 2 == 0
        elif kind_type == 'TimeIndex':
            return f"2024-{1 + index:02d}-15T10:30:00.000Z"
        else:
            return f"ExampleValue{index + 1}"

    @staticmethod
    def get_parameter_role(is_input, is_output, namespace):
        """Determine parameter role"""
        if is_input and is_output:
            role = "InputOutput"
        elif is_input:
            role = "Input"
        elif is_output:
            role = "Output"
        else:
            role = "Input"
        return f"{namespace}:reference-data--ParameterRole:{role}:"

    @staticmethod
    def find_schema_root():
        """Find schema root directory"""
        current = os.getcwd()
        while current != os.path.dirname(current):
            if os.path.exists(os.path.join(current, "Scripts")):
                return current
            current = os.path.dirname(current)
        return os.getcwd()


if __name__ == "__main__":
    import sys

    generator = ActivityTemplateExampleGenerator()

    if len(sys.argv) > 1:
        template_path = sys.argv[1]
        namespace = sys.argv[2] if len(sys.argv) > 2 else "osdu:wks"

        if os.path.exists(template_path):
            generator.generate_example(template_path, namespace)
        else:
            print(f"Error: File not found: {template_path}")
    else:
        print("Usage: python ActivityTemplateExampleGenerator.py <template_json_path> [namespace]")