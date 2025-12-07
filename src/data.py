"""Data module for loading and managing country data."""

import json
import os
from typing import List, Dict, Any, Optional


def load_countries_data(file_path: str = None, use_api: bool = False) -> List[Dict[str, Any]]:
    """
    Load country data from JSON file or REST Countries API.
    
    Args:
        file_path: Path to the countries.json file. If None, uses default location.
        use_api: If True, attempt to fetch from REST Countries API first.
    
    Returns:
        List of country dictionaries containing country information.
    
    Raises:
        FileNotFoundError: If the data file is not found and API is unavailable.
        json.JSONDecodeError: If the JSON file is malformed.
    """
    # Try API first if requested
    if use_api:
        try:
            from api import get_countries_from_api
            api_countries = get_countries_from_api(limit=50)
            if api_countries:
                return api_countries
        except Exception as e:
            print(f"Warning: Could not fetch from API: {e}. Falling back to local data.")
    
    if file_path is None:
        # Default path relative to this module
        current_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(current_dir, '..', 'data', 'countries.json')
    
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            countries_data = json.load(file)
        
        if not isinstance(countries_data, list):
            raise ValueError("Expected countries data to be a list")
        
        return countries_data
    
    except FileNotFoundError:
        raise FileNotFoundError(f"Countries data file not found at {file_path}")
    except json.JSONDecodeError as e:
        raise json.JSONDecodeError(f"Invalid JSON in countries file: {e.msg}", e.doc, e.pos)


def validate_country_data(country: Dict[str, Any]) -> bool:
    """
    Validate that a country dictionary has required fields.
    
    Args:
        country: Dictionary containing country information.
    
    Returns:
        True if the country data is valid, False otherwise.
    """
    required_fields = {'name', 'capital', 'continent', 'population', 'language'}
    return all(field in country for field in required_fields)


def get_country_by_name(countries: List[Dict[str, Any]], name: str) -> Dict[str, Any] or None:
    """
    Find a country by its name.
    
    Args:
        countries: List of country dictionaries.
        name: Name of the country to find.
    
    Returns:
        Country dictionary if found, None otherwise.
    """
    for country in countries:
        if country.get('name', '').lower() == name.lower():
            return country
    return None


def get_countries_by_continent(countries: List[Dict[str, Any]], continent: str) -> List[Dict[str, Any]]:
    """
    Get all countries from a specific continent.
    
    Args:
        countries: List of country dictionaries.
        continent: Name of the continent to filter by.
    
    Returns:
        List of countries matching the continent.
    """
    return [c for c in countries if c.get('continent', '').lower() == continent.lower()]
