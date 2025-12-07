"""REST Countries API integration module."""

import requests
from typing import List, Dict, Any, Optional
import json


# REST Countries API base URL
BASE_URL = "https://restcountries.com/v3.1"

# Fields to fetch from the API
DEFAULT_FIELDS = "name,capital,region,subregion,population,languages"


class RestCountriesAPI:
    """Client for interacting with the REST Countries API."""
    
    def __init__(self, base_url: str = BASE_URL, timeout: int = 10):
        """
        Initialize the REST Countries API client.
        
        Args:
            base_url: Base URL of the REST Countries API
            timeout: Request timeout in seconds
        """
        self.base_url: str = base_url
        self.timeout: int = timeout
        self.session: requests.Session = requests.Session()
    
    def _make_request(self, endpoint: str, params: Dict[str, str] = None) -> Optional[List[Dict[str, Any]]]:
        """
        Make a request to the REST Countries API.
        
        Args:
            endpoint: API endpoint (without base URL)
            params: Query parameters
        
        Returns:
            List of country dictionaries or None if request fails
        """
        try:
            url: str = f"{self.base_url}{endpoint}"
            response: requests.Response = self.session.get(url, params=params, timeout=self.timeout)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching from REST Countries API: {e}")
            return None
    
    def get_all_countries(self, fields: str = DEFAULT_FIELDS) -> Optional[List[Dict[str, Any]]]:
        """
        Get all countries from the API.
        
        Args:
            fields: Comma-separated list of fields to include (max 10)
        
        Returns:
            List of all countries with specified fields, or None on error
        """
        params: Dict[str, str] = {"fields": fields}
        return self._make_request("/all", params)
    
    def get_countries_by_name(self, name: str, full_text: bool = False) -> Optional[List[Dict[str, Any]]]:
        """
        Search countries by name.
        
        Args:
            name: Country name to search for
            full_text: If True, search for exact full name match
        
        Returns:
            List of matching countries or None on error
        """
        params: Dict[str, str] = {"fields": DEFAULT_FIELDS}
        if full_text:
            params["fullText"] = "true"
        return self._make_request(f"/name/{name}", params)
    
    def get_country_by_code(self, code: str) -> Optional[List[Dict[str, Any]]]:
        """
        Search country by country code (cca2, ccn3, cca3, or cioc).
        
        Args:
            code: Country code to search for
        
        Returns:
            List containing the matching country or None on error
        """
        params: Dict[str, str] = {"fields": DEFAULT_FIELDS}
        return self._make_request(f"/alpha/{code}", params)
    
    def get_countries_by_codes(self, codes: List[str]) -> Optional[List[Dict[str, Any]]]:
        """
        Search countries by multiple country codes.
        
        Args:
            codes: List of country codes to search for
        
        Returns:
            List of matching countries or None on error
        """
        codes_str: str = ",".join(codes)
        params: Dict[str, str] = {"codes": codes_str, "fields": DEFAULT_FIELDS}
        return self._make_request("/alpha", params)
    
    def get_countries_by_region(self, region: str) -> Optional[List[Dict[str, Any]]]:
        """
        Get all countries in a specific region.
        
        Args:
            region: Region name (e.g., "Europe", "Asia", "Africa")
        
        Returns:
            List of countries in the region or None on error
        """
        params: Dict[str, str] = {"fields": DEFAULT_FIELDS}
        return self._make_request(f"/region/{region}", params)
    
    def get_countries_by_subregion(self, subregion: str) -> Optional[List[Dict[str, Any]]]:
        """
        Get all countries in a specific subregion.
        
        Args:
            subregion: Subregion name (e.g., "Northern Europe", "Western Africa")
        
        Returns:
            List of countries in the subregion or None on error
        """
        params: Dict[str, str] = {"fields": DEFAULT_FIELDS}
        return self._make_request(f"/subregion/{subregion}", params)
    
    def get_countries_by_capital(self, capital: str) -> Optional[List[Dict[str, Any]]]:
        """
        Get country by capital city.
        
        Args:
            capital: Capital city name
        
        Returns:
            List containing the matching country or None on error
        """
        params: Dict[str, str] = {"fields": DEFAULT_FIELDS}
        return self._make_request(f"/capital/{capital}", params)
    
    def get_countries_by_currency(self, currency: str) -> Optional[List[Dict[str, Any]]]:
        """
        Get countries by currency code or name.
        
        Args:
            currency: Currency code or name
        
        Returns:
            List of countries using the currency or None on error
        """
        params: Dict[str, str] = {"fields": DEFAULT_FIELDS}
        return self._make_request(f"/currency/{currency}", params)
    
    def get_countries_by_language(self, language: str) -> Optional[List[Dict[str, Any]]]:
        """
        Get countries by language code or name.
        
        Args:
            language: Language code or name
        
        Returns:
            List of countries speaking the language or None on error
        """
        params: Dict[str, str] = {"fields": DEFAULT_FIELDS}
        return self._make_request(f"/lang/{language}", params)
    
    def get_independent_countries(self, status: bool = True) -> Optional[List[Dict[str, Any]]]:
        """
        Get all independent or dependent countries.
        
        Args:
            status: If True, get independent countries; if False, get dependent countries
        
        Returns:
            List of independent/dependent countries or None on error
        """
        status_str: str = "true" if status else "false"
        params: Dict[str, str] = {"status": status_str, "fields": DEFAULT_FIELDS}
        return self._make_request("/independent", params)


