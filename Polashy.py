import random

# === CHARACTER DATA ===

KINGS_PEOPLE = [
    "Sirajuddoula", "Lutfunnessa", "Saint fre", "Debusi",
    "Mir Mordan", "Mohonlal", "Raisul Juhela"
]
EIC_PEOPLE = [
    "Gosheti Begum", "Ray Durlov", "Mir Jafore", "Lord Clive", "Mohammadi Begh"
]
NON_GROUP = ["Manikchand", "Umichand"]

CHARACTER_POWERS = {
    "Sirajuddoula": "No Power",
    "Lutfunnessa": "No Power",
    "Saint fre": "No Power",
    "Debusi": "No Power",
    "Mir Mordan": "Before the game starts, can see names of EIC players except Ray Durlov.",
    "Mohonlal": "Before the game starts, can see players assigned as Mir Mordan & Gosheti Begum.",
    "Raisul Juhela": "In final act, can switch position with Sirajuddoula.",
    "Gosheti Begum": "Knows fellow EIC teammates.",
    "Ray Durlov": "Knows fellow EIC teammates and is hidden from Mir Mordan.",
    "Mir Jafore": "Knows fellow EIC teammates and can guess Sirajuddoula in final act.",
    "Lord Clive": "If present in round, EIC automatically wins that round despite the winning scenario or votes(only once).",
    "Mohammadi Begh": "Knows fellow EIC teammates.",
    "Manikchand": "Chooses group after game begins.",
    "Umichand": "Chooses group after game begins."
}

# === UTILITY FUNCTIONS ===
#Function based utility
def clear_screen():
    print("\n" * 500)

def get_input(prompt, valid_fn=None):
    while True:
        ans = input(prompt).strip()
        if valid_fn is None or valid_fn(ans):
            return ans

def yes_no(prompt):
    return get_input(prompt, lambda x: x.lower() in ['yes','y','yeah','no','n','nope']).lower() in ['yes','y','yeah']

#Player based utility
def get_player_count():
    return int(get_input(
        "Enter number of players (8-14): ",
        lambda x: x.isdigit() and 8 <= int(x) <= 14
    ))

def get_unique_names(count):
    names = []
    print(f"Enter {count} unique player names:")
    while len(names) < count:
        name = input(f"Player {len(names)+1} name: ").strip()
        if not name:
            print("Name cannot be empty.")
        elif name in names:
            print("Duplicate name. Please enter a unique name.")
        else:
            names.append(name)
    return names

def show_character_lists():
    print("\nKING'S People (K):", ', '.join(KINGS_PEOPLE))
    print("East India Company (EIC):", ', '.join(EIC_PEOPLE))
    print("Non-group:", ', '.join(NON_GROUP))

#Characters part 1
def get_character_distribution(player_count):
    # Returns (K_count, EIC_count, NON_count)
    if player_count == 8:
        return 5, 3, 0
    elif player_count == 9:
        return 5, 3, 1
    elif player_count == 10:
        return 6, 4, 0
    elif player_count == 11:
        return 6, 4, 1
    elif player_count == 12:
        return 7, 5, 0
    elif player_count == 13:
        return 7, 5, 1
    elif player_count == 14:
        return 7, 5, 2

def get_team(character):
    if character in KINGS_PEOPLE:
        return "KING'S People"
    elif character in EIC_PEOPLE:
        return "EIC"
    elif character in NON_GROUP:
        return "Non-group"
    else:
        return "Unknown"

