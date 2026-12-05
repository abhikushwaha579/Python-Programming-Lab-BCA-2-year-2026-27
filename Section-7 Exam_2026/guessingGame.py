import random

def play_game():
     lucky_num = random.randint(1,50)

     while True :
          user_num = int(input("Guess the Lucky num : "))

          if user_num == lucky_num :
               print("You Won. Restart!")
               break
          elif user_num < lucky_num :
               print("You Guess to Low")
          else :
               print("You Guess to High")
     print("Thank You for Playing.")                      


play_game()
 