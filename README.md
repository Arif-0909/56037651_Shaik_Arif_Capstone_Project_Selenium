
# Guru99 Bank – Selenium Automation Framework

## Project Overview
This project automates the Guru99 Bank web application using Python, Selenium WebDriver and Pytest.

The framework follows the Page Object Model (POM) design pattern.

## Technologies Used
- Python
- Selenium WebDriver
- Pytest
- OpenPyXL
- Python Dotenv

## Project Structure
- pages/ – Page Object classes
- tests/ – Automation test cases
- utils/ – Excel utility methods
- test_data/ – Excel test data
- conftest.py – Pytest fixtures
- requirements.txt – Dependencies
- .env.example – Configuration template

## Setup Instructions

1. Clone the repository.
2. Create a virtual environment:

   python -m venv .venv

3. Activate it:

   Windows:
   .venv\Scripts\activate

4. Install dependencies:

   pip install -r requirements.txt

5. Create the environment file:

   Copy .env.example to .env

6. Generate your own Guru99 Bank credentials.
7. Enter your User ID in Excel cell A2 and Password in B2.
8. Save the Excel file.

## Execute Tests

Run all test cases:

pytest -v

Run individual test cases:

pytest -v tests/test_tc1_login_page_title.py
pytest -v tests/test_tc2_login_page_elements.py
pytest -v tests/test_tc3_successful_login.py
pytest -v tests/test_tc4_manager_home_title.py
pytest -v tests/test_tc5_home_page_links.py

## Test Cases

1. Validate Login Page Title
2. Validate Login Page UI Elements
3. Validate Successful Login
4. Validate Manager Home Page Title
5. Validate Manager and New Customer Links

## Browser Support
Chrome and Microsoft Edge.

Configure the browser using the BROWSER variable in the .env file.

## Test Execution
All five test cases passed in the development environment.
