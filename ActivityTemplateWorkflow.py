#!/usr/bin/env python3
"""
ActivityTemplate Workflow Manager
Unified command-line interface for all ActivityTemplate operations
"""

import os
import sys
import argparse
from pathlib import Path

# Add Scripts directory to path for imports
script_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Scripts")
if script_dir not in sys.path:
    sys.path.append(script_dir)

try:
    from ActivityTemplateProposalGenerator import ActivityTemplateProposalGenerator
    from ActivityTemplateParser import ActivityTemplateParser
    from ActivityTemplateDocumentationGenerator import ActivityTemplateDocumentationGenerator
    from ActivityTemplateValidator import ActivityTemplateValidator
except ImportError as e:
    print(f"❌ Error importing ActivityTemplate modules: {e}")
    print("Please ensure all ActivityTemplate scripts are in the Scripts directory")
    sys.exit(1)


class ActivityTemplateWorkflowManager:
    """Manage complete ActivityTemplate workflow"""

    def __init__(self):
        self.generator = ActivityTemplateProposalGenerator()
        self.parser = ActivityTemplateParser()
        self.doc_generator = ActivityTemplateDocumentationGenerator()
        self.validator = ActivityTemplateValidator()

    def create_proposal(self, template_name, domain_l1, domain_l2, description,
                        namespace="osdu:wks", source="OSDU Forum"):
        """Create new ActivityTemplate proposal"""

        print(f"🎯 Creating ActivityTemplate Proposal: {template_name}")
        print("-" * 50)

        # Check if using default placeholders
        using_defaults = (domain_l1 == 'YourDomain' or domain_l2 == 'YourSubDomain' or
                          description == '[Fill in template description]')

        excel_path = self.generator.create_proposal(
            template_name, domain_l1, domain_l2, description, namespace, source
        )

        print(f"\n✅ Proposal created successfully!")
        print(f"📁 Location: {excel_path}")

        if using_defaults:
            print(f"\n📝 IMPORTANT: Placeholder values were used!")
            print(f"   Please open the Excel file and update:")
            print(f"   • Domain L1: {domain_l1}")
            print(f"   • Domain L2: {domain_l2}")
            print(f"   • Description: {description}")

        print(f"\n📝 Next steps:")
        print(f"  1. Open: {excel_path}")
        print(f"  2. Fill in/update the ActivityTemplate details")
        print(f"  3. Add parameter definitions in the Parameters sheet")
        print(f"  4. Save the file")
        print(f"  5. Run: python ActivityTemplateWorkflow.py parse \"{excel_path}\"")

        # Try to open Excel automatically (Windows)
        if os.name == 'nt':  # Windows
            try:
                os.startfile(excel_path)
                print(f"\n🚀 Excel file opened automatically!")
            except:
                print(f"\n💡 TIP: Open the Excel file manually to start editing")

        return excel_path

    def parse_proposal(self, excel_path, namespace="osdu:wks"):
        """Parse Excel proposal to JSON"""

        print(f"📄 Parsing ActivityTemplate Proposal")
        print("-" * 50)

        if not os.path.exists(excel_path):
            raise FileNotFoundError(f"Excel file not found: {excel_path}")

        json_path = self.parser.parse_proposal(excel_path, namespace)

        print(f"\n✅ Parsing completed successfully!")
        print(f"📁 JSON Location: {json_path}")

        # Auto-validate
        print(f"\n📄 Auto-validating generated template...")
        is_valid = self.validate_template(json_path)

        if is_valid:
            print(f"✅ Validation passed!")

            # Auto-generate documentation
            print(f"\n📄 Auto-generating documentation...")
            self.generate_documentation(json_path)

            # Auto-generate diagram
            print(f"\n📄 Auto-generating workflow diagram...")
            try:
                self.generate_diagram(json_path)
            except Exception as e:
                print(f"⚠️  Diagram generation skipped: {e}")

            print(f"\n🎉 Complete! Generated files:")
            print(f"  📄 JSON: {json_path}")
            print(f"  📖 Documentation: {json_path.replace('.json', '.md')}")
            print(f"  📊 Diagram: {json_path.replace('.json', '.mmd')} (if generated)")
        else:
            print(f"❌ Validation failed! Please fix the issues and try again.")
            print(f"💡 Check the error messages above for specific problems.")

        return json_path

    def generate_diagram(self, json_path):
        """Generate workflow diagram for ActivityTemplate"""

        print(f"📊 Generating Diagram")
        print("-" * 50)

        if not os.path.exists(json_path):
            raise FileNotFoundError(f"JSON file not found: {json_path}")

        # Import diagram generator
        try:
            from ActivityTemplateDiagramGenerator import ActivityTemplateDiagramGenerator

            # Create arguments object
            class Args:
                def __init__(self, json_path):
                    self.template_json_path = json_path
                    self.output_dir = None
                    self.format = 'mermaid'
                    self.auto_generate = False

            args = Args(json_path)
            generator = ActivityTemplateDiagramGenerator(args)

            print(f"\n✅ Diagram generated successfully!")

        except ImportError as e:
            print(f"⚠️  Could not import diagram generator: {e}")
        except Exception as e:
            print(f"⚠️  Diagram generation failed: {e}")

    def validate_template(self, json_path):
        """Validate ActivityTemplate JSON"""

        print(f"✔️ Validating ActivityTemplate")
        print("-" * 50)

        if not os.path.exists(json_path):
            raise FileNotFoundError(f"JSON file not found: {json_path}")

        return self.validator.validate_template(json_path)

    def generate_documentation(self, json_path):
        """Generate documentation for ActivityTemplate"""

        print(f"📖 Generating Documentation")
        print("-" * 50)

        doc_path = self.doc_generator.generate_documentation(json_path)

        print(f"\n✅ Documentation generated successfully!")
        print(f"📁 Documentation Location: {doc_path}")

        return doc_path

    def full_workflow(self, template_name, domain_l1, domain_l2, description,
                      namespace="osdu:wks", source="OSDU Forum"):
        """Execute complete workflow from proposal to documentation"""

        print(f"🚀 Full ActivityTemplate Workflow: {template_name}")
        print("=" * 60)

        try:
            # Step 1: Create proposal
            excel_path = self.create_proposal(template_name, domain_l1, domain_l2,
                                              description, namespace, source)

            print(f"\n⏸️  Workflow paused for manual input")
            print(f"📝 Please fill in the parameter definitions in:")
            print(f"   {excel_path}")
            print(f"\n🔄 To continue workflow after editing:")
            print(f"   python ActivityTemplateWorkflow.py parse -excel_path \"{excel_path}\"")

            return {
                'excel_path': excel_path,
                'status': 'paused_for_input'
            }

        except Exception as e:
            print(f"❌ Workflow failed: {e}")
            return {'status': 'failed', 'error': str(e)}


