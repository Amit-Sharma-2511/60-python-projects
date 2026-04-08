import os

projects_structure = {
    "Beginner": [
        "01_Hello_World_GUI", "02_Number_Guessing_Game", "03_Calculator", "04_To_Do_List_App", 
        "05_Weather_App", "06_Web_Scraper", "07_Basic_Flask_App", "08_Hangman_Game", 
        "09_Dice_Roller", "10_Currency_Converter", "11_Text_Based_Game", "12_Random_Password_Generator", 
        "13_Basic_Chatbot", "14_Image_Downloader", "15_Basic_Data_Visualization", "16_Flashcard_Quiz_App", 
        "17_URL_Shortener", "18_Rock_Paper_Scissors", "19_Alarm_Clock", "20_Guess_the_Word_Game"
    ],
    "Intermediate": [
        "01_Personal_Portfolio_Website", "02_Stock_Price_Tracker", "03_Quiz_Game_with_GUI", 
        "04_Chat_Application", "05_Expense_Tracker", "06_Simple_Blog_System", "07_Password_Manager", 
        "08_Tic_Tac_Toe_Game_with_AI", "09_Web_Scraping_with_Selenium", "10_Book_Recommendation", 
        "11_RESTful_API_with_Flask", "12_Text_Based_RPG", "13_Interactive_Map", "14_File_Organizer", 
        "15_Recipe_Book_App", "16_URL_Scraper", "17_Snake_Game", "18_Database_Driven_Web_App", 
        "19_BMI_Calculator", "20_Machine_Learning_Model_Deployment"
    ],
    "Advanced": [
        "01_Social_Media_Dashboard", "02_E_commerce_Website", "03_Real_Time_Chat_Application", 
        "04_Stock_Market_Prediction", "05_Blockchain_Implementation", "06_Voice_Recognition_System", 
        "07_Automated_Testing_Framework", "08_Smart_Home_System", "09_Music_Recommendation", 
        "10_Neural_Network_from_Scratch", "11_Cryptocurrency_Price", "12_Augmented_Reality_App", 
        "13_Health_Monitoring", "14_Gesture_Recognition", "15_Automated_Trading_Bot", 
        "16_Real_Time_Object_Detection", "17_Speech_to_Text", "18_NLP_Project", 
        "19_Facial_Recognition", "20_Self_Driving_Car_Simulation"
    ]
}

actual_code = {
    "01_Hello_World_GUI": """import tkinter as tk

def say_hello():
    label.config(text="Hello, World!")

root = tk.Tk()
root.title("Hello World GUI")
root.geometry("300x200")

button = tk.Button(root, text="Click Me", command=say_hello)
button.pack(expand=True)

label = tk.Label(root, text="")
label.pack(expand=True)

root.mainloop()
""",
    "02_Number_Guessing_Game": """import random

def play_game():
    number = random.randint(1, 100)
    attempts = 0
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    
    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1
            if guess < number:
                print("Too low!")
            elif guess > number:
                print("Too high!")
            else:
                print(f"Congratulations! You guessed it in {attempts} attempts.")
                break
        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    play_game()
""",
    "03_Calculator": """def add(x, y): return x + y
def subtract(x, y): return x - y
def multiply(x, y): return x * y
def divide(x, y): return x / y if y != 0 else "Error: Division by zero"

print("Select operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

while True:
    choice = input("Enter choice (1/2/3/4) or 'q' to quit: ")
    if choice == 'q': break
    if choice in ['1', '2', '3', '4']:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input")
            continue
            
        if choice == '1': print(f"Result: {add(num1, num2)}")
        elif choice == '2': print(f"Result: {subtract(num1, num2)}")
        elif choice == '3': print(f"Result: {multiply(num1, num2)}")
        elif choice == '4': print(f"Result: {divide(num1, num2)}")
    else:
        print("Invalid Input")
""",
    "04_To_Do_List_App": """def main():
    todo_list = []
    while True:
        print("\\n--- To-Do List ---")
        for i, item in enumerate(todo_list, 1):
            print(f"{i}. {item}")
        print("\\nOptions: [1] Add  [2] Remove  [3] Quit")
        choice = input("Choose an option: ")
        
        if choice == '1':
            task = input("Enter task: ")
            todo_list.append(task)
        elif choice == '2':
            try:
                task_num = int(input("Enter task number to remove: "))
                if 1 <= task_num <= len(todo_list):
                    todo_list.pop(task_num - 1)
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a number.")
        elif choice == '3':
            break

if __name__ == "__main__":
    main()
""",
    "05_Weather_App": """import urllib.request

def get_weather(city):
    # Using a free service wttr.in
    try:
        url = f"https://wttr.in/{city}?format=%C+%t"
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            weather = response.read().decode('utf-8')
            print(f"Weather in {city}: {weather.strip()}")
    except Exception as e:
        print("Failed to get weather data.")

if __name__ == "__main__":
    city = input("Enter city name: ")
    get_weather(city)
"""
}

base_dir = "/Users/amitsharma/Desktop/work/60-python-projects"

for level, projs in projects_structure.items():
    level_path = os.path.join(base_dir, level)
    os.makedirs(level_path, exist_ok=True)
    
    for proj in projs:
        proj_path = os.path.join(level_path, proj)
        os.makedirs(proj_path, exist_ok=True)
        
        main_file = os.path.join(proj_path, "main.py")
        code = actual_code.get(proj, f"# {proj.replace('_', ' ')}\n# Start coding your project here!\n\nif __name__ == '__main__':\n    print('Hello from {proj}!')\n")
        
        with open(main_file, "w") as f:
            f.write(code)

print("Successfully generated all 60 project folders!")
