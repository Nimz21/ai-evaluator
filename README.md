# AI-Powered Online Class Evaluator

An AI-powered application that evaluates online class recordings for teaching quality using video analysis, transcript evaluation, and predefined assessment criteria.

## Features

- Upload a class recording and VTT transcript.
- AI-powered evaluation using Google Gemini.
- Evaluate teaching quality against predefined criteria.
- Evidence-based scoring with timestamps and observations.
- Individual criterion evaluation and overall class rating.
- Structured evaluation results.

## Tech Stack

- Python
- Streamlit
- Google Gemini API
- Pydantic
- FFmpeg

## Installation

1. Clone the repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   cd ai-evaluator
   ```

2. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

3. Activate it:

   ```bash
   # Windows
   venv\Scripts\activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Configure your Gemini API key in the `.env` file:

   ```env
   GEMINI_API_KEY=your_api_key
   ```

6. Run the application:

   ```bash
   streamlit run app.py
   ```

## Usage

1. Upload an online class recording.
2. Provide the corresponding VTT transcript.
3. Start the evaluation.
4. Review individual criterion scores, supporting evidence, and the overall class rating.

## Security

API keys and sensitive configuration files should never be committed to the repository.

## Project Purpose

Developed AI-powered assessment of online teaching quality using structured,evidence-based evaluation.