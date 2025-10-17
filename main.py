import os
from google import genai
from google.genai import types
import config

client = genai.Client(api_key=config.API_KEY)

def generate_response(prompt, temperature=0.3):
    try:
        contents = [types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
        config_params = types.GenerateContentConfig(temperature=temperature)
        response = client.generate_content(
            model="gemini-pro",
            contents=contents,
            config=config_params
        )
        # Replace 'text' with the correct attribute if needed
        return getattr(response, "text", str(response))
    except Exception as e:
        return f"An error occurred: {str(e)}"

def reinforcement_learning_activity():
    print("\n=== Reinforcement Learning Activity ===\n")
    prompt = input("Enter your prompt for the AI model: ")
    initial_response = generate_response(prompt)
    print("\nInitial AI Response:", initial_response)

    while True:
        try:
            rating = int(input("\nRate the response (1-5): "))
            break
        except ValueError:
            print("Please enter an integer between 1 and 5.")

    feedback = input("Provide feedback to improve the response: ")
    improved_prompt = f"{initial_response} improved with feedback: {feedback}"
    improved_response = generate_response(improved_prompt)
    print("\nImproved AI Response:", improved_response)

    print("\n-- REFLECTION --\n")

    print("1. How did the feedback influence the improved response?")
    print("2. What strategies did you use to provide effective feedback?")

def role_based_prompt_activity():
    print("\n=== Role-Based Prompt Activity ===\n")
    
    category = input("Choose a category (e.g., Travel, Technology, Science): ")
    item = input(f"Enter an item related to {category} (e.g photosynthesis for science): ")

    teacher_prompt = f"As a teacher, explain {item} in simple terms."
    expert_prompt = f"As an expert on {category}, provide an in-depth analysis of {item}."

    teacher_response = generate_response(teacher_prompt)
    expert_response = generate_response(expert_prompt)

    print("\nTeacher's perspective:", teacher_response)
    print("\nExpert's perspective:", expert_response)
    
    print("\n-- REFLECTION --\n")
    print("1. How did the different roles affect the responses?")
    print("2. Which perspective did you find more useful and why?")

def run_activity():
    print("\n=== AI Learning Activity ===\n")

    activity_choice = input("Choose an activity:\n1. Reinforcement Learning\n2. Role-Based Prompting\nEnter 1 or 2: ")

    if activity_choice == '1':
        reinforcement_learning_activity()
    elif activity_choice == '2':
        role_based_prompt_activity()
    else:
        print("Invalid choice. Please select 1 or 2.")

if __name__ == "__main__":
    run_activity()
