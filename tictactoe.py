import colorama
import random

colorama.init(autoreset=True)

BOARD_SIZE = 3
board = [[" " for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
USER_1 = colorama.Fore.BLUE + "X" + colorama.Fore.RESET
USER_2 = colorama.Fore.RED + "O" + colorama.Fore.RESET
moves = 0
current_player = 1
playing_with_bot = True
game_started = False

def check_win(b, symbol):
    for row in b:
        if all(cell == symbol for cell in row):
            return True
    for c in range(BOARD_SIZE):
        if all(b[r][c] == symbol for r in range(BOARD_SIZE)):
            return True
    if all(b[i][i] == symbol for i in range(BOARD_SIZE)):
        return True
    if all(b[i][BOARD_SIZE - i - 1] == symbol for i in range(BOARD_SIZE)):
        return True
    return False

def get_bot_move(b, bot_sym, player_sym):
    for r in range(BOARD_SIZE):
        for c in range(BOARD_SIZE):
            if b[r][c] == " ":
                b[r][c] = bot_sym
                if check_win(b, bot_sym):
                    b[r][c] = " "
                    return c + 1, r + 1
                b[r][c] = " "

    for r in range(BOARD_SIZE):
        for c in range(BOARD_SIZE):
            if b[r][c] == " ":
                b[r][c] = player_sym
                if check_win(b, player_sym):
                    b[r][c] = " "
                    return c + 1, r + 1
                b[r][c] = " "

    if b[1][1] == " ":
        return 2, 2

    free_cells = [(c + 1, r + 1) for r in range(BOARD_SIZE) for c in range(BOARD_SIZE) if b[r][c] == " "]
    return random.choice(free_cells) if free_cells else (1, 1)

while True:
    if not game_started:
        print("Ласкаво просимо в хрестики-нулики!\n")
        choice = input("З ким грати? (гравець / бот): ").strip().lower()
        if choice in ["гравець", "бот"]:
            playing_with_bot = (choice == "бот")
            game_started = True
        continue

    board_str = "\n-----\n".join(["|".join(row) for row in board])
    print(f"\n{board_str}\n")

    if check_win(board, USER_1) or check_win(board, USER_2):
        winner = 1 if current_player == 2 else 2
        print(f"Гравець № {winner} виграв цей раунд!\n")
        break
    elif moves >= 9:
        print("Нічия!\n")
        break

    if current_player == 1 or not playing_with_bot:
        coord = input(f"Гравець № {current_player}, введи координати (X Y): ")
        try:
            x, y = map(int, coord.split())
        except ValueError:
            print(colorama.Fore.RED + "Введіть два числа через пробіл!")
            continue
    else:
        x, y = get_bot_move(board, USER_2, USER_1)
        print(f"Бот зробив хід: {x} {y}")

    if not (1 <= x <= BOARD_SIZE and 1 <= y <= BOARD_SIZE):
        if current_player == 1 or not playing_with_bot:
            print(colorama.Fore.RED + "Координати повинні бути від 1 до 3!")
        continue

    if board[y-1][x-1] != " ":
        if current_player == 1 or not playing_with_bot:
            print(colorama.Fore.RED + "Ця клітинка вже зайнята!")
        continue

    moves += 1
    board[y-1][x-1] = USER_1 if current_player == 1 else USER_2
    current_player = 2 if current_player == 1 else 1