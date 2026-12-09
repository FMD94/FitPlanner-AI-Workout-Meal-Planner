<p align="center">
  <img src="./fitplanner-logo.png" alt="FitPlanner Logo" width="220">
</p>

# FitPlanner — AI Workout & Meal Planner

A bilingual Generative AI application that creates personalized weekly workout and meal plans using the OpenAI Responses API and Gradio. Originally developed as a course project, FitPlanner has evolved into a modular, containerized AI application deployed on Google Cloud Run.

**Deployment status:** Private Cloud Run service; English and Arabic plan generation manually tested successfully. Public demo access is not enabled.

[Watch the demo video](https://drive.google.com/file/d/1d0ANSDedrK_zDsU9sUkLWPCmxKOhc88F/view?usp=sharing)

## Features

- Personalized workout and meal plans based on user profile, fitness goals, experience and dietary preferences.
- Configurable training frequency (3–6 days per week).
- English and Arabic output with RTL interface support.
- Local BMI calculation and BMI-based reference weight range.
- Structured LLM outputs with Pydantic validation and error handling.

## Technology stack

| Layer | Technology |
| --- | --- |
| Language | Python 3 |
| LLM | GPT-4.1-mini |
| Integration | OpenAI Responses API |
| Interface | Gradio |
| Validation | Pydantic |
| Testing / CI | Pytest / GitHub Actions |
| Containerization | Docker |
| Container registry | Google Artifact Registry |
| Hosting | Google Cloud Run |
| Security | IAM / Secret Manager |
| Version control | Git / GitHub |

## Architecture

```mermaid
flowchart TD
    A[Gradio user interface] --> B[Python input validation]
    B --> C[Local BMI calculation]
    B --> D[Structured prompt construction]
    D --> E[OpenAI Responses API]
    E --> F[Pydantic structured parsing and plan checks]
    C --> G[Results interface]
    F --> G
```

## AI implementation

The prompt requests JSON-only responses, consistent English field names, localized content, and the selected number of training days. Python post-processing parses the response and formats the plan for display. The refactored implementation uses OpenAI Responses API structured parsing with Pydantic and additional checks for workout day count and basic plan completeness. Live API generation was manually tested in both English and Arabic after cloud deployment.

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

Tests use mocked API responses. GitHub Actions is configured to run tests on pushes and pull requests. Live API generation was also manually tested in both supported languages on Cloud Run. Mocked tests do not measure clinical accuracy or model quality.

## Docker and cloud deployment

```bash
docker build -t fitplanner .
docker run --rm -p 8080:8080 --env-file .env fitplanner
```

Open http://localhost:8080. The container is configured for Cloud Run's PORT environment variable. For deployment, use an authenticated Cloud Run service and inject OPENAI_API_KEY from Secret Manager. Configure appropriate access controls and usage limits before exposing an API-backed application publicly.

The Docker image was built and tested locally, pushed to Artifact Registry, and deployed to Cloud Run in us-central1.

### Cloud architecture

```mermaid
flowchart TD
    A[GitHub source] --> B[Local Docker build]
    A --> C[GitHub Actions tests]
    B --> D[Artifact Registry]
    D --> E[Cloud Run container]
    F[Authorized user] --> G[Authenticated CLI proxy]
    G --> E
    H[Runtime service account] -->|Secret accessor IAM role| I[Secret Manager]
    I -->|API key injected at startup| E
    E --> J[OpenAI Responses API]
```

### Deployment configuration

| Setting | Value |
| --- | --- |
| Region | us-central1 |
| CPU / memory | 1 vCPU / 512 MiB |
| Instance limits | 0 minimum / 1 maximum |
| Container port | 8080 |
| Request timeout | 300 seconds |
| Access | Authenticated only |
| Credentials | Secret Manager, dedicated runtime service account |

### Accessing the private deployment

Authorized users with Google Cloud CLI credentials and Cloud Run Invoker permission can run:

```bash
gcloud run services proxy fitplanner --region=us-central1 --project=YOUR_PROJECT_ID --port=8081
```

Open http://127.0.0.1:8081 while the proxy is running. Direct unauthenticated requests are expected to be rejected.

### Verification

- Local application and Docker container: manually tested.
- Cloud Run application: accessed through the authenticated proxy.
- English and Arabic workout and meal plan generation: manually tested successfully.

Public access, load testing, and billing alert configuration are not yet verified. Cloud and OpenAI usage may incur charges.

## Limitations and responsible AI

- Generated plans are informational, not medical advice or individualized clinical guidance.
- Calorie estimates and AI-generated recommendations may be inaccurate.
- BMI is a screening measure and does not establish an individual's ideal weight or health status.
- Model responses may vary and require validation.
- Internet access and an OpenAI API key are required.

## Roadmap

- Expand validation coverage and evaluate generated plan quality.
- Configure billing alerts and controlled recruiter demo access.
- PDF export and saved plans.
- Improve mobile experience and perform load testing.

## Author

Faten Mohammed Aldawood — [Portfolio](https://fatenaldawood.com)
