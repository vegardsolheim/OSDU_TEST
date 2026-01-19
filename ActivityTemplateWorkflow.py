import os
import sys
import argparse


class ActivityTemplateWorkflow:
    """Unified workflow manager for ActivityTemplate creation and management"""

    def __init__(self):
        self.schema_root = self.find_schema_root()
        self.scripts_dir = os.path.join(self.schema_root, "Scripts")

        # Add Scripts directory to path for imports
        if self.scripts_dir not in sys.path:
            sys.path.insert(0, self.scripts_dir)

    @staticmethod
    def find_schema_root():
        """Find schema root directory"""
        current = os.getcwd()
        while current != os.path.dirname(current):
            if os.path.exists(os.path.join(current, "Scripts")):
                return current
            current = os.path.dirname(current)
        return os.getcwd()

    def _import_module(self, module_name, class_name):
        """Safely import a module and return the class"""
        try:
            module = __import__(module_name, fromlist=[class_name])
            return getattr(module, class_name)
        except ImportError as e:
            print(f"❌ Error: Could not import {class_name} from {module_name}")
            print(f"   Make sure {module_name}.py exists in the Scripts directory")
            print(f"   Details: {str(e)}")
            sys.exit(1)
        except AttributeError as e:
            print(f"❌ Error: Class {class_name} not found in {module_name}")
            print(f"   Details: {str(e)}")
            sys.exit(1)

    def create_proposal(self, template_name, domain_l1="YourDomain",
                        domain_l2="YourSubDomain",
                        namespace="osdu:wks", source="OSDU Forum"):
        """Create ActivityTemplate proposal workbook

        Note: Description is auto-generated as '{template_name} ActivityTemplate for {domain_l1}.{domain_l2}'
        """
        print(f"🎯 Creating ActivityTemplate Proposal: {template_name}")
        print("--------------------------------------------------")

        generator_class = self._import_module(
            'ActivityTemplateProposalGenerator',
            'ActivityTemplateProposalGenerator'
        )

        generator = generator_class()
        # Generator signature: template_name, version, domain_l1, domain_l2, output_dir, namespace, source
        # Version defaults to 1.0.0 for new templates
        excel_path = generator.create_proposal(
            template_name=template_name,
            version="1.0.0",
            domain_l1=domain_l1,
            domain_l2=domain_l2,
            output_dir=None,  # Auto-generate from domain
            namespace=namespace,
            source=source
        )

        # Check for placeholder values
        has_placeholders = (
                domain_l1 == "YourDomain" or
                domain_l2 == "YourSubDomain"
        )

        if has_placeholders:
            print(f"\n📝 IMPORTANT: Placeholder values were used!")
            print(f"   Please open the Excel file and update:")
            print(f"   • Domain L1: {domain_l1}")
            print(f"   • Domain L2: {domain_l2}")

        print(f"\n📝 Next steps:")
        print(f"  1. Open: {os.path.relpath(excel_path, self.schema_root)}")
        print(f"  2. Fill in/update the ActivityTemplate details")
        print(f"  3. Add parameter definitions in the Parameters sheet")
        print(f"  4. Save the file")
        relative_path = os.path.relpath(excel_path, self.schema_root)
        print(f"  5. Run: python ActivityTemplateWorkflow.py parse -name "
              f"{template_name}")

        # Try to auto-open Excel on Windows
        if os.name == 'nt':
            try:
                os.startfile(excel_path)
                print(f"\n🚀 Excel file opened automatically!")
            except OSError:
                pass

        return excel_path

    def parse_proposal(self, excel_path, namespace="osdu:wks"):
        """Parse Excel proposal to JSON and documentation"""
        print(f"📊 Parsing ActivityTemplate proposal...")

        sys.path.insert(0, self.scripts_dir)
        try:
            from ActivityTemplateParser import ActivityTemplateParser

            parser = ActivityTemplateParser()
            result = parser.parse_excel_workbook(excel_path, namespace)

            if result:
                print(f"\n✅ ActivityTemplate generated successfully!")
                print(f"📁 JSON Location: {result['json_path']}")

                # Auto-generate documentation with state
                print(f"\n🔄 Auto-generating documentation...")
                try:
                    from ActivityTemplateDocumentationGenerator import ActivityTemplateDocumentationGenerator

                    doc_gen = ActivityTemplateDocumentationGenerator()
                    doc_path = doc_gen.generate_documentation(
                        result['template_data'],
                        result['json_path'],
                        state=result.get('state', 'Pending')  # ← NEW: Pass state
                    )

                    if doc_path:
                        print(f"✅ Documentation generated successfully!")
                        print(f"📁 Documentation Location: {doc_path}")
                except Exception as e:
                    print(f"⚠️  Warning: Could not generate documentation: {str(e)}")

                return result['json_path']
            else:
                print(f"\n❌ Failed to parse ActivityTemplate")
                return None

        except Exception as e:
            print(f"❌ Error: {str(e)}")
            import traceback
            traceback.print_exc()
            return None
        finally:
            sys.path.pop(0)

    def validate_template(self, json_path):
        """Validate ActivityTemplate JSON"""
        print(f"✔️ Validating ActivityTemplate")
        print("--------------------------------------------------")

        validator_class = self._import_module(
            'ActivityTemplateValidator',
            'ActivityTemplateValidator'
        )

        validator = validator_class()
        is_valid = validator.validate_template(json_path)

        return is_valid

    def generate_documentation(self, json_path):
        """Generate documentation for ActivityTemplate"""
        print(f"📖 Generating Documentation")
        print("--------------------------------------------------")

        generator_class = self._import_module(
            'ActivityTemplateDocumentationGenerator',
            'ActivityTemplateDocumentationGenerator'
        )

        generator = generator_class()
        doc_path = generator.generate_documentation(json_path)

        print(f"✅ Documentation generated successfully!")
        print(f"📁 Documentation Location: {doc_path}")

        return doc_path

    def generate_activity_example(self, json_path, namespace="osdu:wks"):
        """Generate Activity example from ActivityTemplate"""
        print(f"🎯 Generating Activity Example")
        print("--------------------------------------------------")

        generator_class = self._import_module(
            'ActivityTemplateExampleGenerator',
            'ActivityTemplateExampleGenerator'
        )

        generator = generator_class()
        example_path = generator.generate_example(json_path, namespace)

        print(f"\n✅ Activity example generated successfully!")
        print(f"📁 Example Location: {example_path}")

        return example_path

    def debug_info(self):
        """Print debug information"""
        print(f"🔍 ActivityTemplate Workflow Debug Information")
        print("--------------------------------------------------")
        print(f"Schema Root: {self.schema_root}")
        print(f"Scripts Directory: {self.scripts_dir}")
        print(f"Current Directory: {os.getcwd()}")

        print(f"\n📁 Folder Structure:")

        # Check Proposals folder
        proposals_dir = os.path.join(
            self.schema_root, "Proposals", "activity-templates"
        )
        if os.path.exists(proposals_dir):
            files = [f for f in os.listdir(proposals_dir)
                     if f.endswith('.xlsx')]
            print(f"  ✅ Proposals folder: {len(files)} Excel files")
        else:
            print(f"  ❌ Proposals folder not found")

        # Check OsduStandardRecords folder
        records_dir = os.path.join(
            self.schema_root, "OsduStandardRecords", "ActivityTemplates"
        )
        if os.path.exists(records_dir):
            domains = [d for d in os.listdir(records_dir)
                       if os.path.isdir(os.path.join(records_dir, d))]
            print(f"  ✅ OsduStandardRecords: {len(domains)} domain folders")
        else:
            print(f"  ❌ OsduStandardRecords folder not found")

        # Check Examples folder
        examples_dir = os.path.join(
            self.schema_root, "Examples", "WorkedExamples",
            "OsduStandardActivityExamples"
        )
        if os.path.exists(examples_dir):
            domains = [d for d in os.listdir(examples_dir)
                       if os.path.isdir(os.path.join(examples_dir, d))]
            print(f"  ✅ Examples folder: {len(domains)} domain folders")
        else:
            print(f"  ❌ Examples folder not found")

        # Check Scripts
        print(f"\n📜 Required Scripts:")
        required_scripts = [
            "ActivityTemplateProposalGenerator.py",
            "ActivityTemplateParser.py",
            "ActivityTemplateValidator.py",
            "ActivityTemplateDocumentationGenerator.py",
            "ActivityTemplateExampleGenerator.py"
        ]

        for script in required_scripts:
            script_path = os.path.join(self.scripts_dir, script)
            if os.path.exists(script_path):
                print(f"  ✅ {script}")
            else:
                print(f"  ❌ {script} (MISSING)")


