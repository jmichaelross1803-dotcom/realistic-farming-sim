import random

stats_start_value = 100
initial_money = 5000

def init_player(initial_money, stats_start_value):
    player = {}
    player['Money'] = initial_money
    player['Personal'] = stats_start_value
    player['Environmental'] = stats_start_value
    player['Social'] = stats_start_value
    return player

def print_stats(player):
    print("\nCurrent Stats: ")
    for name, value in player.items():
        print(f"   {name}: {value}")
    print()


def main():
    # Your program will start here
    print("Welcome to [Your Project Name]!")
    player = init_player(initial_money, stats_start_value)
    print_stats(player)
    #TODO initiate game w/ intro screen
    #TODO create character initial stats
    #TODO create random events
    #TODO begin game loop: random event, choice, pass time, random event, choice, pass time, etc.
    #TODO lose if any stat reaches zero
    pass

if __name__ == "__main__":
    main()
