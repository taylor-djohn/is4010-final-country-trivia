"""Quiz module for country trivia game."""

import random
from typing import List, Dict, Any, Tuple
from data import load_countries_data, validate_country_data


class CountryQuiz:
    """A class to manage country trivia quiz functionality."""
    
    def __init__(self, countries_data: List[Dict[str, Any]]):
        """
        Initialize the quiz with country data.
        
        Args:
            countries_data: List of country dictionaries with required fields.
        
        Raises:
            ValueError: If no valid countries are provided.
        """
        # Validate all countries have required fields
        valid_countries = [c for c in countries_data if validate_country_data(c)]
        
        if not valid_countries:
            raise ValueError("No valid countries provided for quiz")
        
        self.countries: List[Dict[str, Any]] = valid_countries
        self.score: int = 0
        self.total_questions: int = 0
        self.current_question_index: int = 0
    
    def reset_quiz(self) -> None:
        """Reset quiz score and question counter."""
        self.score = 0
        self.total_questions = 0
        self.current_question_index = 0
    
    def get_capital_question(self) -> Tuple[Dict[str, Any], str, List[str]]:
        """
        Generate a capital identification question.
        
        Returns:
            Tuple containing:
                - country: The country dictionary
                - question: The question string
                - options: List of answer options (correct answer is first)
        """
        # Select a random country
        country: Dict[str, Any] = random.choice(self.countries)
        correct_answer: str = country['capital']
        
        # Generate wrong answers from other countries
        other_countries: List[Dict[str, Any]] = [c for c in self.countries if c != country]
        wrong_answers: List[str] = random.sample(
            [c['capital'] for c in other_countries],
            min(3, len(other_countries))
        )
        
        # Create options with correct answer
        options: List[str] = [correct_answer] + wrong_answers
        random.shuffle(options)
        
        question: str = f"What is the capital of {country['name']}?"
        
        return country, question, options
    
    def get_continent_question(self) -> Tuple[Dict[str, Any], str, List[str]]:
        """
        Generate a continent identification question.
        
        Returns:
            Tuple containing:
                - country: The country dictionary
                - question: The question string
                - options: List of answer options (correct answer is first)
        """
        country: Dict[str, Any] = random.choice(self.countries)
        correct_answer: str = country['continent']
        
        # Get unique continents from all countries
        all_continents: List[str] = list(set(c['continent'] for c in self.countries))
        
        # Get wrong answers
        wrong_answers: List[str] = [
            c for c in all_continents if c != correct_answer
        ]
        wrong_answers = random.sample(wrong_answers, min(3, len(wrong_answers)))
        
        # Create options
        options: List[str] = [correct_answer] + wrong_answers
        random.shuffle(options)
        
        question: str = f"Which continent is {country['name']} located in?"
        
        return country, question, options
    
    def get_language_question(self) -> Tuple[Dict[str, Any], str, List[str]]:
        """
        Generate a language identification question.
        
        Returns:
            Tuple containing:
                - country: The country dictionary
                - question: The question string
                - options: List of answer options (correct answer is first)
        """
        country: Dict[str, Any] = random.choice(self.countries)
        correct_answer: str = country['language']
        
        # Generate wrong answers from other countries
        other_countries: List[Dict[str, Any]] = [c for c in self.countries if c != country]
        wrong_answers: List[str] = random.sample(
            [c['language'] for c in other_countries],
            min(3, len(other_countries))
        )
        
        # Create options
        options: List[str] = [correct_answer] + wrong_answers
        random.shuffle(options)
        
        question: str = f"What is the primary language spoken in {country['name']}?"
        
        return country, question, options
    
    def get_population_question(self) -> Tuple[Dict[str, Any], str, List[str]]:
        """
        Generate a population range question.
        
        Returns:
            Tuple containing:
                - country: The country dictionary
                - question: The question string
                - options: List of answer options (correct answer is first)
        """
        country: Dict[str, Any] = random.choice(self.countries)
        population: int = country['population']
        
        # Create population range for correct answer
        def get_population_range(pop: int) -> str:
            """Convert population to a range string."""
            if pop < 10_000_000:
                return "Less than 10 million"
            elif pop < 50_000_000:
                return "10-50 million"
            elif pop < 100_000_000:
                return "50-100 million"
            elif pop < 500_000_000:
                return "100-500 million"
            else:
                return "More than 500 million"
        
        correct_answer: str = get_population_range(population)
        
        # Create other population ranges as wrong answers
        all_ranges: List[str] = [
            "Less than 10 million",
            "10-50 million",
            "50-100 million",
            "100-500 million",
            "More than 500 million"
        ]
        
        wrong_answers: List[str] = [r for r in all_ranges if r != correct_answer]
        wrong_answers = random.sample(wrong_answers, min(3, len(wrong_answers)))
        
        # Create options
        options: List[str] = [correct_answer] + wrong_answers
        random.shuffle(options)
        
        question: str = f"What is the population range of {country['name']}?"
        
        return country, question, options
    
    def ask_question(
        self,
        question_type: str = "capital"
    ) -> Tuple[Dict[str, Any], str, List[str]]:
        """
        Ask a question based on the specified type.
        
        Args:
            question_type: Type of question - "capital", "continent", "language", or "population"
        
        Returns:
            Tuple containing the country, question string, and answer options.
        
        Raises:
            ValueError: If question type is not recognized.
        """
        question_methods = {
            "capital": self.get_capital_question,
            "continent": self.get_continent_question,
            "language": self.get_language_question,
            "population": self.get_population_question
        }
        
        if question_type not in question_methods:
            raise ValueError(f"Unknown question type: {question_type}")
        
        self.total_questions += 1
        return question_methods[question_type]()
    
    def check_answer(
        self,
        country: Dict[str, Any],
        user_answer: str,
        question_type: str
    ) -> bool:
        """
        Check if the user's answer is correct.
        
        Args:
            country: The country dictionary from the question.
            user_answer: The user's answer choice.
            question_type: Type of question - "capital", "continent", "language", or "population"
        
        Returns:
            True if answer is correct, False otherwise.
        
        Raises:
            ValueError: If question type is not recognized.
        """
        answer_map = {
            "capital": "capital",
            "continent": "continent",
            "language": "language",
            "population": None  # Special handling for population
        }
        
        if question_type not in answer_map:
            raise ValueError(f"Unknown question type: {question_type}")
        
        if question_type == "population":
            # Get the population range for the country
            population: int = country['population']
            if population < 10_000_000:
                correct_answer = "Less than 10 million"
            elif population < 50_000_000:
                correct_answer = "10-50 million"
            elif population < 100_000_000:
                correct_answer = "50-100 million"
            elif population < 500_000_000:
                correct_answer = "100-500 million"
            else:
                correct_answer = "More than 500 million"
        else:
            correct_answer: str = country[answer_map[question_type]]
        
        is_correct: bool = user_answer.lower() == correct_answer.lower()
        
        if is_correct:
            self.score += 1
        
        return is_correct
    
    def get_score(self) -> Dict[str, Any]:
        """
        Get current quiz statistics.
        
        Returns:
            Dictionary containing score information.
        """
        percentage: float = (self.score / self.total_questions * 100) if self.total_questions > 0 else 0
        
        return {
            "correct": self.score,
            "total": self.total_questions,
            "percentage": round(percentage, 2)
        }


