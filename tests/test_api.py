"""Tests for the REST Countries API integration module."""

import pytest
import sys
import os
import requests
from unittest.mock import patch, MagicMock

# Import from src directory
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from api import (
    RestCountriesAPI,
    normalize_api_country,
    get_countries_from_api,
    cache_api_data_to_file
)


class TestRestCountriesAPI:
    """Test cases for RestCountriesAPI class."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.api = RestCountriesAPI()
        self.sample_country = {
            'name': {'common': 'France', 'official': 'French Republic'},
            'capital': ['Paris'],
            'region': 'Europe',
            'subregion': 'Western Europe',
            'population': 67970571,
            'languages': {'fra': 'French'},
            'cca2': 'FR',
            'flag': '🇫🇷'
        }
    
    def test_api_initialization(self):
        """Test RestCountriesAPI initialization."""
        api = RestCountriesAPI()
        assert api.base_url == "https://restcountries.com/v3.1"
        assert api.timeout == 10
        assert api.session is not None
    
    def test_api_custom_base_url(self):
        """Test RestCountriesAPI with custom base URL."""
        custom_url = "https://custom.api.com"
        api = RestCountriesAPI(base_url=custom_url)
        assert api.base_url == custom_url
    
    @patch('requests.Session.get')
    def test_make_request_success(self, mock_get):
        """Test successful API request."""
        mock_response = MagicMock()
        mock_response.json.return_value = [self.sample_country]
        mock_get.return_value = mock_response
        
        result = self.api._make_request("/all", {"fields": "name"})
        
        assert result is not None
        assert len(result) == 1
        assert result[0]['name']['common'] == 'France'
    
    @patch('requests.Session.get')
    def test_make_request_failure(self, mock_get):
        """Test failed API request."""
        mock_get.side_effect = requests.exceptions.ConnectionError("Connection error")
        
        result = self.api._make_request("/all", {"fields": "name"})
        
        assert result is None
    
    @patch.object(RestCountriesAPI, '_make_request')
    def test_get_all_countries(self, mock_request):
        """Test get_all_countries method."""
        mock_request.return_value = [self.sample_country]
        
        result = self.api.get_all_countries()
        
        assert result is not None
        assert len(result) == 1
        mock_request.assert_called_once()
    
    @patch.object(RestCountriesAPI, '_make_request')
    def test_get_countries_by_name(self, mock_request):
        """Test get_countries_by_name method."""
        mock_request.return_value = [self.sample_country]
        
        result = self.api.get_countries_by_name("France")
        
        assert result is not None
        assert len(result) == 1
        mock_request.assert_called_once()
    
    @patch.object(RestCountriesAPI, '_make_request')
    def test_get_countries_by_name_full_text(self, mock_request):
        """Test get_countries_by_name with full text search."""
        mock_request.return_value = [self.sample_country]
        
        result = self.api.get_countries_by_name("France", full_text=True)
        
        assert result is not None
        mock_request.assert_called_once()
    
    @patch.object(RestCountriesAPI, '_make_request')
    def test_get_country_by_code(self, mock_request):
        """Test get_country_by_code method."""
        mock_request.return_value = [self.sample_country]
        
        result = self.api.get_country_by_code("FR")
        
        assert result is not None
        mock_request.assert_called_once()
    
    @patch.object(RestCountriesAPI, '_make_request')
    def test_get_countries_by_codes(self, mock_request):
        """Test get_countries_by_codes method."""
        mock_request.return_value = [self.sample_country]
        
        result = self.api.get_countries_by_codes(["FR", "DE"])
        
        assert result is not None
        mock_request.assert_called_once()
    
    @patch.object(RestCountriesAPI, '_make_request')
    def test_get_countries_by_region(self, mock_request):
        """Test get_countries_by_region method."""
        mock_request.return_value = [self.sample_country]
        
        result = self.api.get_countries_by_region("Europe")
        
        assert result is not None
        mock_request.assert_called_once()
    
    @patch.object(RestCountriesAPI, '_make_request')
    def test_get_countries_by_subregion(self, mock_request):
        """Test get_countries_by_subregion method."""
        mock_request.return_value = [self.sample_country]
        
        result = self.api.get_countries_by_subregion("Western Europe")
        
        assert result is not None
        mock_request.assert_called_once()
    
    @patch.object(RestCountriesAPI, '_make_request')
    def test_get_countries_by_capital(self, mock_request):
        """Test get_countries_by_capital method."""
        mock_request.return_value = [self.sample_country]
        
        result = self.api.get_countries_by_capital("Paris")
        
        assert result is not None
        mock_request.assert_called_once()
    
    @patch.object(RestCountriesAPI, '_make_request')
    def test_get_countries_by_currency(self, mock_request):
        """Test get_countries_by_currency method."""
        mock_request.return_value = [self.sample_country]
        
        result = self.api.get_countries_by_currency("EUR")
        
        assert result is not None
        mock_request.assert_called_once()
    
    @patch.object(RestCountriesAPI, '_make_request')
    def test_get_countries_by_language(self, mock_request):
        """Test get_countries_by_language method."""
        mock_request.return_value = [self.sample_country]
        
        result = self.api.get_countries_by_language("French")
        
        assert result is not None
        mock_request.assert_called_once()
    
    @patch.object(RestCountriesAPI, '_make_request')
    def test_get_independent_countries(self, mock_request):
        """Test get_independent_countries method."""
        mock_request.return_value = [self.sample_country]
        
        result = self.api.get_independent_countries(status=True)
        
        assert result is not None
        mock_request.assert_called_once()


class TestNormalizeAPICountry:
    """Test cases for normalize_api_country function."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.sample_country = {
            'name': {'common': 'France', 'official': 'French Republic'},
            'capital': ['Paris'],
            'region': 'Europe',
            'subregion': 'Western Europe',
            'population': 67970571,
            'languages': {'fra': 'French'},
            'cca2': 'FR',
            'flag': '🇫🇷'
        }
    
    def test_normalize_api_country_success(self):
        """Test normalizing a valid country object."""
        normalized = normalize_api_country(self.sample_country)
        
        assert normalized['name'] == 'France'
        assert normalized['capital'] == 'Paris'
        assert normalized['continent'] == 'Europe - Western Europe'
        assert normalized['population'] == 67970571
        assert normalized['language'] == 'French'
        assert normalized['code'] == 'FR'
        assert normalized['flag'] == '🇫🇷'
    
    def test_normalize_api_country_missing_optional_fields(self):
        """Test normalizing with missing optional fields."""
        minimal_country = {
            'name': {'common': 'Test'},
            'capital': [],
            'region': 'TestRegion',
            'languages': {}
        }
        
        normalized = normalize_api_country(minimal_country)
        
        assert normalized['name'] == 'Test'
        assert normalized['capital'] == 'Unknown'
        assert normalized['language'] == 'Unknown'
        assert normalized['population'] == 0
    
    def test_normalize_api_country_string_name(self):
        """Test normalizing with string name instead of dict."""
        country = self.sample_country.copy()
        country['name'] = 'France'
        
        normalized = normalize_api_country(country)
        
        assert normalized['name'] == 'France'
    
    def test_normalize_api_country_multiple_capitals(self):
        """Test normalizing with multiple capitals."""
        country = self.sample_country.copy()
        country['capital'] = ['Paris', 'Alternative']
        
        normalized = normalize_api_country(country)
        
        assert normalized['capital'] == 'Paris'
    
    def test_normalize_api_country_no_subregion(self):
        """Test normalizing without subregion."""
        country = self.sample_country.copy()
        country['subregion'] = ''
        
        normalized = normalize_api_country(country)
        
        assert normalized['continent'] == 'Europe'


