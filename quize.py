import requests
import questionary
import html
from random import shuffle
from rich.console import Console

console = Console()
score = 0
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
    "Cartoon"
]
c ={}
dif = ["Any","Easy","Medium","Hard"]

val = 9
for cat in categories:
        if(cat == "Any"):
            c.update({cat:"Any"})
        else:
            c.update({cat:val})
            val += 1
choices = [f"{key}" for key in c.keys()]

selected_category = questionary.select(
    "Select a quiz category:",
    choices=choices
).ask()

selected_dif = questionary.select(
    "Select Difficulty",
    choices = dif
).ask()

def get_url(category='Any' , difficulty='Any'):
    if(category=='Any' and difficulty=='Any'):
        return {"url":"https://opentdb.com/api.php?amount=1","selected_diff":selected_dif , "selected_cat":selected_category}
    elif(category != 'Any' and difficulty == 'Any'):
        return {"url":f"https://opentdb.com/api.php?amount=1&category={category}","selected_diff":selected_dif , "selected_cat":selected_category}
        
    elif(difficulty != 'Any' and category == 'Any'):
        return {"url":f"https://opentdb.com/api.php?amount=1&difficulty={difficulty.lower()}","selected_diff":selected_dif , "selected_cat":selected_category}
        
    elif(category != 'Any' and difficulty!='Any'):
        return {"url":f"https://opentdb.com/api.php?amount=1&category={category}&difficulty={difficulty.lower()}","selected_diff":selected_dif , "selected_cat":selected_category}
       
   
   

def get_q():
    global score
    user = get_url(c[selected_category],selected_dif)
    response = requests.get(user['url'])
    
    if response:
        data = response.json()
        data = data['results'][0]
        q = data['question']
        options = data['incorrect_answers']
        correct_ans = html.unescape(data['correct_answer'])
        options.append(correct_ans)
        shuffle(options)
        options_dic = {}
        l = 'ABCD'
        for i,o in enumerate(options):
            options_dic.update({l[i]:html.unescape(o)})
            
        console.print(f'[bold cyan]Your Score : {score} | Category : {selected_category} | Difficulty : {selected_dif}')
        console.print(f'[bold blue]Q : {html.unescape(q)}[/bold blue]')
        for key, value in options_dic.items():
             console.print(f'[bold magenta]{key} : {value}[/bold magenta]')
        user_ans = input("Enter correct option [A/B/C/D] , [E]xit : ") 
        if(user_ans.upper() == "E"):
            print("Quiz Ended")
            print(f"Your Score : {score}")
        else:
            if(options_dic.get(user_ans.upper()) == correct_ans):
                    console.print("[bold green]Correct Answer[/bold green]")
                    score += 1
                    get_q()
            elif(options_dic.get(user_ans.upper()) != correct_ans):
                    console.print("[bold red]Incorrect Answer[/bold red]")
                    console.print(f"[bold green]Answer : {correct_ans}[/bold green]")
                    get_q()
            else:
                console.print('[underline red]Invalid Option[/underline red]') 
                get_q()       
    else:
        print(f"Error: {response.status_code} - {response.text}")
        
get_q()        