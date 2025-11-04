from random import randint

list_of_thing = [' ',' ',' ',' ',' ',' ',' ',' ',' ']
list_index = []
list_index_player = []
list_index_AI = []

lists_of_pattern_to_win = [
    [1,2,3],
    [1,4,7],
    [1,5,9],
    [2,5,8],
    [3,5,7],
    [4,5,6],
    [7,8,9]
]
game = True
starting = True

def calc_ai():
    return randint(0,8)

def win_or_lose(list_to_win:list,alphabet):
    for x in lists_of_pattern_to_win:
        temp = list_to_win
        temp.sort()
        str_x = ','.join(map(str,x))
        str_list = ','.join(map(str,temp))
        if str_x in str_list:
            print(f"\n{alphabet} Wins")
            return True
    return False

while game:
    tictactoe = f"{list_of_thing[0]} | {list_of_thing[1]} | {list_of_thing[2]}\n---------\n{list_of_thing[3]} | {list_of_thing[4]} | {list_of_thing[5]}\n---------\n{list_of_thing[6]} | {list_of_thing[7]} | {list_of_thing[8]}\n"
    if starting:
        print(tictactoe)
        starting = False

    player = int(input("Which box do u choose? 1-9: ")) - 1
    while player in list_index:
        player = int(input("Which box do u choose? 1-9: ")) - 1
    list_index.append(player)
    list_index_player.append(player+1)

    list_of_thing.pop(player)
    list_of_thing.insert(player,'X')
    tictactoe = f"{list_of_thing[0]} | {list_of_thing[1]} | {list_of_thing[2]}\n---------\n{list_of_thing[3]} | {list_of_thing[4]} | {list_of_thing[5]}\n---------\n{list_of_thing[6]} | {list_of_thing[7]} | {list_of_thing[8]}\n"
    print(tictactoe)
    winner = win_or_lose(list_index_player, 'X')
    if winner:
        game = False
    else:
        AI = calc_ai()
        while AI == player or AI in list_index:
            AI = calc_ai()
        list_index.append(AI)
        list_index_AI.append(AI+1)

        list_of_thing.pop(AI)
        list_of_thing.insert(AI, 'O')
        tictactoe = f"{list_of_thing[0]} | {list_of_thing[1]} | {list_of_thing[2]}\n---------\n{list_of_thing[3]} | {list_of_thing[4]} | {list_of_thing[5]}\n---------\n{list_of_thing[6]} | {list_of_thing[7]} | {list_of_thing[8]}\n"
        print(tictactoe)
        winner = win_or_lose(list_index_AI, 'Y')
        if winner:
            game = False