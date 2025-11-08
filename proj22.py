print(("☠️ ") * 10)
        #welcome and choises+( red - blue)
answer = input('Welcome to my island!\n'
                       'There are two doors in front of you. 🔴🚪 a Red door and 🔵🚪 a Blue door\n'
                       'which one do you want to open ? \n').lower()
        # red entered room -> three boxes white (snake box) black (spider box) green(tresure)
if answer == 'red':
            print('Great! now you entered the room 🔑🚪')
            box = input(
                'Now there are three boxes. choose wisely : White box⚪📦 or Black box ⚫📦or Green box 🟢📦 .\n').lower()
            if box == 'white':
                print('Oooh noo!! you opened box filled with snakes🐍🐍🐍. you lost!')
            elif box == 'green':
                print('youve got the right box !! You found the treasure🏴‍☠️🏴‍☠️!!!')
            elif box == 'black':
                print('Unfortunately,this box is filled with spiders 🕷️🕷️🕷️. You lost !!!')
            else:
                print(' Invalid choise. stick to what is there .')


elif answer == 'blue':
            print('Ooops! You chose the crocodile door.\nGame over  🐊🐊🐊')
else:
            print('Invalid choise ❌🔑🚪')
