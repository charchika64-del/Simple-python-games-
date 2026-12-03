import random
import time

user_balance = 100
symbols = ["🍒", "🍇", "🔔", "💎", "🎀"]

def spin():
    for i in range(10):
        time.sleep(0.5)
        sym1=random.choice(symbols)
        sym2=random.choice(symbols)
        sym3=random.choice(symbols)
        print(sym1,sym2,sym3)
    return sym1,sym2,sym3
    
def check_win(sym1,sym2,sym3,money_bet):
    global user_balance
    slot = {sym1,sym2,sym3}
    #you have to pay first to play
    user_balance=user_balance-money_bet
    
    if len(slot) == 1:
        print("Jackpot!!!")
        user_balance=user_balance+(money_bet*3)
    elif len(slot) == 2:
        print("You won!!!")
        user_balance=user_balance+(money_bet*2)
    else:
        print("You lost!")  
    print("Your balance is now",user_balance)
        
print("TERMINAL SLOT MACHINE—")
print("Your balance:100")

while True:
    #first check if the balance went 0.
    if user_balance <= 0:
        print("You went broke! Here's a 10 coin charity bonus.")
        user_balance = 10
    bet = input("Enter the money you want to bet(type 'q' to quit)_").strip()
    if bet.lower()=='q':
        print("Game ended.")
        break
    if not bet.isnumeric():
        print("Please type an amount if you want to play.")
        continue   
    if user_balance>=int(bet):
          final_sym1,final_sym2,final_sym3=spin()
          check_win(final_sym1,final_sym2,final_sym3,int(bet))     
    else:
         print("You cant bet more than your balance.")
        
