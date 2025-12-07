"""Country Trivia Game Package

This package provides a comprehensive country trivia quiz game with
REST Countries API integration, multiple question types, and score tracking.

Modules:
    - api: REST Countries API client
    - cli: Command-line interface
    - data: Data management and validation
    - quiz: Quiz game logic and scoring
"""

__version__ = "1.0.0"
__author__ = "Taylor Johnson"

# Import main components for easier access
from .quiz import CountryQuiz, run_interactive_quiz
from .data import load_countries_data, validate_country_data
from .api import RestCountriesAPI, get_countries_from_api

__all__ = [
    'CountryQuiz',
    'run_interactive_quiz',
    'load_countries_data',
    'validate_country_data',
    'RestCountriesAPI',
    'get_countries_from_api',
]