#Characters part 2
def get_characters_for_game(k_count, eic_count, non_count):
    show_character_lists()
    print(f"\nSelect {k_count} KING'S People (must include 'Sirajuddoula'):")
    selected_k = []
    while len(selected_k) < k_count:
        name = input(f"KING'S People {len(selected_k)+1}: ").strip()
        if name not in KINGS_PEOPLE:
            print("Invalid name. Please select from the list.")
        elif name in selected_k:
            print("Duplicate character. Please choose another.")
        else:
            selected_k.append(name)
    if "Sirajuddoula" not in selected_k:
        print("You must include 'Sirajuddoula'. Start again.")
        return get_characters_for_game(k_count, eic_count, non_count)
    print(f"\nSelect {eic_count} EIC (must include 'Mir Jafore'):")
    selected_eic = []
    while len(selected_eic) < eic_count:
        name = input(f"EIC {len(selected_eic)+1}: ").strip()
        if name not in EIC_PEOPLE:
            print("Invalid name. Please select from the list.")
        elif name in selected_eic:
            print("Duplicate character. Please choose another.")
        else:
            selected_eic.append(name)
    if "Mir Jafore" not in selected_eic:
        print("You must include 'Mir Jafore'. Start again.")
        return get_characters_for_game(k_count, eic_count, non_count)
    selected_non = []
    if non_count > 0:
        print(f"\nSelect {non_count} Non-group character(s):")
        while len(selected_non) < non_count:
            name = input(f"Non-group {len(selected_non)+1}: ").strip()
            if name not in NON_GROUP:
                print("Invalid name. Please select from the list.")
            elif name in selected_non:
                print("Duplicate character. Please choose another.")
            else:
                selected_non.append(name)
    return selected_k + selected_eic + selected_non

#Characters part 3
def assign_characters_to_players(player_names, character_names):
    random.shuffle(character_names)
    assignments = {}
    for player, character in zip(player_names, character_names):
        assignments[player] = character
    return assignments

def show_player_roles(assignments, group_choices):
    codes = {}
    for player in assignments:
        while True:
            is_player = yes_no(f"\nAre you {player}? (yes/no): ")
            if is_player:
                code = str(random.randint(100, 999))
                codes[player] = code
                print(f"Your secret code is: {code}")
                while True:
                    code_input = input("Enter your character code: ").strip()
                    if code_input == code:
                        character = assignments[player]
                        print(f"\nYou are: {character}")
                        team = get_team(character)
                        print(f"Team: {team}")
                        print(f"Power: {CHARACTER_POWERS[character]}")
                        # Special powers display
                        if character == "Mir Mordan":
                            eic_names = [p for p, c in assignments.items() if get_team(c) == "EIC" and c != "Ray Durlov"]
                            print("You can see EIC players (except Ray Durlov):", ', '.join(eic_names))
                        if character == "Mohonlal":
                            mm = [p for p, c in assignments.items() if c == "Mir Mordan"]
                            gb = [p for p, c in assignments.items() if c == "Gosheti Begum"]
                            print("You can see these two players (one is Mir Mordan, one is Gosheti Begum):", ', '.join(mm + gb))
                        if character in EIC_PEOPLE:
                            eic_names = [p for p, c in assignments.items() if get_team(c) == "EIC" and p != player]
                            print("Your EIC teammates:", ', '.join(eic_names))
                        # Non-group choose group
                        if character in NON_GROUP:
                            print("\nYou are a non-group character. You can choose your group.")
                            print("Type 'k' for KING'S People or 'eic' for EIC group.")
                            while True:
                                group_choice = input("Which group do you want to join? (k/eic): ").strip().lower()
                                if group_choice == "k":
                                    group_choices[player] = "KING'S People"
                                    print("You have joined KING'S People.")
                                    break
                                elif group_choice == "eic":
                                    group_choices[player] = "EIC"
                                    print("You have joined EIC.")
                                    break
                                else:
                                    print("Invalid input. Type 'k' or 'eic'.")
                        input("\nPress Enter when you are done viewing your info.")
                        # Hide info for next player
                        while True:
                            reset_code = input("Re-enter your character code to reset: ").strip()
                            if reset_code == code:
                                clear_screen()
                                break
                            else:
                                print("Wrong code. Try again.")
                        break
                    else:
                        print("Wrong code. Try again.")
                break
    print("All roles assigned!\n")

# === ACT 2/3: MAIN GAME ===

def knight_order(players):
    order = players[:]
    random.shuffle(order)
    return order

