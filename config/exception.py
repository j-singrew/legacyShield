class MyCustomException(Exception):
    """Custom exception for specific error handling."""
    
    def __init__(self, message,error_code=None):
        super().__init__(message)
        self.error_code = error_code
    def __str__(self):
            
        return f"{self.message} (Error Code: {self.error_code})"