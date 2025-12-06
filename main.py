import random
import farming_sim.utils as utils

#Summary 12/4:
#Basic functionality is here. All that is left is event input, balancing, and UI


#Function Creates Player Stats
def init_player(initial_money, stats_start_value):
    player = {}
    player['Money'] = initial_money
    player['Personal'] = stats_start_value
    player['Environmental'] = stats_start_value
    player['Social'] = stats_start_value
    player['Crop'] = "None"
    player['Harvest Income'] = 0
    return player

#Function Displays Player Stats
def print_stats(player):
    print("\nCurrent Stats: ")
    for name, value in player.items():
        print(f"   {name}: {value}")
    print()

#Function Passes Time
def pass_time(time):
    time['month'] +=1
    if time['month'] > 3:
        time['season'] += 1
        time['month'] = 1
    if time['season'] > 3:
        time['year'] += 1
        time['season'] = 0
    return time

#Function Checks if The Player Has lost TODO Make special loss statements for each stat reaching zero
def check_loss(player):
    if player['Money'] <= 0 or player['Personal'] <= 0 or player['Environmental'] <= 0 or player['Social'] <= 0:
        return True
    else:
        return False

#Function selects events from event lists when given the season and time TODO: complete crop options and add monthly labor cost and "effect" (mostly environmental) to them
def event_selection(season, time, spring_events, summer_events, fall_events, winter_events):
    if time['month'] == 1:
        if season == "Spring":
            event = {"name": "Choose which Spring crops to plant! ",
                    "description": "Its spring!!",
                    "choices": [
                        {"text": "Monocrop Radishes", "Harvest Income": 2000, "labor_cost_multiplier": 1.0, "effect": {"Social": 0, "Environmental": -10, "Personal": 0, "Money": -150}},
                        {"text": "Tomato and Thyme Companion Planting", "Harvest Income": 2000, "labor_cost_multiplier": 1.5, "effect": {"Social": 0, "Environmental": 10, "Personal": 0, "Money": -150}},
                        {"text": "Monocrop Carrot", "Harvest Income": 2000, "labor_cost_multiplier": 1.0, "effect": {"Social": 0, "Environmental": -10, "Personal": 0, "Money": -150}}
                    ]
                    }
        elif season == "Summer":
            event = {"name": "Choose which Summer crops to plant! ",
                    "description": "Summer time is now... ",
                    "choices": [
                        {"text": "Monocrop Tomatoes", "Harvest Income": 2000, "labor_cost_multiplier": 1.0, "effect": {"Social": 0, "Environmental": -10, "Personal": 0, "Money": -150}},
                        {"text": "Three Sisters (corn, squash, beans)", "Harvest Income": 1250, "labor_cost_multiplier": 1.5, "effect": {"Social": 0, "Environmental": 25, "Personal": 0, "Money": -90}},
                        {"text": "No-Till Cowpeas", "Harvest Income": 1250, "labor_cost_multiplier": .6, "effect": {"Social": 0, "Environmental": 0, "Personal": 10, "Money": -350}}
                    ]}
        elif season == "Fall":
            event = {"name": "Choose which Fall crops to plant! ",
                    "description": "siduf",
                    "choices": [
                        {"text": "Monocrop Corn", "Harvest Income": 2000, "labor_cost_multiplier": 1.0, "effect": {"Social": 0, "Environmental": -10, "Personal": 0, "Money": -150}},
                        {"text": "Tomato and Wheat Intercropping", "Harvest Income": 1750, "labor_cost_multiplier": 1.5, "effect": {"Social": 0, "Environmental": 15, "Personal": 0, "Money": -175}},
                        {"text": "Arugula and Beet Intercropping", "Harvest Income": 1500, "labor_cost_multiplier": 1.5, "effect": {"Social": 0, "Environmental": 25, "Personal": 0, "Money": -175}},
                    ]}    
        elif season == "Winter":
            event = random.choice(winter_events)                   
    else:
        #if wages<wage floor and labor_force > critical mass and time['year'] == 3 and season[time['season']] = "Spring" and time['month'] == 2
            #event == strike event
        if season == "Spring":
            event = random.choice(spring_events)
        elif season == "Summer":
            event = random.choice(summer_events)
        elif season == "Fall":
            event = random.choice(fall_events)
        elif season == "Winter":
            event = random.choice(winter_events)
    return event