def run_interactive_quiz(num_questions: int = 5) -> None:
    """
    Run an interactive quiz session.
    
    Args:
        num_questions: Number of questions to ask in the quiz.
    """
    try:
        # Load country data
        countries_data: List[Dict[str, Any]] = load_countries_data()
        
        # Initialize quiz
        quiz: CountryQuiz = CountryQuiz(countries_data)
        quiz.reset_quiz()
        
        # Question types to rotate through
        question_types: List[str] = ["capital", "continent", "language", "population"]
        
        print("\n" + "="*50)
        print("Welcome to Country Trivia Quiz!")
        print("="*50 + "\n")
        
        # Ask questions
        for i in range(num_questions):
            # Select question type
            question_type: str = question_types[i % len(question_types)]
            
            # Get question
            country, question, options = quiz.ask_question(question_type)
            
            # Display question
            print(f"\nQuestion {i + 1}/{num_questions}")
            print(f"{question}")
            for idx, option in enumerate(options, 1):
                print(f"  {idx}. {option}")
            
            # Get user answer
            while True:
                try:
                    user_choice: int = int(input("\nEnter your answer (1-4): "))
                    if 1 <= user_choice <= len(options):
                        break
                    print("Please enter a valid option (1-4)")
                except ValueError:
                    print("Please enter a number")
            
            user_answer: str = options[user_choice - 1]
            
            # Check answer
            is_correct: bool = quiz.check_answer(country, user_answer, question_type)
            
            if is_correct:
                print("✓ Correct!")
            else:
                # Determine correct answer
                if question_type == "population":
                    population = country['population']
                    if population < 10_000_000:
                        correct = "Less than 10 million"
                    elif population < 50_000_000:
                        correct = "10-50 million"
                    elif population < 100_000_000:
                        correct = "50-100 million"
                    elif population < 500_000_000:
                        correct = "100-500 million"
                    else:
                        correct = "More than 500 million"
                else:
                    correct = country[question_type]
                
                print(f"✗ Incorrect. The correct answer is: {correct}")
        
        # Display final score
        stats: Dict[str, Any] = quiz.get_score()
        print("\n" + "="*50)
        print("Quiz Complete!")
        print("="*50)
        print(f"Correct Answers: {stats['correct']}/{stats['total']}")
        print(f"Percentage: {stats['percentage']}%")
        print("="*50 + "\n")
    
    except FileNotFoundError as e:
        print(f"Error: {e}")
    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    run_interactive_quiz(num_questions=5)
