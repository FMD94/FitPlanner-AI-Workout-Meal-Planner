from typing import Literal
from pydantic import BaseModel, Field, ConfigDict

class Profile(BaseModel):
    model_config = ConfigDict(extra="forbid")
    language: Literal["English", "العربية"]
    gender: Literal["Female", "Male", "أنثى", "ذكر"]
    age: int = Field(ge=18, le=100)
    height_cm: float = Field(ge=100, le=250, allow_inf_nan=False)
    weight_kg: float = Field(ge=30, le=350, allow_inf_nan=False)
    goal: Literal["Lose fat", "Maintain", "Gain muscle", "إنقاص الدهون", "المحافظة", "زيادة العضلات"]
    training_days: int = Field(ge=3, le=6)
    experience: Literal["Beginner", "Intermediate", "مبتدئ", "متوسط"]
    diet_preference: Literal["No restriction", "High protein", "Vegetarian", "بدون قيود", "عالي البروتين", "نباتي"]

class Exercise(BaseModel):
    name: str
    sets: int
    reps: str

class WorkoutDay(BaseModel):
    day: str
    focus: str
    exercises: list[Exercise]
    notes: str

class Meal(BaseModel):
    day: str
    meal: str
    description: str
    approx_calories: int

class Plan(BaseModel):
    weekly_workout: list[WorkoutDay]
    weekly_meals: list[Meal]
    disclaimers: list[str]

    def check_plan(self, days: int):
        if len(self.weekly_workout) != days:
            raise ValueError("Unexpected number of workout days.")
        if not self.weekly_meals or not self.disclaimers:
            raise ValueError("Incomplete plan.")
        if any(not d.exercises or any(e.sets <= 0 for e in d.exercises) for d in self.weekly_workout):
            raise ValueError("Invalid workout.")
        if any(m.approx_calories <= 0 for m in self.weekly_meals):
            raise ValueError("Invalid calorie estimate.")
        return self