def main():
    """Main entry point for ActivityTemplate workflow"""

    parser = argparse.ArgumentParser(description="ActivityTemplate Workflow Manager")
    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Create proposal command
    create_parser = subparsers.add_parser('create', help='Create ActivityTemplate proposal')
    create_parser.add_argument('template_name', help='Template name (required)')
    create_parser.add_argument('-domain_l1', default='YourDomain', help='Domain Level 1 (default: YourDomain)')
    create_parser.add_argument('-domain_l2', default='YourSubDomain', help='Domain Level 2 (default: YourSubDomain)')
    create_parser.add_argument('-description', default='[Fill in template description]',
                               help='Template description (default: placeholder)')
    create_parser.add_argument('-namespace', default='osdu:wks', help='Schema namespace (default: osdu:wks)')
    create_parser.add_argument('-source', default='OSDU Forum', help='Template source (default: OSDU Forum)')

    # Parse proposal command
    parse_parser = subparsers.add_parser('parse', help='Parse ActivityTemplate proposal')
    group = parse_parser.add_mutually_exclusive_group(required=True)
    group.add_argument('-excel_path', help='Full path to Excel proposal file')
    group.add_argument('-name', help='Template name (will auto-find Excel file)')
    parse_parser.add_argument('-namespace', default='osdu:wks', help='Schema namespace')

    # Validate command
    validate_parser = subparsers.add_parser('validate', help='Validate ActivityTemplate JSON')
    validate_parser.add_argument('-json_path', required=True, help='Path to JSON file')

    # Documentation command
    doc_parser = subparsers.add_parser('doc', help='Generate documentation')
    doc_parser.add_argument('-json_path', required=True, help='Path to JSON file')

    # Full workflow command
    full_parser = subparsers.add_parser('full', help='Execute complete workflow')
    full_parser.add_argument('template_name', help='Template name (required)')
    full_parser.add_argument('-domain_l1', default='YourDomain', help='Domain Level 1 (default: YourDomain)')
    full_parser.add_argument('-domain_l2', default='YourSubDomain', help='Domain Level 2 (default: YourSubDomain)')
    full_parser.add_argument('-description', default='[Fill in template description]',
                             help='Template description (default: placeholder)')
    full_parser.add_argument('-namespace', default='osdu:wks', help='Schema namespace (default: osdu:wks)')
    full_parser.add_argument('-source', default='OSDU Forum', help='Template source (default: OSDU Forum)')

    # Debug command to check setup
    debug_parser = subparsers.add_parser('debug', help='Debug setup and paths')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    if args.command == 'debug':
        print("🔍 Debug Information:")
        print(f"  Script location: {os.path.abspath(__file__)}")
        print(f"  Working directory: {os.getcwd()}")
        print(f"  Scripts directory: {script_dir}")
        print(f"  Scripts exist: {os.path.exists(script_dir)}")
        if os.path.exists(script_dir):
            print(f"  Files in scripts: {os.listdir(script_dir)}")
        print(f"  Python path: {sys.path}")
        return

    # Initialize workflow manager
    workflow = ActivityTemplateWorkflowManager()

    try:
        if args.command == 'create':
            workflow.create_proposal(args.template_name, args.domain_l1, args.domain_l2,
                                     args.description, args.namespace, args.source)

        elif args.command == 'parse':
            # Handle both excel_path and name options
            if args.excel_path:
                excel_path = args.excel_path
            else:
                # Auto-find Excel file based on template name
                schema_root = os.getcwd()
                excel_path = os.path.join(schema_root, "Proposals", "activity-templates",
                                          f"ActivityTemplate_Proposal_{args.name}.xlsx")
                if not os.path.exists(excel_path):
                    print(f"❌ Excel file not found: {excel_path}")
                    print(f"💡 Create it first with: python ActivityTemplateWorkflow.py create {args.name}")
                    return

            json_path = workflow.parse_proposal(excel_path, args.namespace)

            # Auto-validate the generated JSON
            print(f"\n🔄 Auto-validating generated template...")
            is_valid = workflow.validate_template(json_path)

            if is_valid:
                print(f"✅ Validation passed!")

                # Auto-generate documentation only if validation passes
                print(f"\n🔄 Auto-generating documentation...")
                workflow.generate_documentation(json_path)

                print(f"\n🎉 Complete! Generated files:")
                print(f"  📄 JSON: {json_path}")
                print(f"  📖 Documentation: {json_path.replace('.json', '.md')}")
            else:
                print(f"❌ Validation failed! Please fix the issues and try again.")
                print(f"💡 Check the error messages above for specific problems.")

        elif args.command == 'validate':
            workflow.validate_template(args.json_path)

        elif args.command == 'doc':
            workflow.generate_documentation(args.json_path)

        elif args.command == 'full':
            workflow.full_workflow(args.template_name, args.domain_l1, args.domain_l2,
                                   args.description, args.namespace, args.source)

    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()