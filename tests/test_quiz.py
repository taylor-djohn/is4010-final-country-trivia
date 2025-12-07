"""Tests for the quiz module."""

import pytest
import sys
import os

# Import from src directory
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from quiz import CountryQuiz
from data import load_countries_data


class TestCountryQuizInit:
    """Test cases for CountryQuiz initialization."""
    
    def setup_method(self):
        """Set up test data."""
        self.valid_countries = [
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
    
    def test_quiz_init_success(self):
        """Test successful quiz initialization."""
        quiz = CountryQuiz(self.valid_countries)
        assert quiz.countries is not None
        assert len(quiz.countries) == 3
        assert quiz.score == 0
        assert quiz.total_questions == 0
    
    def test_quiz_init_no_valid_countries(self):
        """Test that ValueError is raised with no valid countries."""
        invalid_countries = [
            {'name': 'Invalid'}  # Missing required fields
        ]
        with pytest.raises(ValueError, match="No valid countries provided"):
            CountryQuiz(invalid_countries)
    
    def test_quiz_init_empty_list(self):
        """Test that ValueError is raised with empty list."""
        with pytest.raises(ValueError, match="No valid countries provided"):
            CountryQuiz([])
    
    def test_quiz_init_filters_invalid_countries(self):
        """Test that quiz filters out invalid countries."""
        mixed_countries = self.valid_countries + [{'name': 'Invalid'}]
        quiz = CountryQuiz(mixed_countries)
        assert len(quiz.countries) == 3  # Only valid countries


class TestResetQuiz:
    """Test cases for reset_quiz method."""
    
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
    
    def test_reset_quiz(self):
        """Test resetting quiz state."""
        quiz = CountryQuiz(self.countries)
        quiz.score = 5
        quiz.total_questions = 10
        
        quiz.reset_quiz()
        
        assert quiz.score == 0
        assert quiz.total_questions == 0
        assert quiz.current_question_index == 0


class TestQuestionGeneration:
    """Test cases for question generation methods."""
    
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
        self.quiz = CountryQuiz(self.countries)
    
    def test_get_capital_question(self):
        """Test capital question generation."""
        country, question, options = self.quiz.get_capital_question()
        
        assert isinstance(country, dict)
        assert 'capital' in country
        assert isinstance(question, str)
        assert 'capital' in question.lower()
        assert isinstance(options, list)
        assert len(options) >= 2  # At least 2 options (correct + 1 wrong)
        assert country['capital'] in options
    
    def test_get_continent_question(self):
        """Test continent question generation."""
        country, question, options = self.quiz.get_continent_question()
        
        assert isinstance(country, dict)
        assert 'continent' in country
        assert isinstance(question, str)
        assert 'continent' in question.lower()
        assert isinstance(options, list)
        assert len(options) >= 2  # At least 2 options (correct + 1 wrong)
        assert country['continent'] in options
    
    def test_get_language_question(self):
        """Test language question generation."""
        country, question, options = self.quiz.get_language_question()
        
        assert isinstance(country, dict)
        assert 'language' in country
        assert isinstance(question, str)
        assert 'language' in question.lower()
        assert isinstance(options, list)
        assert len(options) >= 2  # At least 2 options (correct + 1 wrong)
        assert country['language'] in options
    
    def test_get_population_question(self):
        """Test population question generation."""
        country, question, options = self.quiz.get_population_question()
        
        assert isinstance(country, dict)
        assert 'population' in country
        assert isinstance(question, str)
        assert 'population' in question.lower()
        assert isinstance(options, list)
        assert len(options) == 4
        assert any(opt in options for opt in [
            'Less than 10 million',
            '10-50 million',
            '50-100 million',
            '100-500 million',
            'More than 500 million'
        ])


class TestAskQuestion:
    """Test cases for ask_question method."""
    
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
        self.quiz = CountryQuiz(self.countries)
    
    def test_ask_question_capital(self):
        """Test asking a capital question."""
        country, question, options = self.quiz.ask_question("capital")
        assert self.quiz.total_questions == 1
        assert country['capital'] in options
    
    def test_ask_question_continent(self):
        """Test asking a continent question."""
        country, question, options = self.quiz.ask_question("continent")
        assert self.quiz.total_questions == 1
        assert country['continent'] in options
    
    def test_ask_question_language(self):
        """Test asking a language question."""
        country, question, options = self.quiz.ask_question("language")
        assert self.quiz.total_questions == 1
        assert country['language'] in options
    
    def test_ask_question_population(self):
        """Test asking a population question."""
        country, question, options = self.quiz.ask_question("population")
        assert self.quiz.total_questions == 1
        assert len(options) == 4
    
    def test_ask_question_invalid_type(self):
        """Test that invalid question type raises ValueError."""
        with pytest.raises(ValueError, match="Unknown question type"):
            self.quiz.ask_question("invalid_type")
    
    def test_ask_question_increments_total(self):
        """Test that asking questions increments total counter."""
        assert self.quiz.total_questions == 0
        self.quiz.ask_question("capital")
        assert self.quiz.total_questions == 1
        self.quiz.ask_question("continent")
        assert self.quiz.total_questions == 2


class TestCheckAnswer:
    """Test cases for check_answer method."""
    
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
        self.quiz = CountryQuiz(self.countries)
    
    def test_check_answer_capital_correct(self):
        """Test checking a correct capital answer."""
        country = self.countries[0]
        result = self.quiz.check_answer(country, "Paris", "capital")
        assert result is True
        assert self.quiz.score == 1
    
    def test_check_answer_capital_incorrect(self):
        """Test checking an incorrect capital answer."""
        country = self.countries[0]
        result = self.quiz.check_answer(country, "Tokyo", "capital")
        assert result is False
        assert self.quiz.score == 0
    
    def test_check_answer_capital_case_insensitive(self):
        """Test that capital checking is case-insensitive."""
        country = self.countries[0]
        result = self.quiz.check_answer(country, "paris", "capital")
        assert result is True
        assert self.quiz.score == 1
    
    def test_check_answer_continent_correct(self):
        """Test checking a correct continent answer."""
        country = self.countries[0]
        result = self.quiz.check_answer(country, "Europe", "continent")
        assert result is True
        assert self.quiz.score == 1
    
    def test_check_answer_language_correct(self):
        """Test checking a correct language answer."""
        country = self.countries[0]
        result = self.quiz.check_answer(country, "French", "language")
        assert result is True
        assert self.quiz.score == 1
    
    def test_check_answer_population_correct(self):
        """Test checking a correct population answer."""
        country = self.countries[0]  # Population: 67000000
        result = self.quiz.check_answer(country, "50-100 million", "population")
        assert result is True
        assert self.quiz.score == 1
    
    def test_check_answer_population_incorrect(self):
        """Test checking an incorrect population answer."""
        country = self.countries[0]  # Population: 67000000
        result = self.quiz.check_answer(country, "Less than 10 million", "population")
        assert result is False
        assert self.quiz.score == 0
    
    def test_check_answer_invalid_type(self):
        """Test that invalid question type raises ValueError."""
        country = self.countries[0]
        with pytest.raises(ValueError, match="Unknown question type"):
            self.quiz.check_answer(country, "answer", "invalid_type")
    
    def test_check_answer_multiple_correct(self):
        """Test score accumulation with multiple correct answers."""
        country = self.countries[0]
        self.quiz.check_answer(country, "Paris", "capital")
        self.quiz.check_answer(country, "Europe", "continent")
        self.quiz.check_answer(country, "French", "language")
        assert self.quiz.score == 3


class TestGetScore:
    """Test cases for get_score method."""
    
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
        self.quiz = CountryQuiz(self.countries)
    
    def test_get_score_initial(self):
        """Test initial score is zero."""
        stats = self.quiz.get_score()
        assert stats['correct'] == 0
        assert stats['total'] == 0
        assert stats['percentage'] == 0
    
    def test_get_score_after_questions(self):
        """Test score calculation after answering questions."""
        country = self.countries[0]
        self.quiz.ask_question("capital")
        self.quiz.check_answer(country, "Paris", "capital")
        
        stats = self.quiz.get_score()
        assert stats['correct'] == 1
        assert stats['total'] == 1
        assert stats['percentage'] == 100.0
    
    def test_get_score_partial(self):
        """Test partial score calculation."""
        country = self.countries[0]
        self.quiz.ask_question("capital")
        self.quiz.check_answer(country, "Paris", "capital")
        
        self.quiz.ask_question("continent")
        self.quiz.check_answer(country, "Wrong", "continent")
        
        stats = self.quiz.get_score()
        assert stats['correct'] == 1
        assert stats['total'] == 2
        assert stats['percentage'] == 50.0
    
    def test_get_score_perfect(self):
        """Test perfect score."""
        country = self.countries[0]
        
        self.quiz.ask_question("capital")
        self.quiz.check_answer(country, "Paris", "capital")
        
        self.quiz.ask_question("continent")
        self.quiz.check_answer(country, "Europe", "continent")
        
        self.quiz.ask_question("language")
        self.quiz.check_answer(country, "French", "language")
        
        stats = self.quiz.get_score()
        assert stats['correct'] == 3
        assert stats['total'] == 3
        assert stats['percentage'] == 100.0


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
