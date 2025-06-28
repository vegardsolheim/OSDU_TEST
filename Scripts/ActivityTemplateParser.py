import os
import json
import argparse
import warnings
from typing import Dict, List, Any, Optional
import openpyxl
from openpyxl.worksheet.worksheet import Worksheet

# Handle import paths for both direct execution and wrapper execution
try:
    from Scripts.Constants import Constants
    from Scripts.Utility import Utility
    from Scripts.Logger import Logger
    from Scripts.ActivityTemplateValidator import ActivityTemplateValidator
    from Scripts.ActivityTemplateDocumentationGenerator import generate_comprehensive_documentation
except ImportError:
    # Direct execution from Scripts directory
    from Constants import Constants
    from Utility import Utility
    from Logger import Logger
    from ActivityTemplateValidator import ActivityTemplateValidator
    from ActivityTemplateDocumentationGenerator import generate_comprehensive_documentation


class ActivityTemplateParser:
    """Parser for ActivityTemplate proposal workbooks"""

    def __init__(self, arguments=None):
        if arguments is None:
            arguments = self._parse_arguments()

        self.arguments = arguments
        self.workbook_path = arguments.workbook_path
        self.namespace_placeholder = arguments.namespace_placeholder

        # Parsed data
        self.template_info = {}
        self.parameters = []

        # Parse the workbook and generate outputs
        self._parse_workbook()
        self._generate_outputs()

    def _parse_arguments(self):
        """Parse command line arguments"""
        parser = argparse.ArgumentParser(
            description="Parse ActivityTemplate proposal workbook and generate JSON record and documentation.")

        parser.add_argument('-workbook_path', type=str, required=True,
                            help='Path to the ActivityTemplate proposal workbook')
        parser.add_argument('-namespace_placeholder', type=str, default="{{NAMESPACE}}",
                            help='Namespace placeholder to use in generated JSON (default: {{NAMESPACE}})')

        return parser.parse_args()

    def _parse_workbook(self):
        """Parse the Excel workbook"""
        if not os.path.exists(self.workbook_path):
            Logger.error_abort(f"Workbook not found: {self.workbook_path}")

        print(f"Parsing ActivityTemplate proposal: {self.workbook_path}")

        warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')
        wb = openpyxl.load_workbook(filename=self.workbook_path, data_only=True)

        try:
            # Parse template information
            if "ActivityTemplate" in wb.sheetnames:
                self._parse_template_info_sheet(wb["ActivityTemplate"])
            else:
                Logger.error_abort("ActivityTemplate sheet not found in workbook")

            # Parse parameters
            if "Parameters" in wb.sheetnames:
                self._parse_parameters_sheet(wb["Parameters"])
            else:
                Logger.error_abort("Parameters sheet not found in workbook")

        finally:
            wb.close()

    def _parse_template_info_sheet(self, sheet: Worksheet):
        """Parse the ActivityTemplate information sheet"""
        print("Parsing ActivityTemplate information...")

        # Read template metadata (assuming key-value pairs in columns A and B)
        for row in sheet.iter_rows(min_row=1, max_row=20, min_col=1, max_col=2):
            key_cell, value_cell = row
            if key_cell.value and value_cell.value:
                key = str(key_cell.value).strip()
                value = str(value_cell.value).strip()
                self.template_info[key] = value

        # Validate required fields
        required_fields = [
            "Template Name", "Description", "Source",
            "Domain Level 1", "Domain Level 2"
        ]

        missing_fields = [field for field in required_fields if not self.template_info.get(field)]
        if missing_fields:
            Logger.error_abort(f"Missing required template information: {', '.join(missing_fields)}")

        print(f"Template: {self.template_info.get('Template Name')}")
        print(f"Domain: {self.template_info.get('Domain Level 1')}.{self.template_info.get('Domain Level 2')}")

    def _parse_parameters_sheet(self, sheet: Worksheet):
        """Parse the Parameters sheet"""
        print("Parsing parameters...")

        # Get headers from first row
        headers = {}
        for col_num, cell in enumerate(sheet[1], 1):
            if cell.value:
                headers[col_num] = str(cell.value).strip()

        # Parse parameter rows
        for row_num, row in enumerate(sheet.iter_rows(min_row=2), 2):
            parameter = self._parse_parameter_row(row, headers, row_num)
            if parameter:
                self.parameters.append(parameter)

        print(f"Parsed {len(self.parameters)} parameters")

    def _parse_parameter_row(self, row, headers: Dict[int, str], row_num: int) -> Optional[Dict]:
        """Parse a single parameter row"""
        param_data = {}

        # Extract data from row
        for col_num, cell in enumerate(row, 1):
            header = headers.get(col_num)
            if header and cell.value is not None:
                value = cell.value
                if isinstance(value, str):
                    value = value.strip()
                param_data[header] = value

        # Skip empty rows
        if not param_data.get("Title"):
            return None

        # Build parameter object
        parameter = self._build_parameter_object(param_data, row_num)
        return parameter

    def _build_parameter_object(self, param_data: Dict, row_num: int) -> Dict:
        """Build a parameter object from parsed data"""
        parameter = {
            "Title": param_data.get("Title"),
            "IsInput": param_data.get("Is Input", "").upper() == "Y",
            "IsOutput": param_data.get("Is Output", "").upper() == "Y",
            "MaxOccurs": self._parse_occurs_value(param_data.get("Max Occurs", "1")),
            "MinOccurs": self._parse_occurs_value(param_data.get("Min Occurs", "1"))
        }

        # Add optional fields
        if desc := param_data.get("Description"):
            parameter["Description"] = desc

        # Add parameter kind
        if param_kind := param_data.get("Parameter Kind"):
            kind_id = f"{self.namespace_placeholder}:reference-data--ParameterKind:{param_kind}:"
            parameter["AllowedParameterKind"] = kind_id

        # Add data object content type
        if data_obj_type := param_data.get("Data Object Content Type"):
            if data_obj_type.strip():
                # Handle multiple types separated by commas or pipes
                types = [t.strip() for t in data_obj_type.replace(',', '|').split('|') if t.strip()]
                parameter["DataObjectContentType"] = types

        # Add unit quantity or property type
        if unit_qty := param_data.get("Unit Quantity ID"):
            if unit_qty.strip():
                parameter["UnitQuantityID"] = unit_qty
        elif prop_type := param_data.get("Property Type ID"):
            if prop_type.strip():
                prop_obj = {"PropertyTypeID": prop_type}
                if prop_name := param_data.get("Property Type Name"):
                    prop_obj["Name"] = prop_name.strip()
                parameter["PropertyType"] = prop_obj

        # Add constraints
        if key_constraints := param_data.get("Key Constraints"):
            if key_constraints.strip():
                constraints = [c.strip() for c in key_constraints.split(',') if c.strip()]
                parameter["KeyConstraints"] = constraints

        if constraint := param_data.get("Constraint"):
            if constraint.strip():
                parameter["Constraint"] = constraint

        # Add default value
        default_value = self._build_default_value(param_data)
        if default_value:
            parameter["DefaultValue"] = default_value

        return parameter

    def _parse_occurs_value(self, value) -> int:
        """Parse min/max occurs values, handling 'Infinity' as -1"""
        if isinstance(value, str):
            value = value.strip().lower()
            if value in ['infinity', 'inf', '-1', 'unlimited']:
                return -1

        try:
            return int(value)
        except (ValueError, TypeError):
            return 1  # Default

    def _build_default_value(self, param_data: Dict) -> Optional[Dict]:
        """Build default value object if specified"""
        default_type = param_data.get("Default Value Type", "").strip()
        default_value = param_data.get("Default Value", "").strip()
        default_selection = param_data.get("Default Selection", "").strip()

        if not default_type or default_type.lower() == "none":
            return None

        if not default_value and not default_selection:
            return None

        # Build default value object
        default_obj = {
            "Title": param_data.get("Title"),
            "ParameterKindID": f"{self.namespace_placeholder}:reference-data--ParameterKind:{param_data.get('Parameter Kind', 'String')}:"
        }

        if default_selection:
            default_obj["Selection"] = default_selection

        # Add the specific parameter value based on type
        if default_type == "StringParameter":
            default_obj["StringParameter"] = default_value
        elif default_type == "DataQuantityParameter":
            try:
                default_obj["DataQuantityParameter"] = float(default_value)
            except ValueError:
                Logger.log_error_or_warning(f"Invalid numeric default value: {default_value}")
        elif default_type == "IntegerQuantityParameter":
            try:
                default_obj["IntegerQuantityParameter"] = int(default_value)
            except ValueError:
                Logger.log_error_or_warning(f"Invalid integer default value: {default_value}")
        elif default_type == "BooleanParameter":
            default_obj["BooleanParameter"] = default_value.lower() in ['true', 'yes', 'y', '1']
        elif default_type == "DataObjectParameter":
            default_obj["DataObjectParameter"] = default_value
        elif default_type == "TimeIndexParameter":
            default_obj["TimeIndexParameter"] = default_value

        return default_obj

    def _generate_outputs(self):
        """Generate the JSON record and documentation in proper OSDU directory structure"""

        # Generate JSON record and documentation
        record_path, doc_path = self._generate_json_record()

        # Generate example record
        example_path = self._generate_example_record()

        # Validate generated records
        self._validate_generated_records(record_path, example_path)

        print(f"\nGenerated files:")
        print(f"  ActivityTemplate record: {record_path}")
        print(f"  Documentation: {doc_path}")
        print(f"  Example Activity record: {example_path}")

    def _generate_json_record(self):
        """Generate the ActivityTemplate JSON record in proper OSDU directory structure"""
        template_name = self.template_info["Template Name"]
        domain_l1 = self.template_info["Domain Level 1"]
        domain_l2 = self.template_info["Domain Level 2"]

        # Build the record ID
        record_id = f"{self.namespace_placeholder}:master-data--ActivityTemplate:{domain_l1}.{domain_l2}--{template_name}.1"

        # Build the complete record
        record = {
            "id": record_id,
            "kind": "osdu:wks:master-data--ActivityTemplate:1.1.0",
            "version": 1,
            "acl": {
                "owners": ["{{DATA_OWNERS_GROUP}}"],
                "viewers": ["{{DATA_VIEWERS_GROUP}}"]
            },
            "legal": {
                "legaltags": ["{{LEGAL_TAG}}"],
                "otherRelevantDataCountries": ["{{ISO_3166_ALPHA_2_CODE}}"]
            },
            "meta": [],
            "data": {
                "Name": self.template_info["Template Name"],
                "Description": self.template_info["Description"],
                "Source": self.template_info.get("Source", "OSDU Forum"),
                "VersionCreationReason": self.template_info.get("Version Creation Reason", "Initial version"),
                "Parameters": self.parameters,
                "ExtensionProperties": {}
            }
        }

        # Create proper directory structure: OsduStandardRecords\ActivityTemplates\{Domain_L1}.{Domain_L2}\
        domain_folder = f"{domain_l1}.{domain_l2}"
        records_dir = os.path.join(
            Constants.SCHEMA_ROOT,
            "OsduStandardRecords",
            "ActivityTemplates",
            domain_folder
        )
        os.makedirs(records_dir, exist_ok=True)

        # Save JSON record
        json_filename = f"{template_name}.1.json"
        json_path = os.path.join(records_dir, json_filename)

        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(record, f, indent=2, ensure_ascii=False)

        # Generate enhanced markdown documentation in same location
        doc_path = self._generate_enhanced_documentation(records_dir, template_name, record)

        print(f"Generated JSON record: {json_filename}")
        return json_path, doc_path

    def _generate_enhanced_documentation(self, output_dir: str, template_name: str, record: Dict):
        """Generate comprehensive documentation using the enhanced generator"""
        try:
            doc_path = generate_comprehensive_documentation(record, self.template_info, output_dir, template_name)
            return doc_path
        except Exception as e:
            Logger.log_error_or_warning(f"Error generating enhanced documentation: {e}")
            # Fallback to basic documentation
            return self._generate_basic_documentation(output_dir, template_name)

    def _generate_basic_documentation(self, output_dir: str, template_name: str):
        """Generate basic markdown documentation as fallback"""

        # Create markdown content
        md_content = self._build_markdown_content()

        # Save markdown file in same directory as JSON
        md_filename = f"{template_name}.1.md"
        md_path = os.path.join(output_dir, md_filename)

        with open(md_path, 'w', encoding='utf-8') as f:
            f.write(md_content)

        print(f"Generated basic documentation: {md_filename}")
        return md_path

    def _build_markdown_content(self) -> str:
        """Build the markdown documentation content"""
        template_name = self.template_info["Template Name"]
        description = self.template_info["Description"]
        domain_l1 = self.template_info["Domain Level 1"]
        domain_l2 = self.template_info["Domain Level 2"]

        # Separate input and output parameters
        input_params = [p for p in self.parameters if p.get("IsInput", False)]
        output_params = [p for p in self.parameters if p.get("IsOutput", False)]

        md = f"""<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# {template_name} Activity Template <br> [Status: Proposed]
{description}

* Record ID: `{self.namespace_placeholder}:master-data--ActivityTemplate:{domain_l1}.{domain_l2}--{template_name}.1`
* Record Version: `1`
* Status: `PROPOSED`
* Governance Authorities: {self.template_info.get('Source', 'OSDU')}
* Schema Kind: `osdu:wks:master-data--ActivityTemplate:1.1.0`

[Back to TOC](#TOC)

---

# Input and Output Parameters of this Activity Template

Notes:
* Default values can be overwritten by the user
* Minimum Occurrence of `1` is a required property. Infinity is represented by a `-1`
* Parameters can have either a `UnitQuantity` or a PWLS `PropertyType`

## 1. Table of Input Parameters

| Parameter Name | Parameter Kind | Description | Default Value | Data Object Content Type | Unit Quantity | PWLS Property Name | Minimum Occurrence [Required] | Maximum Occurrence |
|----------------|----------------|-------------|---------------|-------------------------|---------------|--------------------|-------------------------------|--------------------|"""

        # Add input parameters
        for param in input_params:
            title = param.get("Title", "")
            param_kind = self._extract_param_kind_from_id(param.get("AllowedParameterKind", ""))
            desc = param.get("Description", "")
            default_val = self._extract_default_value_display(param.get("DefaultValue"))
            data_obj_types = " | ".join(param.get("DataObjectContentType", []))
            unit_qty = self._extract_display_name(param.get("UnitQuantityID", ""))
            prop_type = param.get("PropertyType", {}).get("Name", "")
            min_occ = param.get("MinOccurs", 1)
            max_occ = "Infinity" if param.get("MaxOccurs", 1) == -1 else param.get("MaxOccurs", 1)

            md += f"\n| `{title}` | {param_kind} | {desc} | `{default_val}` | `{data_obj_types}` | {unit_qty} | {prop_type} | {min_occ} | {max_occ} |"

        md += f"""

[Back to TOC](#TOC)

---

## 2. Table of Output Parameters

| Parameter Name | Parameter Kind | Description | Default Value | Data Object Content Type | Unit Quantity | PWLS Property Name | Minimum Occurrence [Required] | Maximum Occurrence |
|----------------|----------------|-------------|---------------|-------------------------|---------------|--------------------|-------------------------------|--------------------|"""

        # Add output parameters
        for param in output_params:
            title = param.get("Title", "")
            param_kind = self._extract_param_kind_from_id(param.get("AllowedParameterKind", ""))
            desc = param.get("Description", "")
            default_val = self._extract_default_value_display(param.get("DefaultValue"))
            data_obj_types = " | ".join(param.get("DataObjectContentType", []))
            unit_qty = self._extract_display_name(param.get("UnitQuantityID", ""))
            prop_type = param.get("PropertyType", {}).get("Name", "")
            min_occ = param.get("MinOccurs", 1)
            max_occ = "Infinity" if param.get("MaxOccurs", 1) == -1 else param.get("MaxOccurs", 1)

            md += f"\n| `{title}` | {param_kind} | {desc} | `{default_val}` | `{data_obj_types}` | {unit_qty} | {prop_type} | {min_occ} | {max_occ} |"

        md += f"""

[Back to TOC](#TOC)

---

# Activity Template Usage

This ActivityTemplate was generated from a proposal workbook and defines a structured process for {description.lower()}. It includes clearly defined input and output parameters to ensure accurate and consistent calculations with full data lineage support.

The `ExtensionProperties` block is available for customization. Organizations can extend this Activity Template by creating a new record version with a unique and recognizable record `ID`.

The Activity Template record `ID` follows the pattern: `master-data--ActivityTemplate:<Domain L1>.<Domain L2>--<Template Name>`. For example: `master-data--ActivityTemplate:{domain_l1}.{domain_l2}--{template_name}`.

Record variables are represented using double curly brackets, e.g., `{{{{VARIABLE}}}}`, following the pattern of OSDU Data Platform reference value manifests.

[Back to TOC](#TOC)

---

# Copyright Notice
_**Copyright 2025, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._"""

        return md

    def _extract_param_kind_from_id(self, param_kind_id: str) -> str:
        """Extract parameter kind name from the full ID"""
        if not param_kind_id:
            return ""
        # Extract from pattern like "{{NAMESPACE}}:reference-data--ParameterKind:String:"
        parts = param_kind_id.split(":")
        if len(parts) >= 3:
            return parts[-2]  # Get the part before the last colon
        return param_kind_id

    def _extract_display_name(self, id_string: str) -> str:
        """Extract a display name from an ID string"""
        if not id_string:
            return ""
        # Simple extraction - you might want to make this more sophisticated
        parts = id_string.split(":")
        if len(parts) >= 3:
            return parts[-2].replace("--", " ")
        return id_string

    def _extract_default_value_display(self, default_value: dict) -> str:
        """Extract a display string from default value object"""
        if not default_value:
            return ""

        # Look for the actual value in various parameter types
        for key in ["StringParameter", "DataQuantityParameter", "IntegerQuantityParameter",
                    "BooleanParameter", "DataObjectParameter", "TimeIndexParameter"]:
            if key in default_value:
                return str(default_value[key])

        return ""

    def _generate_example_record(self):
        """Generate example Activity record in proper Examples directory structure"""
        template_name = self.template_info["Template Name"]
        domain_l1 = self.template_info["Domain Level 1"]
        domain_l2 = self.template_info["Domain Level 2"]

        # Create proper directory structure: Examples\WorkedExamples\OsduStandardActivityExamples\{Domain_L1}.{Domain_L2}\
        domain_folder = f"{domain_l1}.{domain_l2}"
        examples_dir = os.path.join(
            Constants.SCHEMA_ROOT,
            "Examples",
            "WorkedExamples",
            "OsduStandardActivityExamples",
            domain_folder
        )
        os.makedirs(examples_dir, exist_ok=True)

        # Create Activity record ID
        activity_id = f"{self.namespace_placeholder}:work-product-component--Activity:{domain_l1}.{domain_l2}--{template_name}_Example.1"

        # Build ActivityTemplate ID reference
        template_id = f"{self.namespace_placeholder}:master-data--ActivityTemplate:{domain_l1}.{domain_l2}--{template_name}.1"

        # Create the Activity record
        activity_record = {
            "id": activity_id,
            "kind": "osdu:wks:work-product-component--Activity:1.1.0",
            "version": 1,
            "acl": {
                "owners": ["{{DATA_OWNERS_GROUP}}"],
                "viewers": ["{{DATA_VIEWERS_GROUP}}"]
            },
            "legal": {
                "legaltags": ["{{LEGAL_TAG}}"],
                "otherRelevantDataCountries": ["{{ISO_3166_ALPHA_2_CODE}}"]
            },
            "meta": [],
            "data": {
                "Name": f"{template_name} example",
                "Description": f"Example Activity record demonstrating the use of {template_name} ActivityTemplate.",
                "ActivityTemplateID": template_id,
                "Parameters": self._generate_example_parameters(),
                "ExtensionProperties": {}
            }
        }

        # Save the example with the naming pattern from your example
        example_filename = f"{template_name}_Example.1.json"
        example_path = os.path.join(examples_dir, example_filename)

        with open(example_path, 'w', encoding='utf-8') as f:
            json.dump(activity_record, f, indent=2, ensure_ascii=False)

        print(f"Generated example Activity record: {example_filename}")
        return example_path

    def _generate_example_parameters(self) -> List[Dict]:
        """Generate example parameters for Activity record based on the template"""
        example_parameters = []

        # Group parameters by title to handle array indices
        param_groups = {}
        for template_param in self.parameters:
            title = template_param.get('Title', '')
            if title not in param_groups:
                param_groups[title] = []
            param_groups[title].append(template_param)

        # Generate parameters with proper indexing
        for title, template_params in param_groups.items():
            # For parameters that allow multiple occurrences, create indexed examples
            max_occurs = template_params[0].get('MaxOccurs', 1)
            num_examples = 2 if max_occurs == -1 or max_occurs > 1 else 1

            for i in range(num_examples):
                template_param = template_params[0]  # Use first template definition
                is_input = template_param.get('IsInput', False)
                is_output = template_param.get('IsOutput', False)

                # Create parameter based on its kind
                param_kind_id = template_param.get('AllowedParameterKind', '')
                param_kind = self._extract_param_kind_from_id(param_kind_id)

                # Generate example parameter
                example_param = {
                    "Title": title,
                    "ParameterKindID": param_kind_id.replace('{{NAMESPACE}}', self.namespace_placeholder),
                    "ParameterRoleID": f"{self.namespace_placeholder}:reference-data--ParameterRole:{'Input' if is_input else 'Output'}:"
                }

                # Add index for array parameters
                if num_examples > 1:
                    example_param["Index"] = i

                # Add selection info
                if template_param.get('DefaultValue'):
                    if i == 0:
                        example_param["Selection"] = "Using template default value"
                    else:
                        example_param["Selection"] = f"User-selected value for {title} index {i}"
                else:
                    if num_examples > 1:
                        example_param["Selection"] = f"Example value for {title} index {i}"
                    else:
                        example_param["Selection"] = f"Example value for {title}"

                # Add the actual parameter value based on kind
                self._add_example_parameter_value(example_param, param_kind, template_param, i)

                example_parameters.append(example_param)

        return example_parameters

    def _add_example_parameter_value(self, param: Dict, param_kind: str, template_param: Dict, index: int = 0):
        """Add an example value to the parameter based on its kind and index"""
        title = param['Title']

        # Check if template has a default value and this is the first occurrence
        default_value = template_param.get('DefaultValue')
        if default_value and index == 0:
            # Use the default value structure
            for key, value in default_value.items():
                if key not in ['Title', 'ParameterKindID', 'Selection']:
                    param[key] = value
            return

        # Generate example values based on parameter kind and index
        if param_kind == "String":
            param["StringParameter"] = self._generate_string_example(title, index)
        elif param_kind == "Double":
            param["DataQuantityParameter"] = self._generate_numeric_example(title, index)
            # Add UoM if specified
            if uom_id := template_param.get('UnitQuantityID'):
                param["DataQuantityParameterUOMID"] = uom_id.replace('{{NAMESPACE}}', self.namespace_placeholder)
        elif param_kind == "Integer":
            param["IntegerQuantityParameter"] = self._generate_integer_example(title, index)
        elif param_kind == "Boolean":
            param["BooleanParameter"] = self._generate_boolean_example(title, index)
        elif param_kind == "DataObject":
            param["DataObjectParameter"] = self._generate_data_object_example(title, template_param, index)
        elif param_kind == "TimeIndex":
            param["TimeIndexParameter"] = "2024-01-15T10:30:00.000Z"

    def _generate_string_example(self, title: str, index: int = 0) -> str:
        """Generate a string example based on parameter title and index"""
        title_lower = title.lower()

        if "curve" in title_lower and "id" in title_lower:
            if index == 0:
                return "GR"
            else:
                return "CGR"  # Corrected Gamma Ray for second example
        elif "name" in title_lower:
            suffix = f" {index + 1}" if index > 0 else ""
            return f"Example {title}{suffix}"
        elif "id" in title_lower:
            suffix = f"_{index + 1}" if index > 0 else ""
            return f"EXAMPLE_{title.upper().replace(' ', '_')}{suffix}"
        else:
            suffix = f" {index + 1}" if index > 0 else ""
            return f"Example value for {title}{suffix}"

    def _generate_numeric_example(self, title: str, index: int = 0) -> float:
        """Generate a numeric example based on parameter title and index"""
        title_lower = title.lower()

        if "percentile" in title_lower:
            if "lower" in title_lower:
                return 5.0 + (index * 2.0)  # 5.0, 7.0, etc.
            elif "upper" in title_lower:
                return 95.0 - (index * 2.0)  # 95.0, 93.0, etc.
        elif "gamma" in title_lower and "ray" in title_lower:
            if "min" in title_lower:
                return 25.0 + (index * 5.0)  # 25.0, 30.0, etc.
            elif "max" in title_lower:
                return 150.0 + (index * 10.0)  # 150.0, 160.0, etc.

        return 1.0 + (index * 0.5)  # Default numeric progression

    def _generate_integer_example(self, title: str, index: int = 0) -> int:
        """Generate an integer example"""
        return 1 + index

    def _generate_boolean_example(self, title: str, index: int = 0) -> bool:
        """Generate a boolean example"""
        title_lower = title.lower()
        if "clip" in title_lower:
            return index == 0  # true for first, false for second
        return index % 2 == 0  # Alternate true/false

    def _generate_data_object_example(self, title: str, template_param: Dict, index: int = 0) -> str:
        """Generate a data object reference example"""
        content_types = template_param.get('DataObjectContentType', [])

        if content_types:
            # Use the first content type to generate an example ID
            content_type = content_types[0]

            # Generate sample UUIDs that look realistic
            sample_uuids = [
                "4ed87e4f-9919-4011-aa39-499953051cce",
                "5e12a983-c20d-40ed-bc9a-cf04c2ac7cfb",
                "6f23b094-ae3e-5122-bb4a-de05d3bd8dfa"
            ]

            uuid = sample_uuids[index % len(sample_uuids)]
            return f"{self.namespace_placeholder}:{content_type}:{uuid}:"

        return f"{self.namespace_placeholder}:work-product-component--GenericDataObject:example-id-{index}:"

    def _validate_generated_records(self, record_path: str, example_path: str):
        """Validate the generated ActivityTemplate and Activity records"""
        print("\n=== Validating Generated Records ===")

        try:
            validator = ActivityTemplateValidator()

            # Validate ActivityTemplate record
            if os.path.exists(record_path):
                with open(record_path, 'r', encoding='utf-8') as f:
                    template_record = json.load(f)

                is_valid, errors, warnings = validator.validate_activity_template(template_record)
                validator.print_validation_results(is_valid, errors, warnings, "ActivityTemplate")

                if not is_valid:
                    Logger.log_error_or_warning("ActivityTemplate validation failed - please review errors above")

            # Validate Activity example record
            if os.path.exists(example_path):
                with open(example_path, 'r', encoding='utf-8') as f:
                    activity_record = json.load(f)

                is_valid, errors, warnings = validator.validate_activity_example(activity_record)
                validator.print_validation_results(is_valid, errors, warnings, "Activity Example")

                if not is_valid:
                    Logger.log_error_or_warning("Activity example validation failed - please review errors above")

        except Exception as e:
            Logger.log_error_or_warning(f"Error during validation: {e}")
            print("Continuing without validation...")


if __name__ == '__main__':
    ActivityTemplateParser()