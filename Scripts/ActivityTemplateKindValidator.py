import os
import json
from Scripts.ActivityTemplateValidationResult import ValidationResult


class ActivityTemplateKindValidator:
    """Validates DataObjectContentType against Generated schemas"""

    def __init__(self, schema_root=None):
        self.schema_root = schema_root or self.find_schema_root()
        self.type_cache = {}  # Cache loaded types
        self.load_generated_schemas()

    @staticmethod
    def find_schema_root():
        """Find schema root directory"""
        current = os.getcwd()
        while current != os.path.dirname(current):
            if os.path.exists(os.path.join(current, "Scripts")):
                return current
            current = os.path.dirname(current)
        return os.getcwd()

    def load_generated_schemas(self):
        """Load all Generated schema types"""
        print("📚 Loading OSDU schema types...")
        generated_dir = os.path.join(self.schema_root, "Generated")

        if not os.path.exists(generated_dir):
            print(f"⚠️  Generated directory not found: {generated_dir}")
            return

        # Walk through all group-type folders
        for group_type in os.listdir(generated_dir):
            group_path = os.path.join(generated_dir, group_type)
            if not os.path.isdir(group_path):
                continue

            # Load all JSON schemas in this group
            for filename in os.listdir(group_path):
                if not filename.endswith('.json'):
                    continue

                # Extract entity type from filename
                # Handle formats like: WellLog.1.0.0.json or WellLog.1.json
                name_parts = filename.split('.')
                if len(name_parts) >= 2:
                    entity_type = name_parts[0]  # Just get the name before first dot

                    # Store with multiple key formats for flexible matching
                    key1 = f"{group_type}--{entity_type}"
                    key2 = entity_type  # Also store just the entity name

                    self.type_cache[key1] = os.path.join(group_path, filename)
                    self.type_cache[key2] = os.path.join(group_path, filename)

        print(f"✅ Loaded {len(self.type_cache)} schema type entries")

    def validate_content_type(self, content_type: str, parameter_title: str = None):
        """
        Validates DataObjectContentType format and existence

        Args:
            content_type: e.g., "work-product-component--FluidStatistics"
            parameter_title: Name of parameter (for reporting)

        Returns:
            ValidationResult
        """
        result = ValidationResult()
        result.parameter = parameter_title
        result.field = "DataObjectContentType"

        # Validate format
        if '--' not in content_type:
            result.add_warning(
                f"Invalid format: '{content_type}'",
                "Use format: group-type--EntityType (e.g., work-product-component--WellLog)"
            )
            return result

        parts = content_type.split('--')
        if len(parts) != 2:
            result.add_warning(
                f"Invalid format: '{content_type}' has multiple '--' separators",
                "Use format: group-type--EntityType"
            )
            return result

        group_type, entity_type = parts

        # Check if type exists in cache
        if content_type not in self.type_cache:
            # Type not found - provide suggestions
            similar = self.find_similar_types(entity_type)

            if similar:
                result.add_warning(
                    f"Type '{content_type}' not found in OSDU schemas",
                    f"Did you mean: {', '.join(similar[:3])}"
                )
            else:
                result.add_warning(
                    f"Type '{content_type}' not found in OSDU schemas",
                    f"Check spelling or verify this is a custom type"
                )

        return result

    def find_similar_types(self, entity_type: str, max_results=5):
        """Find similar entity types using simple string matching"""
        similar = []
        entity_lower = entity_type.lower()

        for full_type in self.type_cache.keys():
            # Only check keys with '--' (full format keys)
            if '--' not in full_type:
                continue

            _, existing_entity = full_type.split('--')
            existing_lower = existing_entity.lower()

            # Check for partial matches
            if entity_lower in existing_lower or existing_lower in entity_lower:
                similar.append(full_type)
            # Check for similar starting characters
            elif existing_lower.startswith(entity_lower[:3]):
                similar.append(full_type)

        return similar[:max_results]