import os

class Landscaper:
    def __init__(self):
        self.tools = [
            ["Teeth", 0, 1], 
            ["Scissors", 5, 5],
            ["Push lawnmawer", 25, 50], 
            ["Battery lawnmawer", 250, 100], 
            ["Starving students", 500, 250]
        ]
        self.currentTool = 0
        self.bank = 0
        self.message = "Let's get to work Bubbs!"

        self.gameLoop()

    def buyTool(self):
        next_tool = self.currentTool+1

        #check if player has enough money for the next tool
        if self.bank >= self.tools[next_tool][1]:
            print("Want to buy a " + self.tools[next_tool][0] +"? I'll give you a good price, $" + str(self.tools[next_tool][1]))
            buy_tool = input("What do you say? (y/n) ")
            
            if buy_tool == "y":
                self.message = "It's all yours, go make some money!"
                self.bank -= self.tools[next_tool][1]
                self.currentTool = next_tool
            elif buy_tool == "n":
                self.message = "Get out of here, cheap bastard!"
        else:
            self.message = "You don't have enough money, go work!"

        

    def cutGrass(self):
        pay = self.tools[self.currentTool][2]
        self.message = "Good work today, here's your $" + str(pay)
        self.bank += pay

    def refreshUI(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f''' 
  ______________________________________________________
 |                                    
 |  Bank Balance: ${self.bank}            
 |  Current Tool: {self.tools[self.currentTool][0]}            
 |  Message: {self.message}                      
 | _____________________________________________________
            
            ''')
        print(''' 
 What do you want to do? 
    1. Mow them lawns!! 
    2. Go shopping
    3. Take the day off 
''')



    def gameLoop(self):
        tool_level = self.currentTool

        while self.bank < 1000 and tool_level != 4:
            
            self.refreshUI()
            user_input = input("? ")

            if user_input == "1":
                self.cutGrass()
            elif user_input == "2":
                self.buyTool()
            elif user_input == "3":
                self.message = 'Get to work!!!'
        
        self.message = "You win!!!!!"
        self.refreshUI()

        play_again = input("Play again? ")
        if play_again == "y":
            self.__init__()
        else:
            exit()

landscaper = Landscaper()