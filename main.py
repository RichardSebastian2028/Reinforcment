import os
from google import genai
from google.genai import types
import config

# Initialize the Gemini API client
client = genai.Client(api_key=config.GEMINI_API_KEY)

def generate_response(prompt, temperature=0.3):
    """Generate a response from Gemini API."""
    try:
        contents = [types.TextContent(role="user", parts=[types.Part.from_text(text=prompt)])]
        config_params = types.GenerateContentConfig(temperature=temperature)
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=[ types.Part(text="Hello, world!") ],
            config=types.GenerateContentConfig(temperature=0.5)
)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

def reinforcement_learning_activity():
    """Conducts the reinforcement learning activity."""
    print("\n=== REINFORCEMENT LEARNING ACTIVITY ===\n")
    prompt = input("Enter your prompt for Gemini (e.g., 'Describe the lion'): ")
    initial_response = generate_response(prompt)
    print(f"\nInitial Response: {initial_response}\n")

    while True:
        try:
            rating = int(input("Rate the response from 1 (bad) to 5 (good): "))
            if 1 <= rating <= 5:
                break
            else:
                print("Please enter a number between 1 and 5.")
        except ValueError:
            print("Invalid input. Enter an integer from 1 to 5.")

    feedback = input("Provide feedback to improve the response: ")

    # Simulate model improvement
    improved_prompt = f"{initial_response} (Improved with your feedback: {feedback})"
    print(f"\nImproved AI Response: {improved_prompt}\n")

    print("Reflection:")
    print("1. How did the model's response improve with your feedback?")
    print("2. How does reinforcement learning help AI improve its performance over time?")

def role_based_prompt_activity():
    """Conducts the role-based prompts activity."""
    print("\n=== ROLE-BASED PROMPTS ACTIVITY ===\n")
    category = input("Choose a category (e.g., science, history, math): ")
    item = input(f"Enter a specific {category} topic (e.g., 'black holes' for science): ")

    teacher_prompt = f"You are a teacher. Explain {item} in simple terms."
    expert_prompt = f"You are an expert in {category}. Provide an in-depth explanation of {item} in a detailed, technical manner."

    teacher_response = generate_response(teacher_prompt)
    expert_response = generate_response(expert_prompt)

    print(f"\nTeacher Response: {teacher_response}\n")
    print(f"\nExpert Response: {expert_response}\n")

    print("Reflection:")
    print("1. How did the AI's response differ between the teacher's and expert's perspectives?")
    print("2. How can role-based prompts help tailor AI responses for different contexts?")

def run_activity():
    """Runs the reinforcement learning and role-based prompt activities."""
    print("\n=== AI Learning Activity ===")
    activity_choice = input("Which activity would you like to do? (1: Reinforcement Learning, 2: Role-Based Prompts): ")
    if activity_choice == "1":
        reinforcement_learning_activity()
    elif activity_choice == "2":
        role_based_prompt_activity()
    else:
        print("Invalid choice. Please select 1 or 2.")

if __name__ == "__main__":
    run_activity()
