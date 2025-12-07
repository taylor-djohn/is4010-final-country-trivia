# GitHub Actions CI/CD Pipeline Documentation

## Overview
This project includes a comprehensive GitHub Actions CI/CD pipeline that automatically tests the codebase on every push to the `main` branch and on all pull requests.

## Pipeline Configuration

### Location
`.github/workflows/tests.yml`

### Triggers
The workflow runs automatically when:
- ✅ Code is pushed to the `main` branch
- ✅ A pull request is created targeting the `main` branch

### Build Matrix
The pipeline tests across multiple Python versions to ensure compatibility:
- Python 3.8
- Python 3.9
- Python 3.10
- Python 3.11
- Python 3.12

## Pipeline Steps

### 1. Checkout Repository
```yaml
- name: Checkout repository
  uses: actions/checkout@v4
```
Clones the repository code to the GitHub Actions runner.

### 2. Set Up Python
```yaml
- name: Set up Python ${{ matrix.python-version }}
  uses: actions/setup-python@v5
  with:
    python-version: ${{ matrix.python-version }}
```
Installs the specified Python version from the build matrix.

### 3. Install Dependencies
```yaml
- name: Install dependencies
  run: |
    python -m pip install --upgrade pip
    pip install pytest pytest-cov requests
```
Installs all required dependencies:
- **pytest** - Testing framework
- **pytest-cov** - Coverage reporting
- **requests** - For REST Countries API integration

### 4. Run Tests
```yaml
- name: Run tests
  run: |
    python -m pytest tests/ -v --tb=short
```
Executes all 92 tests with verbose output and short traceback format.

### 5. Run Tests with Coverage (Python 3.11 only)
```yaml
- name: Run tests with coverage
  if: matrix.python-version == '3.11'
  run: |
    python -m pytest tests/ --cov=src --cov-report=term-missing --cov-report=xml
```
Generates code coverage reports for Python 3.11 builds.

### 6. Upload Coverage Reports (Python 3.11 only)
```yaml
- name: Upload coverage reports
  if: matrix.python-version == '3.11'
  uses: codecov/codecov-action@v4
  with:
    file: ./coverage.xml
    flags: unittests
    name: codecov-umbrella
    fail_ci_if_error: false
  continue-on-error: true
```
Uploads coverage data to Codecov (optional, won't fail the build).

## Test Suite

### Total Tests: 92

#### API Tests (25 tests)
- `test_api.py` - Tests for REST Countries API integration
  - API initialization and configuration
  - All 11 endpoint methods
  - Data normalization
  - Error handling
  - File caching

#### CLI Tests (20 tests)
- `test_cli.py` - Tests for command-line interface
  - Display functions
  - Search functionality
  - Continent filtering
  - Main function with various actions

#### Data Module Tests (23 tests)
- `test_data.py` - Tests for data management
  - Loading country data
  - Data validation
  - Country lookup by name
  - Filtering by continent

#### Quiz Logic Tests (24 tests)
- `test_quiz.py` - Tests for quiz functionality
  - Quiz initialization
  - Question generation (4 types)
  - Answer checking
  - Score tracking

## Status Badge

The README includes a status badge showing the current build status:

```markdown
[![Run Tests](https://github.com/taylor-djohn/is4010-final-country-trivia/actions/workflows/tests.yml/badge.svg)](https://github.com/taylor-djohn/is4010-final-country-trivia/actions/workflows/tests.yml)
```

Badge states:
- 🟢 **Passing** - All tests passed successfully
- 🔴 **Failing** - One or more tests failed
- 🟡 **Pending** - Tests are currently running

## Viewing Results

### GitHub UI
1. Go to the repository on GitHub
2. Click on the **Actions** tab
3. Select the **Run Tests** workflow
4. View detailed logs for each Python version

### Direct Link
https://github.com/taylor-djohn/is4010-final-country-trivia/actions

## Local Testing

Before pushing to GitHub, run tests locally:

```bash
# Run all tests
python -m pytest tests/ -v

# Run with coverage
python -m pytest tests/ --cov=src --cov-report=term-missing

# Run specific test file
python -m pytest tests/test_api.py -v
```

## Requirements

All dependencies are listed in `requirements.txt`:
```
requests>=2.31.0
pytest>=7.4.0
pytest-cov>=4.1.0
```

Install with:
```bash
pip install -r requirements.txt
```

## Troubleshooting

### Test Failures
If tests fail in CI/CD:
1. Check the Actions tab for detailed error logs
2. Run tests locally to reproduce the issue
3. Fix the failing tests
4. Push the changes to trigger a new build

### Dependency Issues
If dependency installation fails:
1. Check `requirements.txt` for correct versions
2. Ensure Python version compatibility
3. Update dependencies if needed

### Coverage Issues
Coverage reporting is optional and won't fail the build. If coverage upload fails:
- Check Codecov configuration
- Verify the coverage.xml file is generated
- Ensure Codecov token is set (if using private repo)

## Best Practices

### Before Pushing
1. ✅ Run all tests locally: `pytest tests/ -v`
2. ✅ Ensure all tests pass
3. ✅ Check code coverage: `pytest tests/ --cov=src`
4. ✅ Review changes carefully

### After Pushing
1. ✅ Monitor the Actions tab for build status
2. ✅ Check the status badge in README
3. ✅ Review test logs if any failures occur
4. ✅ Fix issues promptly

### Pull Requests
1. ✅ All tests must pass before merging
2. ✅ Review coverage reports
3. ✅ Ensure new features include tests
4. ✅ Update documentation as needed

## Performance

The CI/CD pipeline typically completes in:
- **Per Python version**: ~30-60 seconds
- **Total (5 versions)**: ~2-5 minutes

Fast execution ensures quick feedback on code changes.

## Future Enhancements

Possible improvements:
- Add linting (flake8, pylint, black)
- Add type checking (mypy)
- Add security scanning (bandit)
- Deploy to PyPI on version tags
- Add integration tests with live API
- Implement scheduled tests (daily/weekly)
- Add performance benchmarks

## Compliance

This CI/CD pipeline meets all project requirements:
- ✅ Located in `.github/workflows/` directory
- ✅ Named `tests.yml`
- ✅ Runs automatically on every push to `main`
- ✅ Executes all tests (92 total)
- ✅ Reports pass/fail status clearly
- ✅ All tests pass in final submission

## Support

For issues with the CI/CD pipeline:
1. Check GitHub Actions documentation
2. Review workflow logs in the Actions tab
3. Ensure all dependencies are properly installed
4. Verify Python version compatibility

---

**Last Updated**: December 7, 2025
**Pipeline Status**: ✅ All Tests Passing (92/92)
