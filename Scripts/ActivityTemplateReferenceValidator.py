import os
import json
from Scripts.ActivityTemplateValidationResult import ValidationResult


class ActivityTemplateReferenceValidator:
    """Validates UnitQuantity and PropertyType references against OSDU manifests"""

    def __init__(self, schema_root=None):
        self.schema_root = schema_root or self.find_schema_root()
        self.unit_quantities = {}
        self.property_types = {}
        self.load_manifests()

    @staticmethod
    def find_schema_root():
        """Find schema root directory"""
        current = os.getcwd()
        while current != os.path.dirname(current):
            if os.path.exists(os.path.join(current, "Scripts")):
                return current
            current = os.path.dirname(current)
        return os.getcwd()

    def load_manifests(self):
        """Load UnitQuantity and PropertyType manifests"""
        print("📚 Loading OSDU reference manifests...")

        # Path to OPEN manifests (user-contributed reference data)
        manifest_base = os.path.join(
            self.schema_root,
            "ReferenceValues",
            "Manifests",
            "reference-data",
            "OPEN"
        )

        # Load UnitQuantity manifest (NOT UnitOfMeasure!)
        uq_path = os.path.join(manifest_base, "UnitQuantity.1.json")
        if os.path.exists(uq_path):
            self.load_unit_quantities(uq_path)
        else:
            print(f"⚠️  UnitQuantity manifest not found: {uq_path}")

        # Load PropertyType manifest
        prop_path = os.path.join(manifest_base, "PropertyType.1.json")
        if os.path.exists(prop_path):
            self.load_property_types(prop_path)
        else:
            print(f"⚠️  PropertyType manifest not found: {prop_path}")

    def load_unit_quantities(self, manifest_path):
        """Load UnitQuantity references from manifest"""
        try:
            with open(manifest_path, 'r', encoding='utf-8') as f:
                manifest = json.load(f)

            ref_data = manifest.get('ReferenceData', [])

            for record in ref_data:
                data = record.get('data', {})
                name = data.get('Name', '')
                unit_id = data.get('ID', '')  # ← GET THE ID TOO
                record_id = record.get('id', '')

                if name:
                    # Store by name (e.g., "dimensionless")
                    self.unit_quantities[name.lower()] = {
                        'id': record_id,
                        'name': name,
                        'unit_id': unit_id  # ← STORE THE ID
                    }

                    # ALSO store by ID (e.g., "1")
                    if unit_id:
                        self.unit_quantities[unit_id] = {
                            'id': record_id,
                            'name': name,
                            'unit_id': unit_id
                        }

            print(f"  ✅ Loaded {len(ref_data)} Unit Quantities")

        except Exception as e:
            print(f"  ❌ Error loading UnitQuantity manifest: {e}")

    def load_property_types(self, manifest_path):
        """Load PropertyType references from manifest"""
        try:
            with open(manifest_path, 'r', encoding='utf-8') as f:
                manifest = json.load(f)

            ref_data = manifest.get('ReferenceData', [])

            for record in ref_data:
                data = record.get('data', {})
                name = data.get('Name', '')
                record_id = record.get('id', '')

                if name:
                    # Store by name (e.g., "gamma ray")
                    self.property_types[name.lower()] = {
                        'id': record_id,
                        'name': name
                    }

            print(f"  ✅ Loaded {len(self.property_types)} Property Types")

        except Exception as e:
            print(f"  ❌ Error loading PropertyType manifest: {e}")

    def validate_unit_quantity_id(self, unit_id: str, parameter_title: str = None):
        """Validates UnitQuantityID format and reference (ID format only)"""
        result = ValidationResult()
        result.parameter = parameter_title
        result.field = "UnitQuantityID"

        if not unit_id:
            return result  # Empty is valid (optional field)

        # Validate format
        if ':reference-data--UnitQuantity:' not in unit_id:
            result.add_warning(
                f"Invalid UnitQuantityID format: '{unit_id}'",
                "Expected format: {{NAMESPACE}}:reference-data--UnitQuantity:ID: (e.g., {{NAMESPACE}}:reference-data--UnitQuantity:1:)"
            )
            return result

        # Extract the unit ID (numeric code)
        parts = unit_id.split(':')
        if len(parts) >= 3:
            extracted_id = parts[-2] if parts[-1] == '' else parts[-1]

            # Check if it's a valid numeric ID
            if not extracted_id.isdigit():
                result.add_warning(
                    f"UnitQuantityID should use numeric ID, not name: '{extracted_id}'",
                    f"Use ID format from manifest (e.g., '1' for dimensionless, not 'dimensionless')"
                )
                return result

            # Validate ID exists in manifest
            if extracted_id not in self.unit_quantities:
                result.add_warning(
                    f"Unit ID '{extracted_id}' not found in OSDU UnitQuantity manifest",
                    "Verify the ID matches the manifest or check if this is a custom unit"
                )
                # Try to suggest based on similar IDs or provide context
                if int(extracted_id) <= 200:  # Common IDs are usually low numbers
                    result.suggestions.append("Common IDs: 1=dimensionless, 2=length, 3=mass, 4=time")

        return result
    def validate_property_type(self, prop_type_id: str, prop_type_name: str, parameter_title: str = None):
        """Validates PropertyType ID and Name consistency"""
        result = ValidationResult()
        result.parameter = parameter_title
        result.field = "PropertyType"

        if not prop_type_id and not prop_type_name:
            return result  # Both empty is valid

        # Check if both are provided
        if prop_type_id and not prop_type_name:
            result.add_warning(
                "PropertyType ID provided without Name",
                "PropertyType requires both ID and Name"
            )
            return result

        if prop_type_name and not prop_type_id:
            result.add_warning(
                "PropertyType Name provided without ID",
                "PropertyType requires both ID and Name"
            )
            return result

        # Validate format - accept both {{NAMESPACE}} and actual namespace
        if ':reference-data--PropertyType:' not in prop_type_id:
            result.add_warning(
                f"Invalid PropertyType ID format: '{prop_type_id}'",
                "Expected format: {{NAMESPACE}}:reference-data--PropertyType:guid: or namespace:reference-data--PropertyType:guid:"
            )
            return result

        # Check if property name exists
        if prop_type_name:
            name_lower = prop_type_name.lower()
            if name_lower not in self.property_types:
                similar = self.find_similar_properties(name_lower)
                if similar:
                    result.add_warning(
                        f"PropertyType '{prop_type_name}' not found in OSDU manifest",
                        f"Did you mean: {', '.join(similar[:3])}"
                    )
                else:
                    result.add_warning(
                        f"PropertyType '{prop_type_name}' not found in OSDU manifest",
                        "Verify spelling or check if this is a custom property type"
                    )

        return result

    def find_similar_units(self, unit_name: str, max_results=5):
        """Find similar unit names"""
        similar = []
        for name in self.unit_quantities.keys():
            if unit_name in name or name in unit_name:
                similar.append(self.unit_quantities[name]['name'])
        return similar[:max_results]

    def find_similar_properties(self, prop_name: str, max_results=5):
        """Find similar property type names"""
        similar = []
        for name in self.property_types.keys():
            if prop_name in name or name in prop_name:
                similar.append(self.property_types[name]['name'])
        return similar[:max_results]