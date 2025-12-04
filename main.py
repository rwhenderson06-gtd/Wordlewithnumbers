import random as r

reset_format = "\033[0m"
green_hl = "\033[42m"
yellow_hl = "\033[43m"
g_list = []

#change ?
def main():
    # target number
    target: int = r.randint(10000, 99999)
    t_list: list = list(str(target))
    t_length = len(t_list)

    # check for proper input
    guess: str = input('Guess a 5-digit number: ')
    target: str = str(target)
    while guess != target:
        if not guess.isdigit():
            print('Error: Please input a 5-digit number.')
        elif len(guess) != 5:
            print('Error: Please input a 5-digit number.')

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

    # for when game is won
    if guess == target:
        print(f'\033[42m{guess}\033[0m')
        print('Well done! Play again?')


main()
