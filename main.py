import random
import farming_sim.utils as utils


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

def pass_time(time):
    time['month'] +=1
    if time['month'] > 3:
        time['season'] += 1
        time['month'] = 1
    if time['season'] > 3:
        time['year'] += 1
        time['season'] = 0
    return time

def check_loss(player):
    if any(value <= 0 for value in player.values()):
        return True
    else:
        return False

def main():
    # Your program will start here
    initial_money = 5000
    stats_start_value = 100
    while True:
        print("Welcome")
        print("Press enter to begin. ")
        input("")
        player = init_player(initial_money, stats_start_value)
        seasons = ["Summer", "Fall", "Winter", "Spring"]
        time = {"year": 1,
               "month": 1,
               "season": 0}
       
        lose = False
        while lose == False:
            utils.clear_screen()
            print(f"{seasons[time['season']]}, year {time['year']}, month {time['month']}")
            print_stats(player)
            print('event')
            choice = input("choose a choice")
            if choice == "spend":
                player['Money'] = 0
                print('spent all your money')
            print("result of choice")
            lose = check_loss(player)
            time = pass_time(time)
        print('you lost!')
        print("Play again? ")
        play_again = input("")
        if play_again == "y":
            pass
        elif play_again == "n":
            quit()

        #TODO initiate game w/ intro screen
        #TODO create character initial stats
        #TODO create random events
        #TODO begin game loop: random event, choice, pass time, random event, choice, pass time, etc.
        #TODO lose if any stat reaches zero
        pass

if __name__ == "__main__":
    main()
