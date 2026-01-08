class ValidationResult:
    """Standard validation result structure"""

    def __init__(self):
        self.is_valid = True
        self.warnings = []
        self.suggestions = []
        self.field = None
        self.parameter = None

    def add_warning(self, message, suggestion=None):
        """Add a warning to the result"""
        self.is_valid = False
        self.warnings.append(message)
        if suggestion:
            self.suggestions.append(suggestion)

    def to_dict(self):
        """Convert to dictionary for JSON serialization"""
        return {
            'is_valid': self.is_valid,
            'parameter': self.parameter,
            'field': self.field,
            'warnings': self.warnings,
            'suggestions': self.suggestions
        }