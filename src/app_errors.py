class AppError(Exception):
    """Base exception for all application-specific errors."""


class ConfigurationError(AppError):
    """Configuration file is missing, invalid or incomplete."""


class FirefoxNotFoundError(AppError):
    """Firefox window could not be found."""


class ViewportNotFoundError(AppError):
    """Firefox viewport could not be found."""


class ViewportDetectionError(AppError):
    """An error occurred while detecting the Firefox viewport."""


class ScreenCaptureError(AppError):
    """An error occurred while capturing the screen."""


class VisionClientError(AppError):
    """Base exception for vision client errors."""


class VisionInputError(VisionClientError):
    """Invalid input supplied to the vision client."""


class VisionAPIError(VisionClientError):
    """An error occurred while communicating with the vision API."""
    
class FirefoxDetectionError(AppError):
    """An error occurred while detecting the Firefox window."""    
    
class VisionConfigurationError(VisionClientError):
    """Vision client configuration is invalid or incomplete."""    