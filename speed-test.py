import time

RED = '\033[31m'
GREEN = '\033[32m'
YELLOW = '\033[33m'
BLUE = '\033[34m'
RESET = '\033[0m'  # Resets the terminal back to default text color

print("\n")

NAME = input("Enter Your Name 😊😊😊 Here 👉: ")

phrase = f"I can do my best to create this project."

word_count = len(phrase.split())

print(f"{YELLOW}Let's do the typing speed test 👇: \n\n{phrase}\n {RESET}")

start_time = time.time()
attempt = input("Start Typing The Phrase Here: ")
end_time = time.time()

time_taken = (end_time - start_time) / 60
wpm = round(word_count / time_taken, 2)

if attempt == phrase:
    print("\n")
    print(f"{NAME} {GREEN} your typing speed is: {wpm} WPM {RESET}")
else:
    print(f"{RED} Try Again! You are getting better. {RESET}")
    
