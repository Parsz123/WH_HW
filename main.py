import random

choices = ["rock", "paper", "scissors"]

def get_ai_choice(player_history):
    if not player_history:
        return random.choice(choices)
    last_move = player_history[-1]
    counter = {"rock": "paper", "paper": "scissors", "scissors": "rock"}
    if random.random() < 0.7:
        return counter[last_move]
    return random.choice(choices)

def determine_winner(player, ai):
    if player == ai:
        return "tie"
    if (player == "rock" and ai == "scissors") or \
       (player == "paper" and ai == "rock") or \
       (player == "scissors" and ai == "paper"):
        return "player"
    return "ai"

def play():
    player_history = []
    player_score = 0
    ai_score = 0

    print("Rock, Paper, Scissors - type 'quit' to exit")

    while True:
        player = input("Choose rock, paper, or scissors: ").lower()
        if player == "quit":
            break
        if player not in choices:
            print("Invalid choice")
            continue

        ai = get_ai_choice(player_history)
        print(f"AI chose: {ai}")

        result = determine_winner(player, ai)

        if result == "player":
            print("You win this round")
            player_score += 1
        elif result == "ai":
            print("AI wins this round")
            ai_score += 1
        else:
            print("It's a tie")

        player_history.append(player)
        print(f"Score -> You: {player_score} | AI: {ai_score}\n")

    print("Final Score")
    print(f"You: {player_score} | AI: {ai_score}")

if __name__ == "__main__":
    play()