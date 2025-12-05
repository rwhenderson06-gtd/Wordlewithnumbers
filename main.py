import random as r
import sys

reset_format = "\033[0m"
green_hl = "\033[42m"
yellow_hl = "\033[43m"
g_list = []
nums: str = '0123456789'
num_list: list = list(nums)
s_level: str = (input("Input level: "))

#failsafes
while not s_level.isdigit():
    s_level: str = input("Please enter a positive integer: ")
level: int = int(s_level)
while level < 1:
    level = int(input("Please enter a positive integer: "))
if level > 10:
    warning = input("Warning: levels this large must be played in hard mode and can become exceedingly difficult. Continue? (y/n): ")
    while True:
        if warning.lower() == 'y':
            print('Good luck!')
            break
        elif warning.lower() == 'n':
            s_level: str = input('Smart cookie. Enter new level: ')
            level: int = int(s_level)
            break
        else:
            warning = input('Please respond with "y or "n": ')
            continue

while True:
    if level > 10:
        difficulty = 'hard'
        break
    else:
        difficulty: str = input("Select Easy or Hard: ")
        if difficulty.lower() == 'easy':
            break
        elif difficulty.lower() == 'hard':
            break
        else:
            difficulty = input('Please respond with "easy" or "hard": ')
            continue

def main(level, difficulty = 'hard'):
    #level is length of numbers, difficulty is if numbers can repeat

    # target number
    if level == 1:
        target: int = r.randint(0, 9)
    else:
        target: int = r.randint(10 ** (level-1), (10 ** level)-1)

    t_list: list = list(str(target))
    t_length = len(t_list)
    #for easy mode
    if difficulty.lower() == 'easy':
        if level > 10:
            adj_set: set = set(t_list + num_list)
            adj_list = list(adj_set)
            r.shuffle(adj_list)
            del adj_list[0:10-t_length]

            string_list = [str(num) for num in adj_list]

            # 2. Join the list of strings into a single string.
            joined_string = "".join(string_list)

            # 3. Convert the combined string back to an integer.
            target = int(joined_string)

    # check for proper input
    guess: str = input(f'Guess a {level}-digit number: ')
    target: str = str(target)
    while guess != target:
        if not guess.isdigit():
            print(f'Error: Please input a {level}-digit number.')
        elif len(guess) != level:
            print(f'Error: Please input a {level}-digit number.')

        # compare guess to target
        else:
            g_list: list = list(guess)
            g_length = len(g_list)
            for i in range(t_length):
                for j in range(g_length):
                    if g_list[i] == t_list[i]:
                        g_list[i] = f'\033[42m{g_list[i]}\033[0m'
                        break
                    elif g_list[j] == t_list[i]:
                        g_list[j] = f'\033[43m{g_list[j]}\033[0m'
                        break
            print(*g_list, sep='')
        guess: str = input()
    if guess == target:
        print(f'\033[42m{guess}\033[0m')

    #new game
    user_input = input("Well Done! Do you want to play again? (y/n): ")
    while True:
        if user_input.lower() == 'y':
            #check for change of parameters

            change:str = input("Do you want to change the level? (y/n): ")
            if change.lower() == 'y':
                n_level: str = input("New level: ")
                while not n_level.isdigit():
                    n_level: str = input("Please enter a positive integer: ")
                level: int = int(n_level)
                while level < 1:
                    level = int(input("Please enter a positive integer: "))
                if level > 10:
                    warning = input(
                        "Warning: levels this large must be played in hard mode and can become exceedingly difficult. Continue? (y/n): ")
                    while True:
                        if warning.lower() == 'y':
                            print('Good luck!')
                            break
                        elif warning.lower() == 'n':
                            s_level: str = input('Smart cookie. Enter new level: ')
                            level: int = int(s_level)
                            break
                        else:
                            warning = input('Please respond with "y or "n": ')
                            continue
            elif change.lower() == 'n':
                break
            else:
                user_input: input = input('Please respond with "y or "n": ')

                main(level)  # Re-call main
        elif user_input.lower() == 'n':
            print('Thank you for playing!')
            sys.exit()
        else:
            user_input = input('Please respond with "y or "n": ')
            continue


if __name__ == "__main__":
    main(level, difficulty)
