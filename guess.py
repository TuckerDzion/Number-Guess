import random 

def Numberpicker():
    # numb = random.randint(1,10)
      
    # print(f"the number was:  {numb}")
    # print(f"your number was: {user_guess}")
    return random.randint(1,10)
    

def main():
    # guess = input("I am thinking of a number between 1 and 10: ")
    target = Numberpicker()
    # print(f"\33[31m{target}\033[0m")
    
    tries = 4
    while True:
        guess = int(input("I am thinking of a number between 1 and 10: "))
        if guess == target:
            print("\33[35mYou got it\33[0m")
            break
        else:
            print("Wrong")
            tries = tries -1
            print(f"You have {tries} tries remaining ")
        if tries ==0:
            print("Womp womp")
            print(guess)
            break
        if guess + 2 == target or guess - 2 == target:
            print("\33[33mHe's Heating Up\33[0m")
        elif guess + 1 == target or guess -1 == target:
            print("\33[31mYOUR ON FIRE WOAH\33[0m")
        elif guess +3 <= target or guess -3>= target:
            print("\33[36mAre you even trying\33[0m ")
    # return guess

main()  
