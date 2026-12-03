import time
import pyfiglet
import random
sky_blue = "\033[96m"
reset = "\033[0m"
result = pyfiglet.figlet_format("Typing speed test")
print(sky_blue,result,reset)

time.sleep(0.5)
print("Get ready")
count=3
for i in range(4):
    time.sleep(1)
    print(count-i)
    
def wrap_blue(text):
     return f"{sky_blue}{text}{reset}"
text = [
 "The programmer got an unwanted error after which he got frustrated and threw away his computer.",
 "The man divorced his wife because she used to spend all his money for herself.",
 "A senior devloper show offed his work to a junior devloper while using AI to make the project.",
 "Life is very nice when AI does all your code instead of you.",
 "Don't forget to test your code as it may give you a surprise.",
 "Vibe coders can never replace us.The one who think they can are even worse than the smell of the shit.",
 "A gf poured the coffee on her bf's laptop.So,he can't code and give time to her.",
 "Don't code for long.Go outside touch grass." ]
 
def check_typos(original_text,user_text):
   missed_chars=[]
   extra_chars=[]
   #collects missed characters in user imput
   for character in original_text:
        if character not in user_text:
            missed_chars.append(character)
   mistakes = len(missed_chars)
   #collecta extra characters typed by user
   for user_char in user_text:
         if user_char not in original_text:
             extra_chars.append(user_char)# You missed some spaces!
   mistakes = mistakes+len(extra_chars)
   accurate_text = len(original_text)-mistakes
   accuracy_percentage = accurate_text/len(original_text)*100
   return round(accuracy_percentage,2),missed_chars,extra_chars,mistakes
    
def measure_speed(random_text):
    print("Test string_",random_text)
    start= time.time()
    user_text = input("Enter text here_").lower()
    random_text = random_text.lower()
    end = time.time()
    duration = end-start
    minutes, seconds = divmod(duration, 60)
    print(f"[Time_taken: {int(minutes)} mins and {seconds:.2f} secs]")#2f rounds to two digits
    total_chars = len(random_text)
    cps =total_chars /duration
    wpm = (total_chars/5)/(duration/60)#5 letter word/minutes
    return int(cps),int(wpm),user_text

permission = input("\nType 'e' to exit or just hit enter_")
while permission != 'e':
    test_string = random.choice(text)
    cps,wpm,user_string = measure_speed(test_string)
    accuracy,missed_chars,extra_chars,total_mistakes = check_typos(test_string.lower(),user_string)
    display_missed = missed_chars
    display_extras = extra_chars
    
    if " " in missed_chars or extra_chars:
          display_missed =  [item for item in missed_chars if item != " "]#filters out the items except spaces
          display_extras =  [item for item in extra_chars if item != " "]
          if test_string.count(" ") > user_string.count(" "):#add 'spaces'if there are more spaces in test_string
               display_missed.append("spaces")
          if len(extra_chars) > 0 and " " in user_string and user_string.count(" ") > test_string.count(" "):
               display_extras.append("spaces")
               
    time.sleep(0.5)
    print("Wait...")
    time.sleep(0.7)
    print("Analyzing...")
    time.sleep(1)
    print(wrap_blue("SUMMARY—"))
    print(wrap_blue("Your text_"),user_string)
    print(wrap_blue("Characters per second(CPS)_"),cps)
    print(wrap_blue("Words per minute(WPM)_"),wpm)
    print(wrap_blue("Accuracy percentage_"),accuracy,"%")
    print(wrap_blue("Missed Characters_"),",".join(display_missed))
    print(wrap_blue("Extra Characters_"),",".join(display_extras))
    print(wrap_blue("Total mistakes_"),total_mistakes)
    permission = input("\nType 'e' to exit or just hit enter_")
