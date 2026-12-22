import random


def draw():
    return random.randint(1, 10)


def play(player, dealer):
    """Return the winner given each side's cards; a hand is worth its sum mod 10."""
    player_point, dealer_point = sum(player) % 10, sum(dealer) % 10
    if dealer_point > player_point:
        return "Dealer wins!!"
    if dealer_point < player_point:
        return "Player wins!!"
    return "Draw!!"


if __name__ == "__main__":
    player, dealer = [draw(), draw()], [draw(), draw()]
    print("Player cards:", player, "point:", sum(player) % 10)
    if input("Draw card? [Y/N]:").strip().upper() == "Y":
        player.append(draw())
        print("Player cards:", player, "point:", sum(player) % 10)
    print("Dealer cards:", dealer, "point:", sum(dealer) % 10)
    print(play(player, dealer))
