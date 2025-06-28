#!/usr/bin/env python3
"""
ActivityTemplate Workflow - Main Wrapper Script

This script provides a unified interface for all ActivityTemplate workflow operations.
Place this in your main schema directory (same level as Scripts folder).

Usage:
    python ActivityTemplateWorkflow.py create --help
    python ActivityTemplateWorkflow.py parse --help
    python ActivityTemplateWorkflow.py validate --help
    python ActivityTemplateWorkflow.py diagram --help
    python ActivityTemplateWorkflow.py full --help
"""

import os
import sys
import argparse
from pathlib import Path

# Add Scripts directory to Python path
SCRIPT_DIR = Path(__file__).parent
SCRIPTS_DIR = SCRIPT_DIR / "Scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

from Scripts.Logger import Logger


class ActivityTemplateWorkflow:
    """Main wrapper for ActivityTemplate workflow operations"""

    def __init__(self):
        self.scripts_dir = SCRIPTS_DIR
        self.ensure_scripts_exist()

    def ensure_scripts_exist(self):
        """Ensure all required scripts exist"""
        required_scripts = [
            'ActivityTemplateProposalGenerator.py',
            'ActivityTemplateParser.py',
            'ActivityTemplateValidator.py',
            'ActivityTemplateDiagramGenerator.py'
        ]

        missing_scripts = []
        for script in required_scripts:
            script_path = self.scripts_dir / script
            if not script_path.exists():
                missing_scripts.append(script)

        if missing_scripts:
            print(f"Error: Missing required scripts in {self.scripts_dir}:")
            for script in missing_scripts:
                print(f"  - {script}")
            sys.exit(1)

    def run_script(self, script_name: str, args: list) -> int:
        """Run a script with given arguments and proper Python path"""
        script_path = self.scripts_dir / script_name

        # Set up environment to ensure Scripts can be imported
        env = os.environ.copy()
        current_pythonpath = env.get('PYTHONPATH', '')
        schema_root = str(SCRIPT_DIR)

        if current_pythonpath:
            env['PYTHONPATH'] = f"{schema_root}{os.pathsep}{current_pythonpath}"
        else:
            env['PYTHONPATH'] = schema_root

        cmd = [sys.executable, str(script_path)] + args

        try:
            # Run from schema root with proper PYTHONPATH
            result = subprocess.run(cmd, cwd=schema_root, env=env)
            return result.returncode
        except Exception as e:
            print(f"Error running {script_name}: {e}")
            return 1

    def create_proposal(self, args):
        """Create ActivityTemplate proposal workbook"""
        try:
            # Import and run directly instead of subprocess
            from Scripts.ActivityTemplateProposalGenerator import ActivityTemplateProposalGenerator

            # Create arguments namespace
            generator_args = argparse.Namespace()
            generator_args.template_name = args.template_name
            generator_args.domain_l1 = args.domain_l1
            generator_args.domain_l2 = args.domain_l2
            generator_args.description = args.description
            generator_args.namespace = getattr(args, 'namespace', 'osdu:wks')
            generator_args.source = getattr(args, 'source', 'OSDU Forum')
            generator_args.version_reason = getattr(args, 'version_reason', None)
            generator_args.overwrite = getattr(args, 'overwrite', False)

            # Run the generator
            ActivityTemplateProposalGenerator(generator_args)
            return 0

        except Exception as e:
            print(f"Error creating proposal: {e}")
            import traceback
            traceback.print_exc()
            return 1

    def parse_proposal(self, args):
        """Parse ActivityTemplate proposal workbook"""
        try:
            # Import and run directly instead of subprocess
            from Scripts.ActivityTemplateParser import ActivityTemplateParser

            # Create arguments namespace
            parser_args = argparse.Namespace()
            parser_args.workbook_path = args.workbook_path
            parser_args.namespace_placeholder = getattr(args, 'namespace_placeholder', '{{NAMESPACE}}')

            # Run the parser
            ActivityTemplateParser(parser_args)
            return 0

        except Exception as e:
            print(f"Error parsing proposal: {e}")
            import traceback
            traceback.print_exc()
            return 1

    def validate_record(self, args):
        """Validate ActivityTemplate record"""
        try:
            # Import and run directly instead of subprocess
            from Scripts.ActivityTemplateValidator import validate_activity_template_file

            # Run validation
            is_valid = validate_activity_template_file(args.json_path)
            return 0 if is_valid else 1

        except Exception as e:
            print(f"Error validating record: {e}")
            import traceback
            traceback.print_exc()
            return 1

    def generate_diagram(self, args):
        """Generate workflow diagram"""
        try:
            # Import and run directly instead of subprocess
            from Scripts.ActivityTemplateDiagramGenerator import ActivityTemplateDiagramGenerator

            # Create arguments namespace
            diagram_args = argparse.Namespace()
            diagram_args.template_json_path = args.template_json_path
            diagram_args.output_dir = getattr(args, 'output_dir', None)
            diagram_args.format = getattr(args, 'format', 'mermaid')
            diagram_args.auto_generate = getattr(args, 'auto_generate', False)

            # Run the generator
            ActivityTemplateDiagramGenerator(diagram_args)
            return 0

        except Exception as e:
            print(f"Error generating diagram: {e}")
            import traceback
            traceback.print_exc()
            return 1

    def full_workflow(self, args):
        """Execute full workflow: create, edit, parse, validate, diagram"""
        print("=== ActivityTemplate Full Workflow ===\n")

        # Step 1: Create proposal
        print("Step 1: Creating proposal workbook...")
        create_result = self.create_proposal(args)
        if create_result != 0:
            print("❌ Failed to create proposal workbook")
            return create_result

        # Determine workbook path
        proposals_dir = SCRIPT_DIR / "Proposals" / "activity-templates"
        workbook_filename = f"ActivityTemplate_Proposal_{args.template_name}.xlsx"
        workbook_path = proposals_dir / workbook_filename

        print(f"✅ Created proposal: {workbook_path}")

        # Step 2: Optionally open workbook
        if args.auto_open:
            print("\nStep 2: Opening workbook for editing...")
            self._open_file(str(workbook_path))

        # Step 3: Wait for completion or proceed
        if args.wait_for_completion:
            print("\nStep 3: Waiting for workbook completion...")
            input(
                "\n📝 Please complete the Parameters sheet in the workbook and save it.\nPress Enter when ready to continue...")
        else:
            print("\nStep 3: Proceeding to parse...")
            print("⚠️  Make sure to complete the Parameters sheet before continuing!")

        # Step 4: Parse workbook
        print("\nStep 4: Parsing completed workbook...")
        parse_args = argparse.Namespace()
        parse_args.workbook_path = str(workbook_path)
        parse_args.namespace_placeholder = getattr(args, 'namespace_placeholder', '{{NAMESPACE}}')

        parse_result = self.parse_proposal(parse_args)
        if parse_result != 0:
            print("❌ Failed to parse workbook")
            return parse_result

        print("✅ Successfully parsed workbook")

        # Step 5: Generate diagram (optional)
        if getattr(args, 'generate_diagram', False):
            print("\nStep 5: Generating workflow diagram...")

            # Find the generated JSON file
            domain_folder = f"{args.domain_l1}.{args.domain_l2}"
            json_path = (SCRIPT_DIR / "OsduStandardRecords" / "activity-templates" /
                         domain_folder / f"{args.template_name}.1.json")

            if json_path.exists():
                diagram_args = argparse.Namespace()
                diagram_args.template_json_path = str(json_path)
                diagram_args.output_dir = None
                diagram_args.format = 'png'
                diagram_args.auto_generate = True

                diagram_result = self.generate_diagram(diagram_args)
                if diagram_result == 0:
                    print("✅ Generated workflow diagram")
                else:
                    print("⚠️  Diagram generation had issues (check output above)")
            else:
                print(f"⚠️  Could not find generated JSON at {json_path}")

        print(f"\n🎉 Full workflow completed successfully!")
        print(f"\nGenerated files:")
        print(
            f"  📄 ActivityTemplate: OsduStandardRecords/activity-templates/{args.domain_l1}.{args.domain_l2}/{args.template_name}.1.json")
        print(
            f"  📖 Documentation: OsduStandardRecords/activity-templates/{args.domain_l1}.{args.domain_l2}/{args.template_name}.1.md")
        print(
            f"  📋 Example: Examples/WorkedExamples/OsduStandardActivityExamples/{args.domain_l1}.{args.domain_l2}/{args.template_name}_Example.1.json")

        return 0

    def _open_file(self, file_path: str):
        """Attempt to open file with default application"""
        try:
            if sys.platform.startswith('win'):
                os.startfile(file_path)
            elif sys.platform.startswith('darwin'):  # macOS
                subprocess.run(['open', file_path])
            else:  # Linux
                subprocess.run(['xdg-open', file_path])
            print(f"📂 Opened: {file_path}")
        except Exception as e:
            print(f"⚠️  Could not automatically open file: {e}")
            print(f"Please manually open: {file_path}")


