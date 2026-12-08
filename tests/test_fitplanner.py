from types import SimpleNamespace
from unittest.mock import Mock
import pytest
from pydantic import ValidationError
from fitplanner.health import calculate_bmi
from fitplanner.schemas import Profile, Plan
from fitplanner.ai_engine import generate_plan
from fitplanner.prompts import build_prompt

@pytest.fixture
def profile():
    return Profile(language="English", gender="Female", age=30,
                   height_cm=170.5, weight_kg=70.5, goal="Maintain",
                   training_days=3, experience="Beginner",
                   diet_preference="No restriction")

@pytest.fixture
def plan():
    return Plan(weekly_workout=[
        {"day": day, "focus": "Full body", "exercises": [
            {"name": "Squat", "sets": 3, "reps": "10"}], "notes": "Warm up"}
        for day in ["Monday", "Wednesday", "Friday"]],
        weekly_meals=[{"day": "Monday", "meal": "Breakfast",
                       "description": "Oats", "approx_calories": 350}],
        disclaimers=["Educational only"])

def test_bmi_decimal():
    bmi, low, high = calculate_bmi(170.5, 70.5)
    assert bmi == round(70.5 / 1.705**2, 2)
    assert low < high

@pytest.mark.parametrize("height,weight", [(0,70), (170,-1), (float("nan"),70)])
def test_invalid_bmi(height, weight):
    with pytest.raises(ValueError):
        calculate_bmi(height, weight)

@pytest.mark.parametrize("field,value", [("age",17), ("training_days",7),
    ("height_cm",0), ("weight_kg",float("inf"))])
def test_invalid_profile(profile, field, value):
    data = profile.model_dump()
    data[field] = value
    with pytest.raises(ValidationError):
        Profile.model_validate(data)

def test_arabic_prompt(profile):
    assert "Modern Standard Arabic" in build_prompt(profile.model_copy(update={"language":"العربية"}))

def test_mock_generation(profile, plan):
    client = Mock()
    client.responses.parse.return_value = SimpleNamespace(status="completed", output_parsed=plan)
    assert generate_plan(profile, client) == plan
    assert client.responses.parse.call_args.kwargs["model"] == "gpt-4.1-mini"

def test_wrong_day_count(profile, plan):
    client = Mock()
    client.responses.parse.return_value = SimpleNamespace(status="completed", output_parsed=plan)
    with pytest.raises(ValueError):
        generate_plan(profile.model_copy(update={"training_days":4}), client)

def test_incomplete_response(profile):
    client = Mock()
    client.responses.parse.return_value = SimpleNamespace(status="incomplete", output_parsed=None)
    with pytest.raises(ValueError):
        generate_plan(profile, client)

def test_missing_key(profile, monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    with pytest.raises(RuntimeError):
        generate_plan(profile)
