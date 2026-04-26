from dice import roll_dice

def play_round():
    player1 = roll_dice()
    player2 = roll_dice()

    if player1 > player2:
        result = "Player 1 wins"
    elif player2 > player1:
        result = "Player 2 wins"
    else:
        result = "It's a draw"

    return player1, player2, result