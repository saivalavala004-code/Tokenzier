# Autotokenizer

Small utility to count tokens using Google Gemini API.

## Overview
Autotokenizer.py uses Google Gemini API to count tokens in input text.

## Requirements
- Python 3.8+
- google-genai
- python-dotenv

Install:
pip install google-genai python-dotenv

Set your GEMINI_API_KEY in a .env file.

## Usage
Run the script and enter text when prompted:
python src/Autotokenizer.py

By default the script uses "gemini-1.5-flash".

## Output
- Token count: number of tokens in the input text

## Notes
- Requires a valid Gemini API key.
- Gemini API does not provide individual token visualization, only count.

## License
MIT