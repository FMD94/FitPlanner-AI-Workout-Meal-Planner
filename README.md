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

The prompt requests JSON-only responses, consistent English field names, localized content, and the selected number of training days. Python post-processing parses the response and formats the plan for display. Prompt-based constraints are not equivalent to API-enforced structured outputs or formal schema validation.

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

## Running the project

The documented development environment is Google Colab. The demo video above shows the application workflow.

Install the required libraries in a notebook:

```bash
pip install openai gradio
```

Configure your own OpenAI API key securely using an environment variable or Colab Secrets. Never commit API keys to GitHub. Run the application notebook cells when the source notebook is available.

A standalone local entry point and pinned dependency file have not yet been verified in this repository.

## Limitations and responsible AI

- Generated plans are informational, not medical advice or individualized clinical guidance.
- Calorie estimates and AI-generated recommendations may be inaccurate.
- BMI is a screening measure and does not establish an individual's ideal weight or health status.
- Model responses may vary and require validation.
- Internet access and an OpenAI API key are required.

## Roadmap

- Formal response schema validation and automated tests.
- Reproducible local setup and modular Python application structure.
- PDF export and saved plans.
- Improved mobile experience and standalone cloud deployment.

## Author

Faten Mohammed Aldawood — [Portfolio](https://fatenaldawood.com)
