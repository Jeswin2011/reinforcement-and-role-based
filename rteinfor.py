from google import genai
from google.genai import types
import config

client=genai.Client(api_key=config.GEMINI_API_KEY)

def generate_response(prompt,temperature=0.3):
    try:
        contents=[types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
        config_params=types.GenerateContentConfig(temperature=temperature)
        response=client.models.generate_content(model="gemini-3-flash-preview", contents=contents,config=config_params)
        return response.text
    except Exception as e:
        return f"Error : {e}"
    
def reinforcement_learning():
    print("REINFORCEMENT LEARNING")
    while True:
        s=input("type quit if you want to exit,if not type anything else").strip().lower()
        prompt=input("Enter a prompt eg.: describe lion").strip()
        if not prompt:
            print("please enter a prompt to run the code")
            return
        if s=="quit":
            break
        initial_response=generate_response(prompt)
        print("initial_response",initial_response)

        try:
            rating=int(input("rate the response between 1(bad) to 5(good)")).strip()
            if rating <1 or rating>5:
                print("invaLID RATING use 3")
                rating=3
        except ValueError:
            print("Invalid rating, using 3")
            rating=3

        feedback=input("provide feedback for improvement :").strip()
        improved_response=generate_response(f"{initial_response} improve it with {feedback}")
        print("Improved_response",improved_response)

def role_based_prompt():
    print("ROLE BASED PROMPT")
    while True:
        c=input("type quit if you want to exit,if not type anything else").strip().lower()
        category=input("Enter catgegory eg.: math,science,history.....").strip()
        item=input(f"enter a specific {category} topic").strip()
        if not category or not item:
            print("please enter both fields to ru n activity")
            return
        if c=="quit":
            break
        teacher_prompt=f"you are a teacher, explain {item} in simple terms"
        expert_prompt=f"you are an expert in {category}. Explain {item} in detailed technical manners"

        teacher_response=generate_response(teacher_prompt)
        print("teacher response",teacher_response)

        expert_response=generate_response(expert_prompt)
        print("expert response",expert_response)

def main():
    print("AI leanring activity")
    choice=input("Choose an activity, 1. reinforcement learning and 2. role based prompt")
    if choice=="1":
        reinforcement_learning()
    elif choice=="2":
        role_based_prompt()
    else:
        print("ionvalid choice, we are providing with reinforcement learning")
        reinforcement_learning()

if __name__=="__main__":
    main()
