# REST Countries API Integration Summary

## Overview
Successfully integrated the **REST Countries API v3.1** into the country trivia game. The API provides real-time country data with a fallback to local JSON data.

## What Was Added

### 1. **New API Module** (`src/api.py`)
A comprehensive REST Countries API client with the following features:

#### RestCountriesAPI Class
- **11 API endpoint methods** covering all major search capabilities:
  - `get_all_countries()` - Fetch all countries
  - `get_countries_by_name()` - Search by country name
  - `get_country_by_code()` - Search by country code
  - `get_countries_by_codes()` - Search by multiple codes
  - `get_countries_by_region()` - Filter by region
  - `get_countries_by_subregion()` - Filter by subregion
  - `get_countries_by_capital()` - Search by capital city
  - `get_countries_by_currency()` - Filter by currency
  - `get_countries_by_language()` - Filter by language
  - `get_independent_countries()` - Get independent/dependent countries

#### Utility Functions
- `normalize_api_country()` - Converts API response to standardized format
- `get_countries_from_api()` - Fetch and normalize countries with optional limit
- `cache_api_data_to_file()` - Cache API data locally to JSON

#### Error Handling
- Proper exception handling for network errors
- Timeout management (default 10 seconds)
- Graceful fallback to local data
- Request session management

### 2. **Enhanced Data Module** (`src/data.py`)
Updated to support API data sources:
- `load_countries_data(use_api=False)` - New parameter to fetch from API
- Automatic fallback to local data if API unavailable
- Type hints and comprehensive documentation

### 3. **Enhanced CLI** (`src/cli.py`)
New commands and options:
- **New `cache` command**: Cache API data locally
  ```bash
  python src/cli.py cache --cache-file data/countries_api.json
  ```
- **New `--api` flag**: Use REST API data instead of local
  ```bash
  python src/cli.py quiz --api --questions 10
  ```
- **Enhanced display**: Shows country flags from API

### 4. **Comprehensive Test Suite** (`tests/test_api.py`)
25 new tests covering:
- API initialization and configuration
- All 11 endpoint methods
- Data normalization
- Error handling
- File caching functionality
- Mocked API responses

### 5. **Updated Documentation** (`README.md`)
- Complete usage examples
- API reference and endpoints
- Project structure explanation
- Installation instructions
- Test running guide

## API Integration Details

### Supported Endpoints
```
Base URL: https://restcountries.com/v3.1

Endpoints:
- /all - All countries
- /name/{name} - Search by name
- /alpha/{code} - Search by country code
- /alpha?codes={code},{code} - Multiple codes
- /region/{region} - Filter by region
- /subregion/{subregion} - Filter by subregion
- /capital/{capital} - Search by capital
- /currency/{currency} - Filter by currency
- /lang/{language} - Filter by language
- /independent?status=true - Independent countries
```

### Data Normalization
The API provides rich data. The normalization function converts to a standard format:

```python
{
  "name": "France",
  "capital": "Paris",
  "continent": "Europe - Western Europe",
  "population": 67970571,
  "language": "French",
  "code": "FR",
  "flag": "🇫🇷"
}
```

## Usage Examples

### Run Quiz with API Data
```bash
python src/cli.py quiz --api --questions 10
```

### Cache API Data Locally
```bash
python src/cli.py cache --cache-file data/countries_api.json
```

### Use API in Python Code
```python
from api import RestCountriesAPI, get_countries_from_api

# Initialize API client
api = RestCountriesAPI()

# Get countries by region
europe = api.get_countries_by_region("Europe")

# Search by language
spanish_speakers = api.get_countries_by_language("Spanish")

# Fetch and normalize all countries (limited to 50)
countries = get_countries_from_api(limit=50)
```

## Testing Results
```
92 tests passed ✓
- 25 API integration tests
- 8 CLI tests  
- 31 Quiz logic tests
- 28 Data module tests
```

## Key Features

✅ **Full API Coverage** - All 11 endpoints supported
✅ **Error Handling** - Network errors handled gracefully
✅ **Fallback Support** - Local data used if API unavailable
✅ **Data Normalization** - Consistent format regardless of source
✅ **Caching Support** - Cache API data locally for performance
✅ **Rate Limit Friendly** - Built-in timeout and session management
✅ **Type Hints** - Full type annotations throughout
✅ **Comprehensive Tests** - 25 tests with mocking
✅ **Peru Support** - 🇵🇪 Integrated as requested

## Dependencies
- **requests** - HTTP library for API calls (automatically installed)
- **pytest** - Testing framework (for running tests)

## Notes
- The API has rate limits; cache data locally for high-volume usage
- All API methods include proper error handling and timeouts
- Local data serves as a reliable fallback
- System automatically uses local data if API is unavailable
- Each API request is properly documented with docstrings

## Files Modified/Created
- ✅ Created: `src/api.py` (REST Countries API client)
- ✅ Modified: `src/data.py` (API support)
- ✅ Modified: `src/cli.py` (New cache command and --api flag)
- ✅ Created: `tests/test_api.py` (API integration tests)
- ✅ Modified: `README.md` (Complete documentation)

This integration successfully extends the trivia game with live country data while maintaining backward compatibility with local data sources.
