"""Tests for the data module."""

import pytest
import json
import os
import tempfile
from pathlib import Path

# Import from src directory
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from data import (
    load_countries_data,
    validate_country_data,
    get_country_by_name,
    get_countries_by_continent
)


class TestLoadCountriesData:
    """Test cases for load_countries_data function."""
    
    def test_load_countries_data_success(self):
        """Test successful loading of countries data."""
        countries = load_countries_data()
        assert isinstance(countries, list)
        assert len(countries) > 0
        assert all(isinstance(c, dict) for c in countries)
    
    def test_load_countries_data_contains_required_fields(self):
        """Test that loaded countries have required fields."""
        countries = load_countries_data()
        required_fields = {'name', 'capital', 'continent', 'population', 'language'}
        
        for country in countries:
            assert all(field in country for field in required_fields)
    
    def test_load_countries_data_file_not_found(self):
        """Test that FileNotFoundError is raised for missing file."""
        with pytest.raises(FileNotFoundError):
            load_countries_data("/nonexistent/path/countries.json")
    
    def test_load_countries_data_invalid_json(self):
        """Test that JSONDecodeError is raised for malformed JSON."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            f.write("{ invalid json content")
            temp_file = f.name
        
        try:
            with pytest.raises(json.JSONDecodeError):
                load_countries_data(temp_file)
        finally:
            os.unlink(temp_file)
    
    def test_load_countries_data_not_list(self):
        """Test that ValueError is raised when JSON is not a list."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            json.dump({"not": "a list"}, f)
            temp_file = f.name
        
        try:
            with pytest.raises(ValueError, match="Expected countries data to be a list"):
                load_countries_data(temp_file)
        finally:
            os.unlink(temp_file)


class TestValidateCountryData:
    """Test cases for validate_country_data function."""
    
    def test_validate_country_data_valid(self):
        """Test validation of valid country data."""
        country = {
            'name': 'France',
            'capital': 'Paris',
            'continent': 'Europe',
            'population': 67000000,
            'language': 'French'
        }
        assert validate_country_data(country) is True
    
    def test_validate_country_data_missing_field(self):
        """Test validation fails with missing required field."""
        country = {
            'name': 'France',
            'capital': 'Paris',
            'continent': 'Europe',
            'population': 67000000
            # 'language' is missing
        }
        assert validate_country_data(country) is False
    
    def test_validate_country_data_empty_dict(self):
        """Test validation fails with empty dictionary."""
        assert validate_country_data({}) is False
    
    def test_validate_country_data_extra_fields(self):
        """Test validation passes with extra fields."""
        country = {
            'name': 'France',
            'capital': 'Paris',
            'continent': 'Europe',
            'population': 67000000,
            'language': 'French',
            'extra_field': 'extra_value'
        }
        assert validate_country_data(country) is True


class TestGetCountryByName:
    """Test cases for get_country_by_name function."""
    
    def setup_method(self):
        """Set up test data."""
        self.countries = [
            {
                'name': 'France',
                'capital': 'Paris',
                'continent': 'Europe',
                'population': 67000000,
                'language': 'French'
            },
            {
                'name': 'Japan',
                'capital': 'Tokyo',
                'continent': 'Asia',
                'population': 125000000,
                'language': 'Japanese'
            },
            {
                'name': 'Brazil',
                'capital': 'Brasília',
                'continent': 'South America',
                'population': 215000000,
                'language': 'Portuguese'
            }
        ]
    
    def test_get_country_by_name_found(self):
        """Test finding a country by exact name."""
        country = get_country_by_name(self.countries, 'France')
        assert country is not None
        assert country['name'] == 'France'
        assert country['capital'] == 'Paris'
    
    def test_get_country_by_name_case_insensitive(self):
        """Test finding a country by name is case-insensitive."""
        country = get_country_by_name(self.countries, 'france')
        assert country is not None
        assert country['name'] == 'France'
    
    def test_get_country_by_name_not_found(self):
        """Test that None is returned for non-existent country."""
        country = get_country_by_name(self.countries, 'NonExistent')
        assert country is None
    
    def test_get_country_by_name_empty_list(self):
        """Test searching in empty countries list."""
        country = get_country_by_name([], 'France')
        assert country is None
    
    def test_get_country_by_name_multiple_countries(self):
        """Test finding correct country among multiple."""
        country = get_country_by_name(self.countries, 'Japan')
        assert country is not None
        assert country['capital'] == 'Tokyo'


class TestGetCountriesByContinent:
    """Test cases for get_countries_by_continent function."""
    
    def setup_method(self):
        """Set up test data."""
        self.countries = [
            {
                'name': 'France',
                'capital': 'Paris',
                'continent': 'Europe',
                'population': 67000000,
                'language': 'French'
            },
            {
                'name': 'Germany',
                'capital': 'Berlin',
                'continent': 'Europe',
                'population': 83000000,
                'language': 'German'
            },
            {
                'name': 'Japan',
                'capital': 'Tokyo',
                'continent': 'Asia',
                'population': 125000000,
                'language': 'Japanese'
            },
            {
                'name': 'Brazil',
                'capital': 'Brasília',
                'continent': 'South America',
                'population': 215000000,
                'language': 'Portuguese'
            }
        ]
    
    def test_get_countries_by_continent_single(self):
        """Test getting countries from a continent with one country."""
        countries = get_countries_by_continent(self.countries, 'Asia')
        assert len(countries) == 1
        assert countries[0]['name'] == 'Japan'
    
    def test_get_countries_by_continent_multiple(self):
        """Test getting countries from a continent with multiple countries."""
        countries = get_countries_by_continent(self.countries, 'Europe')
        assert len(countries) == 2
        names = [c['name'] for c in countries]
        assert 'France' in names
        assert 'Germany' in names
    
    def test_get_countries_by_continent_case_insensitive(self):
        """Test continent filtering is case-insensitive."""
        countries = get_countries_by_continent(self.countries, 'europe')
        assert len(countries) == 2
    
    def test_get_countries_by_continent_not_found(self):
        """Test that empty list is returned for non-existent continent."""
        countries = get_countries_by_continent(self.countries, 'Atlantis')
        assert len(countries) == 0
        assert isinstance(countries, list)
    
    def test_get_countries_by_continent_empty_list(self):
        """Test filtering empty countries list."""
        countries = get_countries_by_continent([], 'Europe')
        assert len(countries) == 0


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
