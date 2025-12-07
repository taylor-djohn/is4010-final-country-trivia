"""Tests for the CLI module."""

import pytest
import sys
import os
from io import StringIO
from unittest.mock import patch, MagicMock

# Import from src directory
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from cli import (
    display_countries,
    search_country,
    filter_by_continent,
    main
)


class TestDisplayCountries:
    """Test cases for display_countries function."""
    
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
            }
        ]
    
    def test_display_countries_output(self, capsys):
        """Test that display_countries outputs country information."""
        display_countries(self.countries)
        captured = capsys.readouterr()
        
        assert 'France' in captured.out
        assert 'Paris' in captured.out
        assert 'Japan' in captured.out
        assert 'Tokyo' in captured.out
        assert 'Europe' in captured.out
        assert 'Asia' in captured.out
    
    def test_display_countries_empty_list(self, capsys):
        """Test display with empty countries list."""
        display_countries([])
        captured = capsys.readouterr()
        
        assert 'No countries available' in captured.out
    
    def test_display_countries_count(self, capsys):
        """Test that country count is displayed."""
        display_countries(self.countries)
        captured = capsys.readouterr()
        
        assert '2 total' in captured.out
    
    def test_display_countries_population_formatted(self, capsys):
        """Test that population is displayed with formatting."""
        display_countries(self.countries)
        captured = capsys.readouterr()
        
        assert '67,000,000' in captured.out
        assert '125,000,000' in captured.out


class TestSearchCountry:
    """Test cases for search_country function."""
    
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
            }
        ]
    
    def test_search_country_found(self, capsys):
        """Test searching for an existing country."""
        search_country(self.countries, 'France')
        captured = capsys.readouterr()
        
        assert 'France' in captured.out
        assert 'Paris' in captured.out
        assert 'Europe' in captured.out
    
    def test_search_country_not_found(self, capsys):
        """Test searching for a non-existent country."""
        search_country(self.countries, 'NonExistent')
        captured = capsys.readouterr()
        
        assert 'not found' in captured.out
    
    def test_search_country_case_insensitive(self, capsys):
        """Test that search is case-insensitive."""
        search_country(self.countries, 'france')
        captured = capsys.readouterr()
        
        assert 'France' in captured.out
        assert 'Paris' in captured.out
    
    def test_search_country_displays_all_info(self, capsys):
        """Test that all country information is displayed."""
        search_country(self.countries, 'Japan')
        captured = capsys.readouterr()
        
        assert 'Japan' in captured.out
        assert 'Tokyo' in captured.out
        assert 'Asia' in captured.out
        assert 'Japanese' in captured.out
        assert '125,000,000' in captured.out


class TestFilterByContinent:
    """Test cases for filter_by_continent function."""
    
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
            }
        ]
    
    def test_filter_by_continent_single(self, capsys):
        """Test filtering for continent with one country."""
        filter_by_continent(self.countries, 'Asia')
        captured = capsys.readouterr()
        
        assert 'Asia' in captured.out
        assert 'Japan' in captured.out
        assert 'Tokyo' in captured.out
    
    def test_filter_by_continent_multiple(self, capsys):
        """Test filtering for continent with multiple countries."""
        filter_by_continent(self.countries, 'Europe')
        captured = capsys.readouterr()
        
        assert 'Europe' in captured.out
        assert 'France' in captured.out
        assert 'Germany' in captured.out
        assert 'Paris' in captured.out
        assert 'Berlin' in captured.out
    
    def test_filter_by_continent_case_insensitive(self, capsys):
        """Test that continent filtering is case-insensitive."""
        filter_by_continent(self.countries, 'europe')
        captured = capsys.readouterr()
        
        assert 'europe' in captured.out.lower()
        assert 'France' in captured.out
    
    def test_filter_by_continent_not_found(self, capsys):
        """Test filtering for non-existent continent."""
        filter_by_continent(self.countries, 'Atlantis')
        captured = capsys.readouterr()
        
        assert 'not found' in captured.out or 'No countries' in captured.out


