import logging
import gradio as gr
from .schemas import Profile
from .health import calculate_bmi
from .ai_engine import generate_plan

log = logging.getLogger(__name__)
LABELS = {
    "English": ["Gender", "Age", "Height (cm)", "Weight (kg)", "Goal", "Training days", "Experience", "Diet", "Generate plan", "Clear", "Your weekly plan"],
    "العربية": ["الجنس", "العمر", "الطول (سم)", "الوزن (كجم)", "الهدف", "أيام التمرين", "الخبرة", "النظام الغذائي", "إنشاء الخطة", "مسح", "خطتك الأسبوعية"],
}
CHOICES = {
    "English": [["Female", "Male"], ["Lose fat", "Maintain", "Gain muscle"], ["Beginner", "Intermediate"], ["No restriction", "High protein", "Vegetarian"]],
    "العربية": [["أنثى", "ذكر"], ["إنقاص الدهون", "المحافظة", "زيادة العضلات"], ["مبتدئ", "متوسط"], ["بدون قيود", "عالي البروتين", "نباتي"]],
}

def submit(language, gender, age, height, weight, goal, days, experience, diet):
    ar = language == "العربية"
    try:
        profile = Profile(language=language, gender=gender, age=age, height_cm=height,
                          weight_kg=weight, goal=goal, training_days=days,
                          experience=experience, diet_preference=diet)
    except ValueError:
        return "يرجى التحقق من جميع المدخلات (العمر 18–100)." if ar else "Please check all inputs (age 18–100)."
    try:
        plan = generate_plan(profile)
        bmi, low, high = calculate_bmi(profile.height_cm, profile.weight_kg)
        lines = [f"BMI: {bmi}", f"{'نطاق الوزن المرجعي' if ar else 'BMI-based reference range'}: {low}–{high} kg",
                 "", "خطة التمرين" if ar else "WORKOUT PLAN"]
        for day in plan.weekly_workout:
            lines.extend([f"{day.day} — {day.focus}", *[f"• {e.name}: {e.sets} × {e.reps}" for e in day.exercises], day.notes, ""])
        lines.append("خطة الوجبات" if ar else "MEAL PLAN")
        for meal in plan.weekly_meals:
            lines.append(f"{meal.day} — {meal.meal}: {meal.description} (~{meal.approx_calories} kcal)")
        lines.extend(["", "تنبيهات" if ar else "DISCLAIMERS", *plan.disclaimers])
        return "\n".join(lines)
    except Exception as exc:
        log.warning("Plan generation failed: %s", type(exc).__name__)
        return "تعذر إنشاء الخطة. يرجى المحاولة لاحقًا." if ar else "Unable to generate a plan. Please try again later."

def build_ui():
    labels = LABELS["English"]
    choices = CHOICES["English"]
    with gr.Blocks(theme=gr.themes.Soft(primary_hue="emerald"), css=".rtl textarea {direction:rtl;text-align:right;}") as demo:
        gr.Markdown("# FitPlanner — AI Workout & Meal Planner")
        language = gr.Radio(["English", "العربية"], value="English", label="Language / اللغة")
        gender = gr.Radio(choices[0], label=labels[0])
        with gr.Row():
            age = gr.Number(label=labels[1])
            height = gr.Number(label=labels[2])
            weight = gr.Number(label=labels[3])
        goal = gr.Dropdown(choices[1], label=labels[4])
        days = gr.Slider(3, 6, step=1, value=3, label=labels[5])
        experience = gr.Dropdown(choices[2], label=labels[6])
        diet = gr.Dropdown(choices[3], label=labels[7])
        generate = gr.Button(labels[8], variant="primary")
        clear = gr.Button(labels[9])
        output = gr.Textbox(label=labels[10], lines=25, interactive=False)
        generate.click(submit, [language, gender, age, height, weight, goal, days, experience, diet], output)
        clear.click(lambda: "", outputs=output)
        def switch(lang):
            l, c = LABELS[lang], CHOICES[lang]
            return (gr.update(label=l[0], choices=c[0], value=None),
                    gr.update(label=l[1]), gr.update(label=l[2]), gr.update(label=l[3]),
                    gr.update(label=l[4], choices=c[1], value=None), gr.update(label=l[5]),
                    gr.update(label=l[6], choices=c[2], value=None),
                    gr.update(label=l[7], choices=c[3], value=None),
                    gr.update(value=l[8]), gr.update(value=l[9]),
                    gr.update(label=l[10], value="", elem_classes=["rtl"] if lang == "العربية" else []))
        language.change(switch, language, [gender, age, height, weight, goal, days, experience, diet, generate, clear, output])
    return demo
