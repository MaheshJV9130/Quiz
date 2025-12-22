import requests
import questionary
import html
from random import shuffle
from rich.console import Console
import time
console = Console()

score = 0   
url = ""

categories = [
        "Any",
        "General Knowledge",
        "Books",
        "Film",
        "Music",
        "Musicals & Theatres",
        "Television",
        "Video Games",
        "Board Games",
        "Nature",
        "Computers",
        "Mathematics",
        "Mythology",
        "Sports",
        "Geography",
        "History",
        "Politics",
        "Art",
        "Celebrities",
        "Animals",
        "Vehicles",
        "Comics",
        "Gadgets",
        "Anime",
        "Cartoon",
    ]
category = questionary.select(
    "Select a quiz category:",
    choices= categories,
).ask()

dif = questionary.select(
    "Select Quiz Difficulty?",
    choices=["Any", "Easy", "Medium", "Hard"],
).ask()

category_dict = {}

for index , c in enumerate(categories,start=8):
    if(c == "Any"):
        category_dict[c] = "Any"
    else:
     category_dict[c] = index


if category == "Any" and dif == "Any":
    
    url = "https://opentdb.com/api.php?amount=1"
           
        
elif category != "Any" and dif == "Any":
    
    url = f"https://opentdb.com/api.php?amount=1&category={category_dict[category]}"
        

elif dif != "Any" and category == "Any":
    
    url = f"https://opentdb.com/api.php?amount=1&difficulty={dif.lower()}"
        

else:
    url = f"https://opentdb.com/api.php?amount=1&category={category_dict[category]}&difficulty={dif.lower()}"

while True:
    try:
        console.print('[bold green]Loading...')

        data = requests.get(url).json()
        result = data['results'][0]
        result_dif =result['difficulty']
        result_category =result['category']
        question = result['question']
        question = html.unescape(question)
        correct_ans = result['correct_answer']

        options = result['incorrect_answers']

        options.append(correct_ans)
        shuffle(options)
        options.append("Exit ➜]")

        console.print(
            f"\n[bold orange]Your Score : {score} | Category : {result_category} | Difficulty : {result_dif.capitalize()}"
        ) 
        
        console.print(f'\n[bold cyan]Q) {question}')

        ans = questionary.select(
            "Select Correct Option:",
            choices=options
        ).ask()

        if ans == "Exit ➜]":
            print('Thanks for playing')
            print(f"Your Score is {score}")
            break
        elif(ans == correct_ans):
            console.print("\n[green]Correct Answer")
            score += 1
        else:
            console.print("\n[red]Incorrect Answer")
            console.print(f"\n[green]Correct Answer is [underline red]{correct_ans}")
    except:
        console.print('\n[red]Network Error')

    