#Function Makes a list of events (Placeholder events for now) TODO: Complete events list
def init_events():
    return [
        {
                "season": "Spring",
                "name": "Spring event",
                "description": "You've been working too hard and your health is suffering.",
                "choices": [
                    {"text": "Take a break", "effect": {"Social": 0, "Environmental": 0, "Personal": 15, "Money": -5}}, 
                    {"text": "Push through it (Lose)", "effect": {"Social": 0, "Environmental": 0, "Personal": -100, "Money": -5}},
                    {"text": "Hire temporary help", "effect": {"Social": 0, "Environmental": 0, "Personal": 15, "Money": -5}}
                ],
                "facts": "farmers work very hard"
            },
            {
                "season": "Summer",
                "name": "Deer eat your crops",
                "description": "Deer eat your crops. You suffer a loss of income.",
                "choices": [
                    {"text": "Install fences", "effect": {"Social": 0, "Environmental": -5, "Personal": 0, "Money": -10}}, 
                    {"text": "Shoot the deer with your Springfield 30 aught 6", "effect": {"Social": 0, "Environmental": 5, "Personal": 0, "Money": 10}},
                    {"text": "Do nothing", "effect": {"Social": 0, "Environmental": -5, "Personal": 0, "Money": -45}},
                ],
                "facts": "Deer feeding on crops is a common challenge faced by farmers, but there are ways to reduce and prevent it."
            },
            {
                "season": "Fall",
                "name": "Fall event",
                "description": "You've been working too hard and your health is suffering.",
                "choices": [
                    {"text": "Take a break", "effect": {"Social": 0, "Environmental": 0, "Personal": 15, "Money": -5}},
                    {"text": "Push through it", "effect": {"Social": 0, "Environmental": 0, "Personal": 15, "Money": -5}},
                    {"text": "Hire temporary help", "effect": {"Social": 0, "Environmental": 0, "Personal": 15, "Money": -5}}
                ],
                "facts": "farmers work very hard"
            },
            {
                "season": "Winter",
                "name": "Winter event",
                "description": "You've been working too hard and your health is suffering.",
                "choices": [
                    {"text": "Take a break", "effect": {"Social": 0, "Environmental": 0, "Personal": 15, "Money": -5}},
                    {"text": "Push through it", "effect": {"Social": 0, "Environmental": 0, "Personal": 15, "Money": -5}},
                    {"text": "Hire temporary help", "effect": {"Social": 0, "Environmental": 0, "Personal": 15, "Money": -5}}
                ],
                "facts": "farmers work very hard"
            },
            {
                "season": "Winter",
                "name": "Hoop house breaks",
                "description": "Strong winds broke the frame of one of your hoop houses.",
                "choices": [
                    {"text": "Pay to get the hoop house fixed", "effect": {"Social": 0, "Environmental": 0, "Personal": -5, "Money": -10}}, 
                    {"text": "Fix the hoop house yourself", "effect": {"Social": 0, "Environmental": 0, "Personal": -10, "Money": -5}},
                    {"text": "Do nothing", "effect": {"Social": 0, "Environmental": 0, "Personal": -5, "Money": -20}}
                ],
                "facts": "Winds exert high pressure on and can even break farm structures."
            }
,
            {
                "season": "Winter",
                "name": "Hail",
                "description": "Hail damages your crops, causing a slight decline in income.",
                "choices": [
                    {"text": "Continue", "effect": {"Social": 0, "Environmental": -5, "Personal": -5, "Money": -5}}, 
                ],
                "facts": "Hail is a common threat to crops, but many varieties have been developed for their natural resistance."
            }

            ]

#Displays relevant event information
def display_event(event, seasons, time):
    print(f"{event['name']}: ")
    print("")
    print(f"--{event["description"]}")
    for i, choice in enumerate(event['choices'], start=1):
        print(f"Choice {i}: {choice['text']}")
        if seasons[time['season']] == "Summer" or seasons[time['season']] == "Spring" or seasons[time['season']] == "Fall":
            if time['month'] == 1:
                print(f"    Cost: {choice['effect']['Money']}; Harvest income: {choice['Harvest Income']} | Labor Cost Multiplier {choice['labor_cost_multiplier']}")

