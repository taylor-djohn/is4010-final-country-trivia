"""Command-line interface for the country trivia game."""

import sys
import os
import argparse
from typing import List, Dict, Any

from data import load_countries_data, validate_country_data, get_country_by_name, get_countries_by_continent
from quiz import CountryQuiz, run_interactive_quiz


def display_countries(countries: List[Dict[str, Any]]) -> None:
    """
    Display all available countries with their information.
    
    Args:
        countries: List of country dictionaries to display.
    """
    if not countries:
        print("No countries available.")
        return
    
    print("\n" + "="*80)
    print(f"Available Countries ({len(countries)} total)")
    print("="*80)
    
    for idx, country in enumerate(countries, 1):
        flag = country.get('flag', '')
        print(f"\n{idx}. {country['name']} {flag}")
        print(f"   Capital: {country['capital']}")
        print(f"   Continent: {country['continent']}")
        print(f"   Population: {country['population']:,}")
        print(f"   Language: {country['language']}")
    
    print("\n" + "="*80 + "\n")


def search_country(countries: List[Dict[str, Any]], country_name: str) -> None:
    """
    Search for and display information about a specific country.
    
    Args:
        countries: List of country dictionaries to search.
        country_name: Name of the country to search for.
    """
    country: Dict[str, Any] = get_country_by_name(countries, country_name)
    
    if country:
        print("\n" + "="*50)
        print(f"Country Information: {country['name']}")
        print("="*50)
        print(f"Capital: {country['capital']}")
        print(f"Continent: {country['continent']}")
        print(f"Population: {country['population']:,}")
        print(f"Language: {country['language']}")
        print("="*50 + "\n")
    else:
        print(f"\nCountry '{country_name}' not found in database.\n")


def filter_by_continent(countries: List[Dict[str, Any]], continent: str) -> None:
    """
    Display all countries from a specific continent.
    
    Args:
        countries: List of country dictionaries to filter.
        continent: Name of the continent to filter by.
    """
    filtered_countries: List[Dict[str, Any]] = get_countries_by_continent(countries, continent)
    
    if filtered_countries:
        print(f"\nCountries in {continent}:")
        print("="*50)
        for country in filtered_countries:
            print(f"  • {country['name']} (Capital: {country['capital']})")
        print("="*50 + "\n")
    else:
        print(f"\nNo countries found in {continent}.\n")


def main() -> None:
    """Main entry point for the CLI."""
    parser = argparse.ArgumentParser(
        description="Country Trivia Game - Test your knowledge about countries around the world!"
    )
    
    parser.add_argument(
        "action",
        nargs="?",
        default="quiz",
        choices=["quiz", "list", "search", "continent", "cache"],
        help="Action to perform (default: quiz)"
    )
    
    parser.add_argument(
        "--country",
        type=str,
        help="Country name to search for (use with 'search' action)"
    )
    
    parser.add_argument(
        "--continent",
        type=str,
        help="Continent to filter by (use with 'continent' action)"
    )
    
    parser.add_argument(
        "--questions",
        type=int,
        default=5,
        help="Number of questions for the quiz (default: 5)"
    )
    
    parser.add_argument(
        "--api",
        action="store_true",
        help="Use REST Countries API data (if available)"
    )
    
    parser.add_argument(
        "--cache-file",
        type=str,
        default=None,
        help="File path to cache API data (use with 'cache' action)"
    )
    
    args = parser.parse_args()
    
    try:
        # Handle cache action
        if args.action == "cache":
            try:
                from api import cache_api_data_to_file
                cache_file = args.cache_file or os.path.join(
                    os.path.dirname(__file__), '..', 'data', 'countries_api.json'
                )
                if cache_api_data_to_file(cache_file):
                    print(f"API data cached to {cache_file}")
                else:
                    print("Failed to cache API data")
                    sys.exit(1)
            except ImportError:
                print("Error: requests library not installed. Install with: pip install requests")
                sys.exit(1)
            return
        
        # Load country data
        countries_data: List[Dict[str, Any]] = load_countries_data(use_api=args.api)
        
        # Validate and filter data
        valid_countries: List[Dict[str, Any]] = [
            c for c in countries_data if validate_country_data(c)
        ]
        
        if args.action == "quiz":
            # Run interactive quiz
            num_questions: int = args.questions
            if num_questions < 1:
                print("Number of questions must be at least 1.")
                sys.exit(1)
            
            run_interactive_quiz(num_questions=num_questions)
        
        elif args.action == "list":
            # List all countries
            display_countries(valid_countries)
        
        elif args.action == "search":
            # Search for a specific country
            if not args.country:
                print("Error: --country argument required for 'search' action")
                sys.exit(1)
            
            search_country(valid_countries, args.country)
        
        elif args.action == "continent":
            # Filter by continent
            if not args.continent:
                print("Error: --continent argument required for 'continent' action")
                sys.exit(1)
            
            filter_by_continent(valid_countries, args.continent)
    
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