class TestGetCountriesFromAPI:
    """Test cases for get_countries_from_api function."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.sample_countries = [
            {
                'name': {'common': 'France', 'official': 'French Republic'},
                'capital': ['Paris'],
                'region': 'Europe',
                'subregion': 'Western Europe',
                'population': 67970571,
                'languages': {'fra': 'French'},
                'cca2': 'FR',
                'flag': '🇫🇷'
            },
            {
                'name': {'common': 'Germany', 'official': 'Federal Republic of Germany'},
                'capital': ['Berlin'],
                'region': 'Europe',
                'subregion': 'Central Europe',
                'population': 83369843,
                'languages': {'deu': 'German'},
                'cca2': 'DE',
                'flag': '🇩🇪'
            }
        ]
    
    @patch('api.RestCountriesAPI.get_all_countries')
    def test_get_countries_from_api_success(self, mock_get_all):
        """Test successful fetch from API."""
        mock_get_all.return_value = self.sample_countries
        
        result = get_countries_from_api()
        
        assert result is not None
        assert len(result) == 2
        assert result[0]['name'] == 'France'
        assert result[1]['name'] == 'Germany'
    
    @patch('api.RestCountriesAPI.get_all_countries')
    def test_get_countries_from_api_with_limit(self, mock_get_all):
        """Test fetch from API with limit."""
        mock_get_all.return_value = self.sample_countries
        
        result = get_countries_from_api(limit=1)
        
        assert result is not None
        assert len(result) == 1
    
    @patch('api.RestCountriesAPI.get_all_countries')
    def test_get_countries_from_api_failure(self, mock_get_all):
        """Test API fetch failure."""
        mock_get_all.return_value = None
        
        result = get_countries_from_api()
        
        assert result is None


class TestCacheAPIDataToFile:
    """Test cases for cache_api_data_to_file function."""
    
    @patch('api.get_countries_from_api')
    def test_cache_api_data_success(self, mock_fetch, tmp_path):
        """Test successful caching of API data."""
        sample_countries = [
            {
                'name': 'France',
                'capital': 'Paris',
                'continent': 'Europe',
                'population': 67970571,
                'language': 'French'
            }
        ]
        mock_fetch.return_value = sample_countries
        
        output_file = str(tmp_path / "countries.json")
        result = cache_api_data_to_file(output_file)
        
        assert result is True
        assert os.path.exists(output_file)
    
    @patch('api.get_countries_from_api')
    def test_cache_api_data_failure(self, mock_fetch):
        """Test caching failure."""
        mock_fetch.return_value = None
        
        result = cache_api_data_to_file("/tmp/test.json")
        
        assert result is False


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