class TestMainFunction:
    """Test cases for main CLI function."""
    
    def test_main_default_action_quiz(self):
        """Test main with default quiz action."""
        test_args = ['cli.py']
        with patch('sys.argv', test_args):
            with patch('cli.run_interactive_quiz') as mock_quiz:
                with patch('cli.load_countries_data') as mock_load:
                    mock_load.return_value = [
                        {
                            'name': 'France',
                            'capital': 'Paris',
                            'continent': 'Europe',
                            'population': 67000000,
                            'language': 'French'
                        }
                    ]
                    try:
                        main()
                    except SystemExit:
                        pass
                    mock_quiz.assert_called_once()
    
    def test_main_list_action(self):
        """Test main with list action."""
        test_args = ['cli.py', 'list']
        with patch('sys.argv', test_args):
            with patch('cli.display_countries') as mock_display:
                with patch('cli.load_countries_data') as mock_load:
                    mock_load.return_value = [
                        {
                            'name': 'France',
                            'capital': 'Paris',
                            'continent': 'Europe',
                            'population': 67000000,
                            'language': 'French'
                        }
                    ]
                    try:
                        main()
                    except SystemExit:
                        pass
                    mock_display.assert_called_once()
    
    def test_main_search_action_with_country(self):
        """Test main with search action and country name."""
        test_args = ['cli.py', 'search', '--country', 'France']
        with patch('sys.argv', test_args):
            with patch('cli.search_country') as mock_search:
                with patch('cli.load_countries_data') as mock_load:
                    mock_load.return_value = [
                        {
                            'name': 'France',
                            'capital': 'Paris',
                            'continent': 'Europe',
                            'population': 67000000,
                            'language': 'French'
                        }
                    ]
                    try:
                        main()
                    except SystemExit:
                        pass
                    mock_search.assert_called_once()
    
    def test_main_search_action_without_country(self):
        """Test main with search action but no country specified."""
        test_args = ['cli.py', 'search']
        with patch('sys.argv', test_args):
            with patch('cli.load_countries_data') as mock_load:
                mock_load.return_value = [
                    {
                        'name': 'France',
                        'capital': 'Paris',
                        'continent': 'Europe',
                        'population': 67000000,
                        'language': 'French'
                    }
                ]
                with pytest.raises(SystemExit):
                    main()
    
    def test_main_continent_action_with_continent(self):
        """Test main with continent action and continent name."""
        test_args = ['cli.py', 'continent', '--continent', 'Europe']
        with patch('sys.argv', test_args):
            with patch('cli.filter_by_continent') as mock_filter:
                with patch('cli.load_countries_data') as mock_load:
                    mock_load.return_value = [
                        {
                            'name': 'France',
                            'capital': 'Paris',
                            'continent': 'Europe',
                            'population': 67000000,
                            'language': 'French'
                        }
                    ]
                    try:
                        main()
                    except SystemExit:
                        pass
                    mock_filter.assert_called_once()
    
    def test_main_custom_question_count(self):
        """Test main with custom question count."""
        test_args = ['cli.py', 'quiz', '--questions', '10']
        with patch('sys.argv', test_args):
            with patch('cli.run_interactive_quiz') as mock_quiz:
                with patch('cli.load_countries_data') as mock_load:
                    mock_load.return_value = [
                        {
                            'name': 'France',
                            'capital': 'Paris',
                            'continent': 'Europe',
                            'population': 67000000,
                            'language': 'French'
                        }
                    ]
                    try:
                        main()
                    except SystemExit:
                        pass
                    mock_quiz.assert_called_once_with(num_questions=10)
    
    def test_main_file_not_found_error(self):
        """Test main handles FileNotFoundError gracefully."""
        test_args = ['cli.py']
        with patch('sys.argv', test_args):
            with patch('cli.load_countries_data') as mock_load:
                mock_load.side_effect = FileNotFoundError("File not found")
                with pytest.raises(SystemExit):
                    main()
    
    def test_main_value_error(self):
        """Test main handles ValueError gracefully."""
        test_args = ['cli.py']
        with patch('sys.argv', test_args):
            with patch('cli.load_countries_data') as mock_load:
                mock_load.side_effect = ValueError("Invalid data")
                with pytest.raises(SystemExit):
                    main()


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
