print('''        ____...------------...____
               _.-"` /o/__ ____ __ __  __ \o\_`"-._
             .'     / /                    \ \     '.
             |=====/o/======================\o\=====|
             |____/_/________..____..________\_\____|
             /   _/ \_     <_o#\__/#o_>     _/ \_   \
             \_________\####/_________/
              |===\!/========================\!/===|
              |   |=|          .---.         |=|   |
              |===|o|=========/     \========|o|===|
              |   | |         \() ()/        | |   |
              |===|o|======{'-.) A (.-'}=====|o|===|
              | __/ \__     '-.\uuu/.-'    __/ \__ |
              |==== .'.'^'.'.====|
          jgs |  _\o/   __  {.' __  '.} _   _\o/  _|
              `""""-""""""""""""""""""""""""""-""""`
''')

print("Welcome to Treasure Island. Your mission is to find the treasure.")  # Fixed this line
choice1 = input('Youre at a crossroad. Where do you want to go? Type "left" or "right": ').lower()

if choice1 == "left":
    choice2 = input('You are at a lake. There is an island. Type "wait" to wait for a boat or "swim" to swim across: ').lower()
    if choice2 == "wait":
        choice3 = input('You arrive at the island. There are 3 doors: red, yellow, and blue. Which color do you choose? ').lower()
        if choice3 == "red":
            print("Room full of fire. You died!")
        elif choice3 == "yellow":
            print("You found the treasure! You win!")
        elif choice3 == "blue":
            print("Room full of beasts. Game over!")
        else:
            print("Invalid choice. Game over!")
    else:
        print("You were attacked by trout while swimming. Game over!")
else:
    print("You fell into a hole. Game over!")