def create_parser():
    """Create the main argument parser"""
    parser = argparse.ArgumentParser(
        description="ActivityTemplate Workflow - Unified interface for all ActivityTemplate operations",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Create new proposal
  python ActivityTemplateWorkflow.py create -template_name "MyTemplate" -domain_l1 "Subsurface" -domain_l2 "Geology" -description "My template"

  # Parse completed proposal
  python ActivityTemplateWorkflow.py parse -workbook_path "Proposals/activity-templates/ActivityTemplate_Proposal_MyTemplate.xlsx"

  # Validate generated record
  python ActivityTemplateWorkflow.py validate "OsduStandardRecords/activity-templates/Subsurface.Geology/MyTemplate.1.json"

  # Generate diagram
  python ActivityTemplateWorkflow.py diagram -template_json_path "path/to/template.json" -format png -auto_generate

  # Full workflow
  python ActivityTemplateWorkflow.py full -template_name "MyTemplate" -domain_l1 "Subsurface" -domain_l2 "Geology" -description "My template" -auto_open -wait_for_completion
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Create command
    create_parser = subparsers.add_parser('create', help='Create ActivityTemplate proposal workbook')
    create_parser.add_argument('-template_name', type=str, required=True,
                               help='Name of the ActivityTemplate')
    create_parser.add_argument('-domain_l1', type=str, required=True,
                               help='Domain Level 1 (e.g., Subsurface)')
    create_parser.add_argument('-domain_l2', type=str, required=True,
                               help='Domain Level 2 (e.g., GeologyPetrophysics)')
    create_parser.add_argument('-description', type=str, required=True,
                               help='Description of the ActivityTemplate')
    create_parser.add_argument('-namespace', type=str, default='osdu:wks',
                               help='Schema namespace (default: osdu:wks)')
    create_parser.add_argument('-source', type=str, default='OSDU Forum',
                               help='Source organization (default: OSDU Forum)')
    create_parser.add_argument('-version_reason', type=str,
                               help='Reason for version creation')
    create_parser.add_argument('-overwrite', action='store_true',
                               help='Overwrite existing proposal file')

    # Parse command
    parse_parser = subparsers.add_parser('parse', help='Parse ActivityTemplate proposal workbook')
    parse_parser.add_argument('-workbook_path', type=str, required=True,
                              help='Path to the ActivityTemplate proposal workbook')
    parse_parser.add_argument('-namespace_placeholder', type=str, default='{{NAMESPACE}}',
                              help='Namespace placeholder (default: {{NAMESPACE}})')

    # Validate command
    validate_parser = subparsers.add_parser('validate', help='Validate ActivityTemplate record')
    validate_parser.add_argument('json_path', type=str,
                                 help='Path to ActivityTemplate JSON file')

    # Diagram command
    diagram_parser = subparsers.add_parser('diagram', help='Generate workflow diagram')
    diagram_parser.add_argument('-template_json_path', type=str, required=True,
                                help='Path to ActivityTemplate JSON record')
    diagram_parser.add_argument('-output_dir', type=str,
                                help='Output directory (optional - uses OSDU structure)')
    diagram_parser.add_argument('-format', type=str, choices=['mermaid', 'png', 'svg', 'pdf'],
                                default='mermaid', help='Output format (default: mermaid)')
    diagram_parser.add_argument('-auto_generate', action='store_true',
                                help='Auto-generate PNG from Mermaid (requires mmdc)')

    # Full workflow command
    full_parser = subparsers.add_parser('full', help='Execute full workflow')
    full_parser.add_argument('-template_name', type=str, required=True,
                             help='Name of the ActivityTemplate')
    full_parser.add_argument('-domain_l1', type=str, required=True,
                             help='Domain Level 1 (e.g., Subsurface)')
    full_parser.add_argument('-domain_l2', type=str, required=True,
                             help='Domain Level 2 (e.g., GeologyPetrophysics)')
    full_parser.add_argument('-description', type=str, required=True,
                             help='Description of the ActivityTemplate')
    full_parser.add_argument('-namespace', type=str, default='osdu:wks',
                             help='Schema namespace (default: osdu:wks)')
    full_parser.add_argument('-source', type=str, default='OSDU Forum',
                             help='Source organization (default: OSDU Forum)')
    full_parser.add_argument('-version_reason', type=str,
                             help='Reason for version creation')
    full_parser.add_argument('-overwrite', action='store_true',
                             help='Overwrite existing files')
    full_parser.add_argument('-auto_open', action='store_true',
                             help='Automatically open proposal workbook')
    full_parser.add_argument('-wait_for_completion', action='store_true',
                             help='Wait for user to complete workbook')
    full_parser.add_argument('-generate_diagram', action='store_true',
                             help='Generate workflow diagram after parsing')
    full_parser.add_argument('-namespace_placeholder', type=str, default='{{NAMESPACE}}',
                             help='Namespace placeholder (default: {{NAMESPACE}})')

    return parser


def main():
    """Main entry point"""
    parser = create_parser()

    if len(sys.argv) == 1:
        parser.print_help()
        return 0

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 0

    # Initialize workflow
    workflow = ActivityTemplateWorkflow()

    # Execute command
    try:
        if args.command == 'create':
            return workflow.create_proposal(args)
        elif args.command == 'parse':
            return workflow.parse_proposal(args)
        elif args.command == 'validate':
            return workflow.validate_record(args)
        elif args.command == 'diagram':
            return workflow.generate_diagram(args)
        elif args.command == 'full':
            return workflow.full_workflow(args)
        else:
            print(f"Unknown command: {args.command}")
            return 1

    except KeyboardInterrupt:
        print("\n⏹️  Operation cancelled by user")
        return 1
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return 1


if __name__ == '__main__':
    sys.exit(main())