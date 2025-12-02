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
    
def event_selection(season, time, spring_events, summer_events, fall_events, winter_events):
    if time['month'] == 1:
        if season == "Spring":
            event = {"name": "Choose which Spring crops to plant! ",
                    "description": "Its spring!!",
                    "choices": [
                        {"text": "corn", "harvest_income": 2000}
                    ]
                    }
        elif season == "Summer":
            event = {"name": "Choose which Summer crops to plant! ",
                    "description": "sidufn",
                    "choices": [
                        {"text": "corn", "harvest_income": 2000}
                    ]}
        elif season == "Fall":
            event = {"name": "Choose which Fall crops to plant! ",
                    "description": "siduf",
                    "choices": [
                        {"text": "corn", "harvest_income": 2000}
                    ]}    
        elif season == "Winter":
            event = random.choice(winter_events)                   
    else:
        if season == "Spring":
            event = random.choice(spring_events)
        elif season == "Summer":
            event = random.choice(summer_events)
        elif season == "Fall":
            event = random.choice(fall_events)
        elif season == "Winter":
            event = random.choice(winter_events)
    return event

def init_events():
    return [
        {
                "season": "Spring",
                "name": "Spring event",
                "description": "You've been working too hard and your health is suffering.",
                "choices": [
                    {"text": "Take a break", "effect": {"personal": 15, "Money": -5}},
                    {"text": "Push through it", "effect": {"personal": -15, "Money": 5}},
                    {"text": "Hire temporary help", "effect": {"personal": 5, "Money": -10}}
                ],
                "facts": "farmers work very hard"
            },
            {
                "season": "Fall",
                "name": "Fall event",
                "description": "You've been working too hard and your health is suffering.",
                "choices": [
                    {"text": "Take a break", "effect": {"personal": 15, "Money": -5}},
                    {"text": "Push through it", "effect": {"personal": -15, "Money": 5}},
                    {"text": "Hire temporary help", "effect": {"personal": 5, "Money": -10}}
                ],
                "facts": "farmers work very hard"
            },
            {
                "season": "Winter",
                "name": "Winter event",
                "description": "You've been working too hard and your health is suffering.",
                "choices": [
                    {"text": "Take a break", "effect": {"personal": 15, "Money": -5}},
                    {"text": "Push through it", "effect": {"personal": -15, "Money": 5}},
                    {"text": "Hire temporary help", "effect": {"personal": 5, "Money": -10}}
                ],
                "facts": "farmers work very hard"
            },
            {
                "season": "Summer",
                "name": "Summer event",
                "description": "You've been working too hard and your health is suffering.",
                "choices": [
                    {"text": "Take a break", "effect": {"personal": 15, "Money": -5}},
                    {"text": "Push through it", "effect": {"personal": -15, "Money": 5}},
                    {"text": "Hire temporary help", "effect": {"personal": 5, "Money": -10}}
                ],
                "facts": "farmers work very hard"
            }
            ]

def display_event(event):
    print(f"{event['name']}: ")
    print("")
    print(f"--{event["description"]}")
    for i, choice in enumerate(event['choices'], start=1):
        print(f"Choice {i}: {choice['text']}")

def main():
    # Your program will start here
    initial_money = 5000
    stats_start_value = 100
    crop = None
    harvest_income = 0
    while True:
        print("Welcome")
        print("Press enter to begin. ")
        input("")
        player = init_player(initial_money, stats_start_value)
        seasons = ["Summer", "Fall", "Winter", "Spring"]
        time = {"year": 1,
               "month": 1,
               "season": 0}
        events = init_events()
        spring_events = []
        summer_events = []
        fall_events = []
        winter_events = []
        for event in events:
            if event["season"] == "Spring" or event["season"] == "all":
                spring_events.append(event)
            if event["season"] == "Summer" or event["season"] == "all":
                summer_events.append(event)
            if event["season"] == "Fall" or event["season"] == "all":
                fall_events.append(event)
            if event["season"] == "Winter" or event["season"] == "all":
                winter_events.append(event)
        lose = False
        while lose == False:
            utils.clear_screen()
            print(f"{seasons[time['season']]}, year {time['year']}, month {time['month']}")
            print_stats(player)
            event = event_selection(season=seasons[time['season']], time=time, spring_events=spring_events, summer_events=summer_events, winter_events=winter_events, fall_events=fall_events)
            display_event(event)
            player_choice = input("Select a choice")
            if player_choice in range(len(event['choices'])):
                if seasons[time['season']] == "Summer" or seasons[time['season']] == "Spring" or seasons[time['season']] == "Fall" and time['month'] == 1:
                    harvest_income = event['choices'][player_choice-1]['harvest_income']
                    crop = event['choices'][player_choice-1]['text']
                else:
                    #have impact on player stats
                    pass
            print("result of choice")
            lose = check_loss(player)
            time = pass_time(time)
            if time['month'] == 3:
                player['Money'] += harvest_income
                harvest_income = 0
                crop = None
        print('you lost!')
        print("Play again? ")
        play_again = input("")
        if play_again == "y":
            pass
        elif play_again == "n":
            quit()
        #TODO create random events
        #TODO create random event display

if __name__ == "__main__":
    main()
