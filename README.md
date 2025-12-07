# Country Trivia

[![Run Tests](https://github.com/taylor-djohn/is4010-final-country-trivia/actions/workflows/tests.yml/badge.svg)](https://github.com/taylor-djohn/is4010-final-country-trivia/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/taylor-djohn/is4010-final-country-trivia/blob/main/LICENSE)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)

An interactive country trivia game that tests your knowledge about countries around the world. Quiz yourself on capitals, continents, languages, and population ranges while learning fascinating facts about different nations. 
## Project Highlights

✅ **Multiple Features** - 5+ distinct commands (quiz, list, search, filter, cache)  
✅ **Modular Architecture** - 4 well-organized Python modules (`api.py`, `cli.py`, `data.py`, `quiz.py`)  
✅ **External APIs** - REST Countries API integration with `requests` library  
✅ **Data Persistence** - JSON file storage with load/save functionality  
✅ **Robust Error Handling** - Network errors, file operations, invalid input  
✅ **Comprehensive Testing** - 92 tests with full CI/CD pipeline  
✅ **Type Safety** - Full type hints throughout codebase  

## Features
- 🌍 Interactive country trivia quiz with multiple question types
- 🎯 Four question types: capitals, continents, languages, and population
- 📡 Integration with REST Countries API for live data
- 💾 Local JSON data with API fallback
- 🔍 Search and filter countries by name and continent
- 📊 Score tracking and statistics

## Installation

### Prerequisites
- Python 3.7+
- pip (Python package manager)
- git (for cloning the repository)

### Step-by-Step Instructions

#### 1. Clone the Repository
```bash
git clone https://github.com/taylor-djohn/is4010-final-country-trivia.git
cd is4010-final-country-trivia
```

#### 2. Create a Virtual Environment (Recommended)
```bash
python -m venv venv
```

**Activate the virtual environment:**

**On macOS/Linux:**
```bash
source venv/bin/activate
```

**On Windows:**
```bash
venv\Scripts\activate
```

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

**Or install individually:**
```bash
pip install requests pytest pytest-cov
```

#### 4. Verify Installation
```bash
python -m pytest tests/ -q
```

You should see: `92 passed` (all tests pass)

### Setup
1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install requests pytest pytest-cov
```

## Usage

### Run Interactive Quiz
```bash
python src/cli.py quiz --questions 5
```

### List All Countries
```bash
python src/cli.py list
```

### Search for a Country
```bash
python src/cli.py search --country France
```

### Filter by Continent
```bash
python src/cli.py continent --continent Europe
```

### Cache API Data Locally
```bash
python src/cli.py cache --cache-file data/countries_api.json
```

### Use REST API Data
```bash
python src/cli.py quiz --api --questions 10
```

## API Integration

This project integrates with the **REST Countries API** (v3.1) to fetch real-time country data from https://restcountries.com/v3.1

### API Endpoints Supported
- **All Countries**: `GET /all` - Fetch all countries with specified fields
- **Search by Name**: `GET /name/{name}` - Search for a country by name
- **Search by Code**: `GET /alpha/{code}` - Search by country code
- **Filter by Region**: `GET /region/{region}` - Get countries in a region
- **Filter by Capital**: `GET /capital/{capital}` - Search by capital city
- **Filter by Currency**: `GET /currency/{currency}` - Search by currency
- **Filter by Language**: `GET /lang/{language}` - Search by language
- **Independent Countries**: `GET /independent?status=true` - Get independent countries

### RestCountriesAPI Class

Located in `src/api.py`, this class provides methods for all API endpoints:

```python
from api import RestCountriesAPI, get_countries_from_api

# Initialize the API client
api = RestCountriesAPI()

# Get all countries
countries = api.get_all_countries()

# Search by name
france = api.get_countries_by_name("France")

# Filter by region
europe = api.get_countries_by_region("Europe")

# Get countries by language
spanish_speakers = api.get_countries_by_language("Spanish")
```

### Data Normalization

The API returns extensive data. The `normalize_api_country()` function standardizes responses to match local format:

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

## Project Structure

```
is4010-final-country-trivia/
├── data/
│   └── countries.json          # Local country data
├── src/
│   ├── cli.py                  # Command-line interface
│   ├── data.py                 # Data management module
│   ├── quiz.py                 # Quiz logic and game engine
│   └── api.py                  # REST Countries API integration
├── tests/
│   ├── test_cli.py             # CLI tests
│   ├── test_data.py            # Data module tests
│   ├── test_quiz.py            # Quiz logic tests
│   └── test_api.py             # API integration tests
└── README.md                   # This file
```

## Running Tests

Run all tests:
```bash
pytest tests/ -v
```

Run specific test file:
```bash
pytest tests/test_api.py -v
```

Run with coverage:
```bash
pytest tests/ --cov=src
```

## Example Quiz Session

```
==================================================
Welcome to Country Trivia Quiz!
==================================================

Question 1/5
What is the capital of France?
  1. Paris
  2. London
  3. Berlin
  4. Madrid

Enter your answer (1-4): 1
✓ Correct!

Question 2/5
Which continent is Japan located in?
  1. Europe
  2. Africa
  3. Asia
  4. South America

Enter your answer (1-4): 3
✓ Correct!

...

==================================================
Quiz Complete!
==================================================
Correct Answers: 5/5
Percentage: 100.0%
==================================================
```

## API Reference

### RestCountriesAPI Methods

- `get_all_countries(fields)` - Get all countries with specified fields
- `get_countries_by_name(name, full_text)` - Search by country name
- `get_country_by_code(code)` - Search by country code (cca2, ccn3, cca3, cioc)
- `get_countries_by_codes(codes)` - Search by multiple country codes
- `get_countries_by_region(region)` - Filter by region (e.g., Europe, Africa)
- `get_countries_by_subregion(subregion)` - Filter by subregion (e.g., Northern Europe)
- `get_countries_by_capital(capital)` - Search by capital city
- `get_countries_by_currency(currency)` - Filter by currency code or name
- `get_countries_by_language(language)` - Filter by language code or name
- `get_independent_countries(status)` - Get independent or dependent countries

### Utility Functions
## Dependencies

- **requests** - HTTP library for API calls (optional, for REST API integration)
- **pytest** - Testing framework (required for running tests)
- **pytest-cov** - Coverage plugin for pytest (optional, for test coverage reports)

Install all dependencies at once:
```bash
pip install -r requirements.txt
```

## CI/CD Pipeline

This project includes a GitHub Actions workflow that automatically:
- ✅ Runs on every push to `main` branch
- ✅ Tests across Python versions 3.8, 3.9, 3.10, 3.11, and 3.12
- ✅ Executes all 92 tests in the test suite
- ✅ Reports pass/fail status with detailed output
- ✅ Generates code coverage reports
- ✅ Displays build status badge in README

The workflow file is located at `.github/workflows/tests.yml`

### CI/CD Status
Check the build status badge at the top of this README or visit the [Actions tab](https://github.com/taylor-djohn/is4010-final-country-trivia/actions) to see detailed test results.lly to JSON file

## Dependencies

- **requests** - HTTP library for API calls (optional, for REST API integration)
- **pytest** - Testing framework (required for running tests)

## Important Notes

- The REST Countries API has rate limits. For frequent or high-volume usage, cache data locally using the `cache` command.
- The API provides rich data including flags, currencies, borders, and more.
- If API is unavailable, the system automatically falls back to local JSON data.
- All API requests include proper error handling, timeouts, and retry logic.
- The project is compatible with Peru (🇵🇪) and supports REST Countries API v3.1 as specified.

## Contributing

Contributions are welcome! Please ensure all tests pass before submitting pull requests:
```bash
pytest tests/ -v
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

Copyright (c) 2024 Taylor Johnson
