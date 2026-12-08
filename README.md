<p align="center">
  <img src="./fitplanner-logo.png" alt="FitPlanner Logo" width="220">
</p>

# FitPlanner — AI Workout & Meal Planner

A bilingual Generative AI application that creates personalized weekly workout and meal plans using the OpenAI Responses API and Gradio. Developed as a course project to explore practical LLM integration, prompt engineering, and structured content generation.

[Watch the demo video](https://drive.google.com/file/d/1d0ANSDedrK_zDsU9sUkLWPCmxKOhc88F/view?usp=sharing)

## Features

- Personalized workout and meal plans based on user profile, fitness goals, experience and dietary preferences.
- Configurable training frequency (3–6 days per week).
- English and Arabic output with RTL interface support.
- Local BMI calculation and BMI-based reference weight range.
- JSON-oriented prompt design, response parsing and error handling.

## Technology stack

| Layer | Technology |
| --- | --- |
| Language | Python 3 |
| LLM | GPT-4.1-mini |
| Integration | OpenAI Responses API |
| Interface | Gradio |
| Development environment | Google Colab |
| Version control | Git / GitHub |

## Architecture

```mermaid
flowchart TD
    A[Gradio user interface] --> B[Python input validation]
    B --> C[Local BMI calculation]
    B --> D[Structured prompt construction]
    D --> E[OpenAI Responses API]
    E --> F[JSON parsing and formatting]
    C --> G[Results interface]
    F --> G
```

## AI implementation

The prompt requests JSON-only responses, consistent English field names, localized content, and the selected number of training days. Python post-processing parses the response and formats the plan for display. The refactored implementation uses OpenAI Responses API structured parsing with Pydantic and additional checks for workout day count and basic plan completeness. Live API compatibility remains to be tested.

Example response structure (illustrative excerpt):

```json
{
  "weekly_workout": [
    {
      "day": "Monday",
      "focus": "Full body",
      "exercises": [
        {"name": "Squats", "sets": 3, "reps": "10-12"}
      ],
      "notes": "Warm up properly"
    }
  ],
  "weekly_meals": [
    {
      "day": "Monday",
      "meal": "Breakfast",
      "description": "Meal description",
      "approx_calories": 350
    }
  ],
  "disclaimers": ["Not medical advice", "Consult a professional"]
}
```

## Running locally

Requires Python 3.11 and an OpenAI API key.

```bash
git clone https://github.com/FMD94/FitPlanner-AI-Workout-Meal-Planner.git
cd FitPlanner-AI-Workout-Meal-Planner
git checkout improve/portfolio-readme
python -m venv .venv
# Activate the virtual environment for your operating system.
python -m pip install -r requirements.txt
```

Copy .env.example to .env and set OPENAI_API_KEY locally. Never commit this file.

```bash
python app.py
```

Open http://127.0.0.1:7860.

## Testing

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

Tests use mocked API responses. GitHub Actions is configured to run tests on pushes and pull requests. Live API behavior has not yet been verified.

## Docker and cloud readiness

```bash
docker build -t fitplanner .
docker run --rm -p 8080:8080 --env-file .env fitplanner
```

Open http://localhost:8080. The container is configured for Cloud Run's PORT environment variable. For deployment, use an authenticated Cloud Run service and inject OPENAI_API_KEY from Secret Manager. Configure appropriate access controls and usage limits before exposing an API-backed application publicly.

Docker build and live cloud deployment have not yet been verified.

## Limitations and responsible AI

- Generated plans are informational, not medical advice or individualized clinical guidance.
- Calorie estimates and AI-generated recommendations may be inaccurate.
- BMI is a screening measure and does not establish an individual's ideal weight or health status.
- Model responses may vary and require validation.
- Internet access and an OpenAI API key are required.

## Roadmap

- Expand validation coverage and verify live API integration.
- Verify local installation and container builds.
- PDF export and saved plans.
- Improved mobile experience and standalone cloud deployment.

## Author

Faten Mohammed Aldawood — [Portfolio](https://fatenaldawood.com)
