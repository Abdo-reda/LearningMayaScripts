class MayaScriptCriticalWarning(Exception):
    """Exception raised when there is a warning and the script will fail."""
    def __init__(self, script, message):
        self.script = script
        self.message = message
        super().__init__(self.message)

    def __str__(self):
        return f'{self.script}: {self.message}'
    
class MayaScriptCriticalError(Exception):
    """Exception raised when there is an error and the script failed unexpectedly."""
    def __init__(self, script, message):
        self.script = script
        self.message = message
        super().__init__(self.message)

    def __str__(self):
        return f'{self.script}: {self.message}'