def main():
    """Main entry point for ActivityTemplate workflow"""

    parser = argparse.ArgumentParser(
        description="ActivityTemplate Workflow Manager",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Create a new proposal (description is auto-generated)
  python ActivityTemplateWorkflow.py create MyTemplate \\
      -domain_l1 "Oil" -domain_l2 "Drilling"

  # Parse proposal to JSON (auto-validates and generates docs)
  python ActivityTemplateWorkflow.py parse -name MyTemplate

  # Generate Activity example
  python ActivityTemplateWorkflow.py example \\
      -json_path "OsduStandardRecords/ActivityTemplates/Oil.Drilling/MyTemplate.1.json"

  # Manual validation
  python ActivityTemplateWorkflow.py validate -json_path "path/to/template.json"

  # Debug information
  python ActivityTemplateWorkflow.py debug
        """
    )

    subparsers = parser.add_subparsers(
        dest='command',
        help='Available commands'
    )

    # Create proposal command
    create_parser = subparsers.add_parser(
        'create',
        help='Create ActivityTemplate proposal'
    )
    create_parser.add_argument(
        'template_name',
        help='Template name (required)'
    )
    create_parser.add_argument(
        '-domain_l1',
        default='YourDomain',
        help='Domain Level 1'
    )
    create_parser.add_argument(
        '-domain_l2',
        default='YourSubDomain',
        help='Domain Level 2'
    )
    create_parser.add_argument(
        '-namespace',
        default='osdu:wks',
        help='Schema namespace'
    )
    create_parser.add_argument(
        '-source',
        default='OSDU Forum',
        help='Template source'
    )

    # Parse proposal command
    parse_parser = subparsers.add_parser(
        'parse',
        help='Parse ActivityTemplate proposal'
    )
    parse_group = parse_parser.add_mutually_exclusive_group(required=True)
    parse_group.add_argument(
        '-excel_path',
        help='Path to Excel proposal'
    )
    parse_group.add_argument(
        '-name',
        help='Template name (auto-finds Excel file)'
    )
    parse_parser.add_argument(
        '-namespace',
        default='osdu:wks',
        help='Schema namespace'
    )

    # Validate command
    validate_parser = subparsers.add_parser(
        'validate',
        help='Validate ActivityTemplate JSON'
    )
    validate_parser.add_argument(
        '-json_path',
        required=True,
        help='Path to ActivityTemplate JSON'
    )

    # Documentation command
    doc_parser = subparsers.add_parser(
        'doc',
        help='Generate documentation'
    )
    doc_parser.add_argument(
        '-json_path',
        required=True,
        help='Path to ActivityTemplate JSON'
    )

    # Example generation command
    example_parser = subparsers.add_parser(
        'example',
        help='Generate Activity example from template'
    )
    example_parser.add_argument(
        '-json_path',
        required=True,
        help='Path to ActivityTemplate JSON'
    )
    example_parser.add_argument(
        '-namespace',
        default='osdu:wks',
        help='Schema namespace'
    )

    # Debug command
    subparsers.add_parser(
        'debug',
        help='Show debug information'
    )

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    workflow = ActivityTemplateWorkflow()

    try:
        if args.command == 'create':
            workflow.create_proposal(
                args.template_name, args.domain_l1, args.domain_l2,
                args.namespace, args.source
            )

        elif args.command == 'parse':
            # Handle both excel_path and name options
            if args.excel_path:
                excel_path = args.excel_path
            else:
                # Auto-find Excel file based on template name
                schema_root = os.getcwd()
                excel_path = os.path.join(
                    schema_root, "Proposals", "activity-templates",
                    f"ActivityTemplate_Proposal_{args.name}.xlsx"
                )
                if not os.path.exists(excel_path):
                    print(f"❌ Excel file not found: {excel_path}")
                    print(f"💡 Create it first with: "
                          f"python ActivityTemplateWorkflow.py create {args.name}")
                    return

            workflow.parse_proposal(excel_path, args.namespace)

        elif args.command == 'validate':
            is_valid = workflow.validate_template(args.json_path)
            if is_valid:
                print(f"\n✅ Validation passed!")
            else:
                print(f"\n❌ Validation failed!")

        elif args.command == 'doc':
            workflow.generate_documentation(args.json_path)

        elif args.command == 'example':
            workflow.generate_activity_example(args.json_path, args.namespace)

        elif args.command == 'debug':
            workflow.debug_info()

    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()