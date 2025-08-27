import random

char = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
        "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]

num = [1, 2, 3, 
       4, 5, 6 , 
       7, 8, 9, 
       0]


def main():

    while True:

        length = input("What would you like the length of your password to be? Please enter a numerical value (measured in characters). To quit, please enter 'quit': ").lower()
        
        if length.isdigit():
            passType = input("Would you like numbers in your password, letters, or both? Please enter 'numbers' | 'letters' | 'both', or 'quit': ").lower()

            if passType == "letters":
                random.shuffle(char)
                result = "".join(random.choices
                                 (char, k = int(length)))
                print(f"Your randomly generated password is {result}.")
                break

            elif passType == "numbers":
                random.shuffle(num)
                final = "".join(map(
                    str, random.choices(num, k = int(length))))
                print(f"Your randomly generated password is {final}.")
                break

            elif passType == "both":
                 if int(length) == 1:
                    output = random.choice(char + list(map(str, num)))
                 else:
                    output = [random.choice(char), 
                              str(random.choice(num))]
                    output += random.choices(char + list(map(str, num)), 
                                             k=int(length) - 2)
                    random.shuffle(output)
                    output = "".join(output)
                    print(f"Your randomly generated password is {output}.")
                    break
            
            elif passType == "quit":
                print("See you soon.")
                break

            else:
                print("Error. Please try again.")
                
        elif length == "quit":
            print("See you soon.")
            break

        else:
            print("Please enter a numerical value. ")

main()

