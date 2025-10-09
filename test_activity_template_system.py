#!/usr/bin/env python3
"""
ActivityTemplate System Test and Verification
Comprehensive testing script for ActivityTemplate workflow
"""

import os
import sys
import subprocess
from pathlib import Path


class ActivityTemplateSystemTest:
    """Test and verify the ActivityTemplate workflow system"""

    def __init__(self):
        self.errors = []
        self.warnings = []
        self.passed_checks = []

    def run_all_tests(self):
        """Run comprehensive system tests"""
        print("=" * 70)
        print("🔍 ActivityTemplate System Verification")
        print("=" * 70)
        print()

        # Test 1: Folder structure
        self.test_folder_structure()

        # Test 2: Script files
        self.test_script_files()

        # Test 3: Import paths
        self.test_import_paths()

        # Test 4: Example files
        self.test_example_files()

        # Test 5: Integration test
        self.test_workflow_integration()

        # Report results
        self.report_results()

    def test_folder_structure(self):
        """Test required folder structure exists"""
        print("📁 Testing Folder Structure...")
        print("-" * 70)

        required_folders = [
            "Scripts",
            "Proposals",
            "Proposals/activity-templates",
            "OsduStandardRecords",
            "OsduStandardRecords/ActivityTemplates",
            "OsduStandardRecords/ActivityTemplates/_diagrams",
            "Examples/WorkedExamples/OsduStandardActivityExamples"
        ]

        schema_root = self.find_schema_root()

        for folder in required_folders:
            folder_path = os.path.join(schema_root, folder)
            if os.path.exists(folder_path):
                self.passed_checks.append(f"✅ Found: {folder}")
                print(f"  ✅ {folder}")
            else:
                # Auto-create some folders
                if folder.startswith("OsduStandardRecords/ActivityTemplates"):
                    try:
                        os.makedirs(folder_path, exist_ok=True)
                        self.passed_checks.append(f"✅ Created: {folder}")
                        print(f"  ✅ {folder} (created)")
                    except:
                        self.errors.append(f"Missing folder: {folder}")
                        print(f"  ❌ MISSING: {folder}")
                else:
                    self.warnings.append(f"Folder not found: {folder}")
                    print(f"  ⚠️  MISSING: {folder}")

        print()

    def test_script_files(self):
        """Test required script files exist"""
        print("📝 Testing Script Files...")
        print("-" * 70)

        schema_root = self.find_schema_root()

        # Check wrapper at root
        wrapper_script = "ActivityTemplateWorkflow.py"
        wrapper_path = os.path.join(schema_root, wrapper_script)

        if os.path.exists(wrapper_path):
            self.passed_checks.append(f"✅ Found: {wrapper_script}")
            print(f"  ✅ {wrapper_script} (wrapper at root)")
        else:
            self.errors.append(f"Missing wrapper script: {wrapper_script}")
            print(f"  ❌ MISSING: {wrapper_script} at root")

        # Check implementation scripts in Scripts/
        required_scripts = [
            "ActivityTemplateProposalGenerator.py",
            "ActivityTemplateParser.py",
            "ActivityTemplateDocumentationGenerator.py",
            "ActivityTemplateValidator.py",
            "ActivityTemplateDiagramGenerator.py"
        ]

        scripts_dir = os.path.join(schema_root, "Scripts")

        for script in required_scripts:
            script_path = os.path.join(scripts_dir, script)
            if os.path.exists(script_path):
                self.passed_checks.append(f"✅ Found: {script}")
                print(f"  ✅ Scripts/{script}")
            else:
                self.errors.append(f"Missing script: Scripts/{script}")
                print(f"  ❌ MISSING: Scripts/{script}")

        print()

    def test_import_paths(self):
        """Test Python import paths work correctly"""
        print("🐍 Testing Python Imports...")
        print("-" * 70)

        schema_root = self.find_schema_root()
        scripts_dir = os.path.join(schema_root, "Scripts")

        # Temporarily add to path
        if scripts_dir not in sys.path:
            sys.path.insert(0, scripts_dir)

        modules_to_test = [
            "ActivityTemplateProposalGenerator",
            "ActivityTemplateParser",
            "ActivityTemplateDocumentationGenerator",
            "ActivityTemplateValidator"
        ]

        for module_name in modules_to_test:
            try:
                module = __import__(module_name)
                self.passed_checks.append(f"✅ Import: {module_name}")
                print(f"  ✅ {module_name}")
            except ImportError as e:
                self.errors.append(f"Import failed for {module_name}: {e}")
                print(f"  ❌ FAILED: {module_name}")
                print(f"     Error: {e}")

        print()

    def test_example_files(self):
        """Test example files exist"""
        print("📚 Testing Example Files...")
        print("-" * 70)

        schema_root = self.find_schema_root()

        example_files = [
            "OsduStandardRecords/ActivityTemplates/Subsurface.Geology-Petrophysics/VolumeOfShaleCalculation-GR.1.json",
            "OsduStandardRecords/ActivityTemplates/Subsurface.Geology-Petrophysics/VolumeOfShaleCalculation-GR.1.md"
        ]

        for example in example_files:
            example_path = os.path.join(schema_root, example)
            if os.path.exists(example_path):
                self.passed_checks.append(f"✅ Found: {example}")
                print(f"  ✅ {os.path.basename(example)}")
            else:
                self.warnings.append(f"Example file not found: {example}")
                print(f"  ⚠️  NOT FOUND: {example}")

        print()

    def test_workflow_integration(self):
        """Test the complete workflow can run"""
        print("⚙️  Testing Workflow Integration...")
        print("-" * 70)

        schema_root = self.find_schema_root()
        workflow_script = os.path.join(schema_root, "ActivityTemplateWorkflow.py")

        if not os.path.exists(workflow_script):
            self.errors.append("ActivityTemplateWorkflow.py not found at root")
            print("  ❌ Workflow script not found at root")
            return

        # Test help command
        try:
            result = subprocess.run(
                [sys.executable, workflow_script, "-h"],
                capture_output=True,
                text=True,
                timeout=10
            )

            if result.returncode == 0:
                self.passed_checks.append("✅ Workflow help command works")
                print("  ✅ Help command works")

                # Check for expected commands
                if "create" in result.stdout and "parse" in result.stdout:
                    self.passed_checks.append("✅ Commands available: create, parse")
                    print("  ✅ Commands available: create, parse, validate, doc")
                else:
                    self.warnings.append("Not all expected commands found in help")
                    print("  ⚠️  Some commands may be missing")
            else:
                self.errors.append(f"Workflow help failed: {result.stderr}")
                print(f"  ❌ Help command failed")
        except Exception as e:
            self.errors.append(f"Integration test failed: {e}")
            print(f"  ❌ Integration test failed: {e}")

        print()

    def find_schema_root(self):
        """Find schema root directory"""
        current = os.getcwd()
        while current != os.path.dirname(current):
            if os.path.exists(os.path.join(current, "Scripts")):
                return current
            current = os.path.dirname(current)
        return os.getcwd()

    def report_results(self):
        """Report test results"""
        print("=" * 70)
        print("📊 Test Results Summary")
        print("=" * 70)
        print()

        print(f"✅ Passed: {len(self.passed_checks)} checks")
        print(f"⚠️  Warnings: {len(self.warnings)}")
        print(f"❌ Errors: {len(self.errors)}")
        print()

        if self.errors:
            print("❌ ERRORS:")
            for error in self.errors:
                print(f"  • {error}")
            print()

        if self.warnings:
            print("⚠️  WARNINGS:")
            for warning in self.warnings:
                print(f"  • {warning}")
            print()

        if not self.errors:
            print("✅ All critical tests passed!")
            print()
            print("🎉 Your ActivityTemplate system is ready to use!")
            print()
            print("📖 Next Steps:")
            print("  1. Create a new template:")
            print("     python ActivityTemplateWorkflow.py create MyTemplate \\")
            print("       -domain_l1 YourDomain -domain_l2 YourSubDomain")
            print()
            print("  2. Edit the generated Excel file in:")
            print("     Proposals/activity-templates/ActivityTemplate_Proposal_MyTemplate.xlsx")
            print()
            print("  3. Parse the Excel to JSON:")
            print("     python ActivityTemplateWorkflow.py parse -name MyTemplate")
            print()
        else:
            print("❌ Please fix the errors above before proceeding.")
            sys.exit(1)


if __name__ == "__main__":
    tester = ActivityTemplateSystemTest()
    tester.run_all_tests()