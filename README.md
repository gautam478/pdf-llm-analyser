# PDF LLM Analyser

A document intelligence system that extracts structured data from PDF files and generates AI-powered insights using a Large Language Model (LLM).

## Features
- Extract text from PDF using PyMuPDF
- Regex-based structured data extraction
- JSON data formatting
- LLM-powered review summarization
- Flask-based web interface

## Tech Stack
- Python
- Flask
- PyMuPDF
- Regex
- Ollama (LLM)
- HTML & CSS

## Installation

1. Clone the repository:
   git clone https://github.com/gautam478/pdf-llm-analyser.git

2. Create virtual environment:
   python3 -m venv venv
   source venv/bin/activate

3. Install dependencies:
   pip install -r requirements.txt

4. Run the app:
   python app.py

## Project Structure
- app.py → Backend server
- aquato.py → PDF processing & LLM logic
- templates/ → HTML files
- static/ → CSS files