def select_choice(seasons, time, player, event, player_choice):
    player_choice = int(player_choice)
    if 1 <= player_choice <= len(event['choices']):
        if seasons[time['season']] == "Summer" or seasons[time['season']] == "Spring" or seasons[time['season']] == "Fall":
            if time['month'] == 1:
                player['Harvest Income'] = event['choices'][player_choice-1]['Harvest Income']
                player['Crop'] = event['choices'][player_choice-1]['text']
                player['Social'] += event['choices'][player_choice-1]['effect']['Social']
                player['Personal'] += event['choices'][player_choice-1]['effect']['Personal']
                player['Environmental'] += event['choices'][player_choice-1]['effect']['Environmental']
                player['Money'] += event['choices'][player_choice-1]['effect']['Money']
                print(f"You planted {player['Crop']}!") #TODO print choice['outcome']
            else:
                player['Social'] += event['choices'][player_choice-1]['effect']['Social']
                player['Personal'] += event['choices'][player_choice-1]['effect']['Personal']
                player['Environmental'] += event['choices'][player_choice-1]['effect']['Environmental']
                player['Money'] += event['choices'][player_choice-1]['effect']['Money']
                utils.clear_screen()
                print(event['facts'])
                input("Press enter to continue. ")
        else:
            player['Social'] += event['choices'][player_choice-1]['effect']['Social']
            player['Personal'] += event['choices'][player_choice-1]['effect']['Personal']
            player['Environmental'] += event['choices'][player_choice-1]['effect']['Environmental']
            player['Money'] += event['choices'][player_choice-1]['effect']['Money']
            utils.clear_screen()
            print(event['facts'])
            input("Press enter to continue. ")
    return player


def main():
    # Setting initial values and event lists
    # Seasons
    seasons = ["Summer", "Fall", "Winter", "Spring"]
    # Events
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
    #Beginning Game Start Menu
    while True:
        initial_money = 2000
        stats_start_value = 100
        minimum_acceptable_wage = 10
        labor_force = 20
        # anger_counter = 0
        player = init_player(initial_money, stats_start_value)
        time = {"year": 1,
            "month": 1,
            "season": 0}
        print("Welcome to your farm! You have 200 acres out in rural South Carolina. " \
        "\nYou have 20 energetic laborers and a community to support! Don't let them down! ") 
        print("Press enter to begin. ")
        input("")
        lose = False
        while lose == False:
            utils.clear_screen()
            #HUD
            print(f"{seasons[time['season']]}, year {time['year']}, month {time['month']}")
            print_stats(player)
            event = event_selection(season=seasons[time['season']], time=time, spring_events=spring_events, summer_events=summer_events, winter_events=winter_events, fall_events=fall_events)
            #event choice selection validation
            while True:
                display_event(event, seasons=seasons, time=time)
                player_choice = input("Select a choice")
                if player_choice.isdigit():
                    if 1 > int(player_choice) or int(player_choice) > len(event["choices"]):
                        utils.clear_screen()
                        print(f"{seasons[time['season']]}, year {time['year']}, month {time['month']}")
                        print_stats(player)
                        print("Select a valid choice. ")
                    else:
                        break
                else:
                    utils.clear_screen()
                    print(f"{seasons[time['season']]}, year {time['year']}, month {time['month']}")
                    print_stats(player)
                    print("Select a valid choice. ")
            player = select_choice(seasons, time, player, event, player_choice)
            if time['month'] == 1:
                #Wage selection validation
                while True:
                    hourly_wage = input("What hourly wage will you pay your workers? " \
                    f"The minimum wage is {minimum_acceptable_wage} dollars."
                    "\n     Wage: $")
                    if hourly_wage.isdigit():
                        if int(hourly_wage) <= 0:
                            print("Pleae select a valid wage. ")
                        else:
                            break
                    else:
                        print("Please select a valid wage. ")
                wages = int(hourly_wage)
                if seasons[time['season']] != "Winter":
                    player["Monthly Labor Costs"] = int(wages)*labor_force*event['choices'][int(player_choice)-1]['labor_cost_multiplier']
                else:
                    player["Monthly Labor Costs"] = 0
                utils.clear_screen
                if int(wages) < minimum_acceptable_wage:
                    #if anger_counter < 3
                    print("Your workers do not like that. ")
                    player['Social'] -= 25
                    # 
                    #elif anger_counter == 3:
                    #     print("Your workers have unionized. Wages cannot go below 15. ")
                    #     minimum_acceptable_wage = 15
                    #     player['Social'] -= 30
                    #anger_counter += 1
                    #elif anger_counter == 4:
                    #   print("Your workers have seized the farm. ")
                    #   player['Social'] -= 100
                input("Press enter to continue ")
            lose = check_loss(player)
            time = pass_time(time)
            #Accounting for income and costs TODO make into function
            if time['month'] == 1:
                player['Money'] += player['Harvest Income']
                player['Harvest Income'] = 0
                player['Crop'] = "None"
            player['Money'] -= player["Monthly Labor Costs"]
        print('You lost!')
        print("Play again? ")
        while True:
            play_again = input("")
            if play_again == "y":
                break
            elif play_again == "n":
                quit()
            else:
                print("Please enter 'y' or 'n'")

if __name__ == "__main__":
    main()
