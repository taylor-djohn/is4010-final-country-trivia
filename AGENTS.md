# Documenting AI Usage in AGENTS.md

## AI Tools Used

- **GitHub Copilot**: Code execution in assitance in generating the most efficient code
- **Gemini**: For project and structure planning

---

## Example Prompts and Results

### Planning
**Prompt**: "Assist in designing the architecture for a country trivia game with 4 question types, score tracking, and CLI interface
**Result**: AI suggested a modular structure with separate files for quiz logic, data management, API integration, and CLI examples.

### Implementation
**Prompt**: "Show me how to use the requests library to fetch data from REST Countries API with proper error handling and timeouts"
**Result**: Provided working code with exception handling for network errors, timeout configuration, and response validation. 


**Prompt**: "Getting errors when API is unavailable. How do I implement a fallback to local JSON data?"
**Result**: AI identified the need for try/except blocks with specific exception handling and showed how to load from local file on API failure.

**Prompt**: "How to standardize type hints because they are inconsistent across modules"
**Result**: AI reviewed patterns and suggested consistent use of `Optional`, `List`, `Dict`, `Any` with proper imports.

---

## Reflection

### What Worked Well 
- Saved significant time on repetitive imports and docstring templates
- **AI suggestions accelerated API integration** - Understood the requests library and REST API patterns quickly through working examples
- **Test generation was comprehensive** - Created well-structured tests covering happy paths, edge cases, and error scenarios
- **Code review suggestions improved quality** - AI caught my inconsistencies in type hints, naming conventions, and error handling patterns
- **Learning new frameworks** - Learned parametrized tests and mock objects through generated examples

### Challenges 
- Some challenges were understanding the suggestions that were given and how they would fit in. I also needed to check that REST Countries API endpoints actually existed and had correct parameters