def voting_team_sizes(player_count):
    if player_count in [8,9,10]:
        return [3,4,4,5,5]
    elif player_count in [11,12]:
        return [4,5,5,6,6]
    elif player_count in [13,14]:
        return [5,6,6,7,7]

def show_round_instruction(round_num):
    print(f"\n--- ROUND {round_num} INSTRUCTIONS ---")
    if round_num in [1, 2, 5]:
        print("EIC wins if there is at least ONE red vote.\nKING'S People win if ALL votes are green.")
    elif round_num in [3, 4]:
        print("EIC wins if there are TWO or more red votes.\nKING'S People win if ALL or ALL BUT ONE vote is green.")
    print("Note: If Lord Clive is in the voting team and his power has not been used, EIC automatically wins this round (once per game).")

def round_win_condition(round_num, votes, voting_team, assignments, lord_clive_used):
    green = votes.count("green")
    red = votes.count("red")
    lord_clive_in_team = any(assignments[p] == "Lord Clive" for p in voting_team)
    if lord_clive_in_team and not lord_clive_used["used"]:
        lord_clive_used["used"] = True
        return "EIC", green, red, True
    if round_num in [1,2,5]:
        if red >= 1:
            return "EIC", green, red, False
        else:
            return "KING'S People", green, red, False
    elif round_num in [3,4]:
        if red >= 2:
            return "EIC", green, red, False
        elif green == len(votes) or green == len(votes)-1:
            return "KING'S People", green, red, False
        else:
            return "EIC", green, red, False
    return "EIC", green, red, False

def get_player_team(player, assignments, group_choices):
    char = assignments[player]
    if char in NON_GROUP:
        return group_choices.get(player)
    return get_team(char)

def voting_round(round_num, knight, players, voting_team_size, assignments, group_choices, knighted, lord_clive_used):
    show_round_instruction(round_num)
    print(f"\n--- ROUND {round_num} ---")
    print(f"Knight for this round: {knight}")
    print(f"Select {voting_team_size} players for the voting team (including or excluding yourself).")
    while True:
        voting_team = []
        for i in range(voting_team_size):
            name = input(f"Voting Team Member {i+1}: ").strip()
            if name not in players or name in voting_team:
                print("Invalid or duplicate name. Try again.")
                break
            voting_team.append(name)
        if len(voting_team) == voting_team_size:
            print("Voting team selected:", ', '.join(voting_team))
            if yes_no("Is the team valid? (yes/no): "):
                break
            else:
                print("Reassigning knight for this round.")
                knight = random.choice([p for p in players if p not in knighted])
                print(f"New knight: {knight}")
    votes = []
    for voter in voting_team:
        while True:
            print(f"\n{voter}'s turn to vote.")
            team = get_player_team(voter, assignments, group_choices)
            if team == "KING'S People":
                vote = input("Vote (green): ").strip().lower()
                if vote == "green":
                    votes.append("green")
                    break
                else:
                    print("KINGS can only vote green.")
            elif team == "EIC":
                vote = input("Vote (green/red): ").strip().lower()
                if vote in ["green", "red"]:
                    votes.append(vote)
                    break
                else:
                    print("EIC can vote green or red.")
            else:
                print("Group choice not set for player. Please contact admin.")
                break
        clear_screen()
    win_team, green, red, lord_clive_this = round_win_condition(round_num, votes, voting_team, assignments, lord_clive_used)
    print(f"\nRound {round_num} result: {win_team} wins!")
    print(f"Votes: {green} green, {red} red")
    if lord_clive_this:
        print("Lord Clive's power was used this round!")
    return win_team