def normalize_api_country(country: Dict[str, Any]) -> Dict[str, Any]:
    """
    Normalize REST Countries API response to match local data format.
    
    Args:
        country: Country dictionary from REST Countries API
    
    Returns:
        Normalized country dictionary with fields: name, capital, continent, population, language
    """
    # Extract name (common or official)
    name_obj: Dict[str, str] = country.get('name', {})
    if isinstance(name_obj, dict):
        country_name: str = name_obj.get('common', name_obj.get('official', 'Unknown'))
    else:
        country_name: str = str(name_obj)
    
    # Extract capital (first capital if multiple)
    capitals: List[str] = country.get('capital', [])
    capital: str = capitals[0] if capitals else 'Unknown'
    
    # Extract region (map to continent)
    region: str = country.get('region', 'Unknown')
    subregion: str = country.get('subregion', '')
    continent: str = f"{region}" + (f" - {subregion}" if subregion else "")
    
    # Extract population
    population: int = country.get('population', 0)
    
    # Extract language (first language if multiple)
    languages: Dict[str, str] = country.get('languages', {})
    if isinstance(languages, dict):
        language: str = next(iter(languages.values())) if languages else 'Unknown'
    else:
        language: str = str(languages)
    
    return {
        'name': country_name,
        'capital': capital,
        'continent': continent,
        'population': population,
        'language': language,
        'code': country.get('cca2', 'XX'),
        'flag': country.get('flag', '🏳️')
    }


def get_countries_from_api(limit: Optional[int] = None) -> Optional[List[Dict[str, Any]]]:
    """
    Fetch countries from REST Countries API and normalize them.
    
    Args:
        limit: Maximum number of countries to return (None for all)
    
    Returns:
        List of normalized country dictionaries or None on error
    """
    api: RestCountriesAPI = RestCountriesAPI()
    countries_data: Optional[List[Dict[str, Any]]] = api.get_all_countries()
    
    if countries_data is None:
        return None
    
    # Normalize countries
    normalized_countries: List[Dict[str, Any]] = [
        normalize_api_country(country) for country in countries_data
    ]
    
    # Apply limit if specified
    if limit:
        normalized_countries = normalized_countries[:limit]
    
    return normalized_countries


def cache_api_data_to_file(output_file: str) -> bool:
    """
    Fetch countries from API and cache them to a JSON file.
    
    Args:
        output_file: Path to save the cached data
    
    Returns:
        True if successful, False otherwise
    """
    try:
        countries: Optional[List[Dict[str, Any]]] = get_countries_from_api()
        
        if countries is None:
            print("Failed to fetch countries from API")
            return False
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(countries, f, indent=2, ensure_ascii=False)
        
        print(f"Successfully cached {len(countries)} countries to {output_file}")
        return True
    
    except Exception as e:
        print(f"Error caching API data: {e}")
        return False


if __name__ == "__main__":
    # Example usage
    print("Fetching countries from REST Countries API...")
    countries = get_countries_from_api(limit=5)
    
    if countries:
        print(f"\nFetched {len(countries)} countries:")
        for country in countries:
            print(f"  - {country['name']} (Capital: {country['capital']}) {country.get('flag', '')}")
    else:
        print("Failed to fetch countries from API")
