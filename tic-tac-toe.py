board = [[' ' for j in range(3)] for i in range(3)] #намечаем игровое поле
cur_play = 'X' #назначаем текущего игрока
def create_board():
    """выводим поле"""
    print('\n   0 1 2')
    for i in range(3):
        print(f"{i}  {' '.join(board[i])}")
create_board()

def check_move(line, column):
    """проверяем адекватность хода"""
    check_line = isinstance(line, int)
    check_column = isinstance(column, int)
    if line > 2 or column > 2 or line < 0 or column < 0 or check_line == False or check_column == False:
        print ("Пожалуйста, введите координаты корректно (это должны быть числа в диапазоне от 0 до 2, разделенные пробелом)!")
        return False
    elif board[line][column] != ' ':
        print ("Выбранная клетка занята!")
        return False
    else:
        return True

def check_win():
    """проверяем, не победил ли кто-то"""
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != ' ':
            return True
        elif board[0][i] == board[1][i] == board[2][i] != ' ':
            return True
    if board[0][0] == board[1][1] == board[2][2] != ' ':
        return True
    elif board[0][2] == board[1][1] == board[2][0] != ' ':
        return True
    return False

def check_draw():
    """проверяем, не наступила ли ничья"""
    for line in board:
        if ' ' in line:
            return False
    return True

def play():
    """собственно сама игра"""
    global cur_play, board
    while True:
        create_board()
        print(f"\nХод игрока {cur_play}")
        line, column = map(int, input("Введите координаты: ").split())
        if not check_move(line, column):
            continue
        board[line][column] = cur_play
        if check_win():
            create_board()
            print(f"\nПоздравляем! Выиграл игрок {cur_play}!")
            break
        if check_draw():
            create_board()
            print(f"\nНичья!")
            break
        if cur_play == 'X':
            cur_play = 'O'
        else:
            cur_play = 'X'

def null():
    """обнуляем игровые данные"""
    global cur_play, board
    board = [[' ' for j in range(3)] for i in range(3)]
    cur_play = 'X'

#начнем игру
print ("Добро пожаловать в игру Крестики-нолики")
print ("Введите координаты от 0 до 2 через пробел")
print ("Например: 0 2 - верхняя правая клетка")

while True:
    play()
    while True:
        answ = input("\nКак насчет еще одной партии? (да/нет): ").lower()
        if answ == 'да':
            null()
            print ("\nНачинаем!")
            break
        elif answ == 'нет':
            print ("\nЕсли захотите сыграть еще раз, приходите!")
            exit()
        else:
            print ("\nЯ вас не понял - повторите (да/нет)!")




