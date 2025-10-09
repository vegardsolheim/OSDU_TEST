import os
import json
import argparse
import subprocess
import sys
from typing import Dict, List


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
class ActivityTemplateDiagramGenerator:
    """Standalone diagram generator for ActivityTemplate workflows"""

    def __init__(self, arguments=None):
        if arguments is None:
            arguments = self._parse_arguments()

        self.arguments = arguments
        self.template_json_path = arguments.template_json_path
        self.output_dir = arguments.output_dir
        self.format = arguments.format
        self.auto_generate = arguments.auto_generate

        # Load template and generate diagram
        self._load_template()
        self._generate_diagram()

    def _parse_arguments(self):
        """Parse command line arguments"""
        parser = argparse.ArgumentParser(
            description="Generate workflow diagrams for ActivityTemplate records")

        parser.add_argument('-template_json_path', type=str, required=True,
                            help='Path to the ActivityTemplate JSON record')
        parser.add_argument('-output_dir', type=str,
                            help='Output directory for diagram files (optional - uses OSDU structure)')
        parser.add_argument('-format', type=str, choices=['mermaid', 'png', 'svg', 'pdf'],
                            default='mermaid',
                            help='Output format (default: mermaid)')
        parser.add_argument('-auto_generate', action='store_true', default=False,
                            help='Automatically generate PNG from Mermaid (requires mmdc)')

        return parser.parse_args()

    def _load_template(self):
        """Load the ActivityTemplate JSON"""
        if not os.path.exists(self.template_json_path):
            Logger.error_abort(f"Template file not found: {self.template_json_path}")

        with open(self.template_json_path, 'r', encoding='utf-8') as f:
            self.template = json.load(f)

        # Extract template information
        self.template_name = self.template['data']['Name']

        # Try to extract domain information from ID
        template_id = self.template.get('id', '')
        if 'ActivityTemplate:' in template_id:
            # Extract domain from ID pattern like "namespace:master-data--ActivityTemplate:Domain.L1.Domain.L2--TemplateName.1"
            parts = template_id.split('ActivityTemplate:')[-1].split('--')
            if len(parts) >= 2:
                domain_part = parts[0]
                if '.' in domain_part:
                    domain_parts = domain_part.split('.')
                    self.domain_l1 = domain_parts[0]
                    self.domain_l2 = domain_parts[1] if len(domain_parts) > 1 else "Unknown"
                else:
                    self.domain_l1 = domain_part
                    self.domain_l2 = "Unknown"
            else:
                self.domain_l1 = "Unknown"
                self.domain_l2 = "Unknown"
        else:
            self.domain_l1 = "Unknown"
            self.domain_l2 = "Unknown"

        self.parameters = self.template.get('data', {}).get('Parameters', [])
        self.input_params = [p for p in self.parameters if p.get("IsInput", False)]
        self.output_params = [p for p in self.parameters if p.get("IsOutput", False)]

        print(f"Loaded template: {self.template_name}")
        print(f"Domain: {self.domain_l1}.{self.domain_l2}")
        print(f"Parameters: {len(self.input_params)} inputs, {len(self.output_params)} outputs")

    def _generate_diagram(self):
        """Generate Mermaid diagram for ActivityTemplate workflow"""

        # Separate input and output parameters
        self.input_params = []
        self.output_params = []

        for param in self.parameters:
            if param.get('IsInput', False):
                self.input_params.append(param)
            if param.get('IsOutput', False):
                self.output_params.append(param)

        # Generate Mermaid code
        mermaid_code = self._generate_mermaid_code()

        # Determine output directory
        if self.output_dir:
            diagram_dir = self.output_dir
        else:
            # Extract domain from template ID or use default
            schema_root = self.find_schema_root()

            # Try to get domain from data
            domain = self.template.get('data', {}).get('Domain', {})
            domain_l1 = domain.get('L1', self.domain_l1 if hasattr(self, 'domain_l1') else 'Unknown')
            domain_l2 = domain.get('L2', self.domain_l2 if hasattr(self, 'domain_l2') else 'Unknown')

            domain_path = f"{domain_l1}.{domain_l2}"

            # NEW: Save in _diagrams folder under domain
            # OsduStandardRecords/ActivityTemplates/_diagrams/<Domain>/
            diagram_dir = os.path.join(
                schema_root,
                "OsduStandardRecords",
                "ActivityTemplates",
                "_diagrams",
                domain_path
            )

        # Create directory if it doesn't exist
        os.makedirs(diagram_dir, exist_ok=True)

        # Determine output filename
        output_filename = f"{self.template_name}.{self.format}"
        if self.format == 'mermaid':
            output_filename = f"{self.template_name}.mmd"

        output_path = os.path.join(diagram_dir, output_filename)

        # Save Mermaid code
        if self.format == 'mermaid':
            mermaid_path = output_path
            with open(mermaid_path, 'w', encoding='utf-8') as f:
                f.write(mermaid_code)

            print(f"\n✅ Mermaid diagram generated:")
            print(f"   📁 {mermaid_path}")
            print(f"\n💡 To visualize:")
            print(f"   • Open https://mermaid.live/")
            print(f"   • Copy/paste the content from {mermaid_path}")

            return mermaid_path

        # For PNG/SVG/PDF - need Mermaid CLI
        elif self.format in ['png', 'svg', 'pdf']:
            # First save as .mmd
            mermaid_path = os.path.join(diagram_dir, f"{self.template_name}.mmd")
            with open(mermaid_path, 'w', encoding='utf-8') as f:
                f.write(mermaid_code)

            if self.auto_generate:
                # Try to generate with mmdc
                if self._check_mermaid_cli():
                    self._generate_with_cli(mermaid_path, output_path)
                else:
                    print(f"\n⚠️  Mermaid CLI not installed")
                    self._print_manual_instructions(mermaid_path, output_path)
            else:
                print(f"\n✅ Mermaid source generated: {mermaid_path}")
                self._print_manual_instructions(mermaid_path, output_path)

            return mermaid_path

    def _generate_mermaid_code(self) -> str:
        """Generate Mermaid flowchart code"""

        lines = [
            "graph TD",
            "    %% Input Parameters"
        ]

        # Add input nodes
        for i, param in enumerate(self.input_params):
            node_id = f"IN{i + 1}"
            param_name = param.get("Title", "Input")
            param_kind = self._extract_param_kind(param.get("AllowedParameterKind", ""))

            # Clean parameter name for display
            clean_name = param_name.replace(" ", "<br/>") if len(param_name) > 15 else param_name

            # Choose shape and style based on parameter type
            if param_kind == "DataObject":
                # Use string concatenation to avoid f-string quoting issues in Python 3.6
                shape = node_id + '[(\"' + clean_name + '<br/>(' + param_kind + ')\")]'
                style = "fill:#e1f5fe,stroke:#01579b,stroke-width:2px"
            elif param_kind in ["Double", "Integer"]:
                shape = f'{node_id}["{clean_name}<br/>({param_kind})"]'
                style = "fill:#f3e5f5,stroke:#4a148c,stroke-width:2px"
            elif param_kind == "String":
                shape = f'{node_id}["{clean_name}<br/>({param_kind})"]'
                style = "fill:#e8f5e8,stroke:#2e7d32,stroke-width:2px"
            elif param_kind == "Boolean":
                # Use string concatenation to avoid f-string issues in Python 3.6
                shape = node_id + '{{"' + clean_name + '<br/>(' + param_kind + ')"}}'
                style = "fill:#fff3e0,stroke:#ef6c00,stroke-width:2px"
            else:
                shape = f'{node_id}["{clean_name}<br/>({param_kind})"]'
                style = "fill:#fafafa,stroke:#424242,stroke-width:2px"

            lines.append(f"    {shape}")
            lines.append(f"    style {node_id} {style}")

        # Add the central activity template
        activity_node = "ACTIVITY"
        clean_template_name = self.template_name.replace("-", " ")
        # Use string concatenation to avoid f-string quoting issues in Python 3.6
        activity_shape = activity_node + '{{"' + clean_template_name + '<br/>Activity Template"}}'
        lines.extend([
            "",
            "    %% Activity Template",
            "    " + activity_shape,
            f"    style {activity_node} fill:#fff3e0,stroke:#e65100,stroke-width:4px,color:#000"
        ])

        # Add output nodes
        lines.extend([
            "",
            "    %% Output Parameters"
        ])

        for i, param in enumerate(self.output_params):
            node_id = f"OUT{i + 1}"
            param_name = param.get("Title", "Output")
            param_kind = self._extract_param_kind(param.get("AllowedParameterKind", ""))

            clean_name = param_name.replace(" ", "<br/>") if len(param_name) > 15 else param_name

            if param_kind == "DataObject":
                # Use string concatenation to avoid f-string quoting issues in Python 3.6
                shape = node_id + '[(\"' + clean_name + '<br/>(' + param_kind + ')\")]'
                style = "fill:#e8f5e8,stroke:#1b5e20,stroke-width:2px"
            elif param_kind in ["Double", "Integer"]:
                shape = f'{node_id}["{clean_name}<br/>({param_kind})"]'
                style = "fill:#fff8e1,stroke:#e65100,stroke-width:2px"
            elif param_kind == "String":
                shape = f'{node_id}["{clean_name}<br/>({param_kind})"]'
                style = "fill:#f1f8e9,stroke:#33691e,stroke-width:2px"
            else:
                shape = f'{node_id}["{clean_name}<br/>({param_kind})"]'
                style = "fill:#fafafa,stroke:#424242,stroke-width:2px"

            lines.append(f"    {shape}")
            lines.append(f"    style {node_id} {style}")

        # Add connections
        lines.extend([
            "",
            "    %% Flow Connections"
        ])

        # Input to activity
        for i in range(len(self.input_params)):
            lines.append(f"    IN{i + 1} --> {activity_node}")

        # Activity to output
        for i in range(len(self.output_params)):
            lines.append(f"    {activity_node} --> OUT{i + 1}")

        # Add click events for interactive diagrams
        lines.extend([
            "",
            "    %% Interactive Elements",
            f'    click {activity_node} "#activity-template-usage" "Go to Activity Template Usage"',
        ])

        return "\n".join(lines)

    def _convert_to_format(self, mermaid_path: str, output_dir: str):
        """Convert Mermaid diagram to other formats"""

        output_filename = f"{self.template_name}.1.{self.format if self.format != 'mermaid' else 'png'}"
        output_path = os.path.join(output_dir, output_filename)

        # Try to use Mermaid CLI
        if self._check_mermaid_cli():
            try:
                cmd = [
                    'mmdc',
                    '-i', mermaid_path,
                    '-o', output_path,
                    '-w', '1200',  # width
                    '-H', '800',  # height
                    '--configFile', self._create_mermaid_config(output_dir)
                ]

                result = subprocess.run(cmd, capture_output=True, text=True)

                if result.returncode == 0:
                    print(f"Generated {self.format.upper()} diagram: {output_path}")
                else:
                    print(f"Error generating {self.format.upper()}: {result.stderr}")
                    self._provide_manual_instructions(mermaid_path, output_path)

            except Exception as e:
                print(f"Error running Mermaid CLI: {e}")
                self._provide_manual_instructions(mermaid_path, output_path)
        else:
            self._provide_manual_instructions(mermaid_path, output_path)

    def _check_mermaid_cli(self) -> bool:
        """Check if Mermaid CLI is available"""
        try:
            result = subprocess.run(['mmdc', '--version'], capture_output=True, text=True)
            return result.returncode == 0
        except:
            return False

    def _create_mermaid_config(self, output_dir: str) -> str:
        """Create Mermaid configuration file"""
        config = {
            "theme": "default",
            "themeVariables": {
                "fontFamily": "Arial, sans-serif",
                "fontSize": "12px",
                "primaryColor": "#fff3e0",
                "primaryTextColor": "#000",
                "primaryBorderColor": "#e65100",
                "lineColor": "#424242"
            },
            "flowchart": {
                "useMaxWidth": True,
                "htmlLabels": True
            }
        }

        config_path = os.path.join(output_dir, "mermaid-config.json")
        with open(config_path, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2)

        return config_path

    def _provide_manual_instructions(self, mermaid_path: str, output_path: str):
        """Provide manual diagram generation instructions"""
        print(f"\nMermaid CLI not available. To generate the diagram manually:")
        print(f"1. Open Mermaid Live Editor: https://mermaid.live/")
        print(f"2. Copy the content from: {mermaid_path}")
        print(f"3. Paste it into the editor")
        print(f"4. Export as PNG/SVG and save to: {output_path}")
        print(f"\nAlternatively, install Mermaid CLI:")
        print(f"  npm install -g @mermaid-js/mermaid-cli")

    def _extract_param_kind(self, param_kind_id: str) -> str:
        """Extract parameter kind name from full ID"""
        if not param_kind_id:
            return "String"
        parts = param_kind_id.split(":")
        if len(parts) >= 3:
            return parts[-2]
        return param_kind_id

    def find_schema_root(self):
        """Find schema root directory"""
        current = os.getcwd()
        while current != os.path.dirname(current):
            if os.path.exists(os.path.join(current, "Scripts")):
                return current
            current = os.path.dirname(current)
        return os.getcwd()

def main():
    """Main entry point with usage examples"""
    if len(sys.argv) == 1:
        print("""
ActivityTemplate Diagram Generator

Usage examples:

1. Generate Mermaid diagram:
   python ActivityTemplateDiagramGenerator.py \\
       -template_json_path "path/to/template.json"

2. Generate PNG diagram (requires Mermaid CLI):
   python ActivityTemplateDiagramGenerator.py \\
       -template_json_path "path/to/template.json" \\
       -format png \\
       -auto_generate

3. Custom output directory:
   python ActivityTemplateDiagramGenerator.py \\
       -template_json_path "path/to/template.json" \\
       -output_dir "custom/output/path" \\
       -format svg

Installation of Mermaid CLI (for automatic PNG/SVG generation):
   npm install -g @mermaid-js/mermaid-cli

Supported formats: mermaid, png, svg, pdf
        """)
        sys.exit(0)

    ActivityTemplateDiagramGenerator()


if __name__ == '__main__':
    main()