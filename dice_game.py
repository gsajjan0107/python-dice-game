import random

def get_no_of_players():
    while True:
        no_of_players = input("Enter the number of players (2 - 6): ")
        if no_of_players.isdigit():
            no_of_players = int(no_of_players)
            if 2 <= no_of_players <= 6:
                break
            else:
                print("Must be between 2 - 6 players.")
        else:
            print("Invalid input. Enter a postive number.")
    return no_of_players

def validate_name(players, name) -> str | None:
    if not name:
        print("Name cannot be empty.")
        return None

    player_names = [player["name"].casefold() for player in players]
    if name.casefold() in player_names:
        print(f"Player with name {name} already exists. Please select a different name.")
        return None

    return name

def get_player_names(no_of_players):
    players = []
    for player_idx in range(no_of_players):
        while True:
            name = input(f"Player {player_idx+1}'s turn. Enter your name: ").strip()
            name = validate_name(players, name)

            if not name:
                continue

            players.append({
                "name": name,
                "score": 0
                })

            break
    return players

no_of_players = get_no_of_players()
players = get_player_names(no_of_players)
game_over = False
max_score = 100

while not game_over:
    for player_idx in range(no_of_players):
        if game_over:
            break
        current_score = 0

        while True:
            player = players[player_idx]
            name = player["name"]

            roll = input(f"\nPlayer {name} [Total Score: {player['score']}]\nWould you like to roll? (y/n): ").strip().lower()
            while roll not in ("y", "n"):
                print("Invalid input. Try again.")
                roll = input(f"\nPlayer {name}, would you like to roll? (y/n): ")

            if roll == "n":
                player["score"] += current_score
                print(f"\nPlayer {name} has chosen to end his turn.")
                print(f"Total Score: {player['score']}")
                break

            roll = random.randint(1, 6)
            print(f"You rolled a {roll}!", end=" ")
            if roll == 1:
                print(f"Turn over.")
                break
            else:
                current_score += roll
                print(f"Your current score is {current_score}.")
                potential_score = player["score"] + current_score
                if potential_score >= max_score:
                    player["score"] += current_score
                    top_player = player
                    game_over = True
                    break

print(f"\nThe winner is Player {top_player['name']} with a score of {top_player['score']}")