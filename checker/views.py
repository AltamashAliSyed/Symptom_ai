from django.shortcuts import render
from groq import Groq

#client = Groq(api_key="")
import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
def home(request):
    return render(request, "index.html")

def diagnose(request):
    if request.method == "POST":
        symptoms = request.POST["symptoms"]
        temperature = request.POST["temperature"]
        days = request.POST["days"]

        prompt = f"""
Educational purpose only.
Do not diagnose diseases.
Do not guarantee cure.

Symptoms: {symptoms}
Temperature: {temperature}
Days: {days}

Give short bullet-point general health guidance.
Always advise consulting a doctor.
"""

        chat = client.chat.completions.create(
            model="llama-3.1-8b-instant",   # ✅ FIXED MODEL
            messages=[
                {"role": "system", "content": "You are a medical education assistant."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=180,
            temperature=0.4
        )

        response = chat.choices[0].message.content

        return render(request, "result.html", {"response": response})