def main_game(players, assignments, group_choices):
    print("\n--- MAIN GAME ---")
    rounds = 5
    team_sizes = voting_team_sizes(len(players))
    knighted = []
    win_history = []
    lord_clive_used = {"used": False}
    knight_order_list = knight_order(players)
    knight_index = 0
    for round_num in range(1, rounds+1):
        if knight_index >= len(knight_order_list):
            knight_order_list = knight_order(players)
            knight_index = 0
        knight = knight_order_list[knight_index]
        knighted.append(knight)
        knight_index += 1
        win_team = voting_round(
            round_num, knight, players, team_sizes[round_num-1],
            assignments, group_choices, knighted, lord_clive_used
        )
        win_history.append(win_team)
        k_wins = win_history.count("KING'S People")
        eic_wins = win_history.count("EIC")
        if k_wins >= 3:
            print("\nKING'S People have won the majority of rounds!")
            return "KING'S People"
        if eic_wins >= 3:
            print("\nEIC have won the majority of rounds!")
            return "EIC"
    k_wins = win_history.count("KING'S People")
    eic_wins = win_history.count("EIC")
    if k_wins > eic_wins:
        print("\nKING'S People have won the game!")
        return "KING'S People"
    elif eic_wins > k_wins:
        print("\nEIC have won the game!")
        return "EIC"
    else:
        print("\nIt's a tie! Defaulting to EIC victory.")
        return "EIC"

def final_act(assignments, winner):
    if winner == "KING'S People":
        print("\nEIC lost! Mir Jafore can guess who is Sirajuddoula to steal the win.")
        rj_player = None
        siraj_player = None
        for p, c in assignments.items():
            if c == "Raisul Juhela":
                rj_player = p
            if c == "Sirajuddoula":
                siraj_player = p
        if rj_player:
            print(f"\nRaisul Juhela ({rj_player}), do you want to swap with Sirajuddoula? (change/no change)")
            swap = get_input("Your choice: ", lambda x: x.lower() in ['change','no change'])
            if swap.lower() == "change":
                print("Raisul Juhela and Sirajuddoula have swapped!")
                assignments[rj_player], assignments[siraj_player] = assignments[siraj_player], assignments[rj_player]
                siraj_player = rj_player
            clear_screen()
        mj_player = None
        for p, c in assignments.items():
            if c == "Mir Jafore":
                mj_player = p
        if mj_player:
            print(f"\nMir Jafore ({mj_player}), guess the player who is Sirajuddoula.")
            guess = input("Enter player name: ").strip()
            if guess == siraj_player:
                print("Correct! EIC steals the win!")
                return "EIC"
            else:
                print("Incorrect. KING'S People win!")
                return "KING'S People"
    return winner

# === MAIN FUNCTION ===

def main():
    print("***** WELCOME TO THE POLASHY GAME *****")
    print('\n')
    print("It is a 5 round based game between two teams.")
    print("The team with majority round wins, wins the game.")
    print("Here are the rules of the game:")
    print("1.Everyone will enter their name and preference of characters according to the rules.")
    print("2.The game will be divided into 5 rounds, for each round a knight will be randomly selected and he or she will select a voting team")
    print("3.The players will then discuss and vote if they are okay with the voting team or not. If yes then the voting team will vote for that round. If no then a new knight will be appointed and will follow the previous steps.")
    print("4.Everyone will be assigned characters randomly and then they will get their character codes. They will use their character codes to find out about their characters.")
    print("5.After everyone has been assigned characters the game will begin.")
    print("6.Each round has a different winning scenarios.")
    print("7.While entering character names keep a close eye on space, capitalization and spelling.")
    print("10.Any type of cheating will result in disqualification from later games.")
    player_count = get_player_count()
    player_names = get_unique_names(player_count)
    k_count, eic_count, non_count = get_character_distribution(player_count)
    print("\n--- Character Selection ---")
    character_names = get_characters_for_game(k_count, eic_count, non_count)
    assignments = assign_characters_to_players(player_names, character_names)
    group_choices = {}
    print("\n--- Character Assignment ---")
    show_player_roles(assignments, group_choices)
    winner = main_game(player_names, assignments, group_choices)
    winner = final_act(assignments, winner)
    print(f"\nGAME OVER! Winner: {winner}")

if __name__ == "__main__":
    main()