import random
import farming_sim.utils as utils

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
                    "prompt_for_wage": True,
                    "choices": [
                        {"text": "Monocrop Radishes", "Harvest Income": 2000, "labor_cost_multiplier": 1.0, "effect": {"Social": 0, "Environmental": -30, "Personal": 0, "Money": -270}},
                        {"text": "Tomato and Thyme Companion Planting", "Harvest Income": 2000, "labor_cost_multiplier": 1.5, "effect": {"Social": 0, "Environmental": 6, "Personal": 0, "Money": -270}},
                        {"text": "Monocrop Carrot", "Harvest Income": 2000, "labor_cost_multiplier": 1.0, "effect": {"Social": 0, "Environmental": -30, "Personal": 0, "Money": -270}}
                    ]
                    }
        elif season == "Summer":
            event = {"name": "Choose which Summer crops to plant! ",
                    "description": "Summer time is now... ",
                    "prompt_for_wage": True,
                    "choices": [
                        {"text": "Monocrop Tomatoes", "Harvest Income": 2000, "labor_cost_multiplier": 1.0, "effect": {"Social": 0, "Environmental": -30, "Personal": 0, "Money": -270}},
                        {"text": "Three Sisters (corn, squash, beans)", "Harvest Income": 1250, "labor_cost_multiplier": 1.5, "effect": {"Social": 0, "Environmental": 15, "Personal": 0, "Money": -162}},
                        {"text": "No-Till Cowpeas", "Harvest Income": 1250, "labor_cost_multiplier": .6, "effect": {"Social": 0, "Environmental": 0, "Personal": 6, "Money": -630}}
                    ]}
        elif season == "Fall":
            event = {"name": "Choose which Fall crops to plant! ",
                    "description": "Fall has fallen! ",
                    "prompt_for_wage": True,
                    "choices": [
                        {"text": "Monocrop Corn", "Harvest Income": 2000, "labor_cost_multiplier": 1.0, "effect": {"Social": 0, "Environmental": -30, "Personal": 0, "Money": -270}},
                        {"text": "Tomato and Wheat Intercropping", "Harvest Income": 1750, "labor_cost_multiplier": 1.5, "effect": {"Social": 0, "Environmental": 9, "Personal": 0, "Money": -315}},
                        {"text": "Arugula and Beet Intercropping", "Harvest Income": 1500, "labor_cost_multiplier": 1.5, "effect": {"Social": 0, "Environmental": 15, "Personal": 0, "Money": -315}},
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

#Function Makes a list of events (Placeholder events for now) TODO: Complete events list
def init_events():
    return [
    {
        "season": "Summer",
        "name": "Random Locust Event",
        "description": "Locusts swarm and eat your crops. You cannot sell them so you lose a source of income",
        "choices": [
            {"text": "release natural predators(ducks)", "effect": {"Social": 0, "Environmental": 0, "Personal": -30, "Money": 60}},
            {"text": "use harmful pesticides", "effect": {"Social": 0, "Environmental": -30, "Personal": 0, "Money": 60}},
            {"text": "sacrifice a portion of the fields for containment", "effect": {"Social": 0, "Environmental": 0, "Personal": -8, "Money": -180}}
        ],
        "facts": "Locusts rapidly destroy crops. "
    },
    {
        "season": "Summer",
        "name": "Deer eat your crops",
        "description": "Deer eat your crops. You suffer a loss of income",
        "choices": [
            {"text": "put in fences", "effect": {"Social": 0, "Environmental": -16, "Personal": 0, "Money": -720}},
            {"text": "shoot deer", "effect": {"Social": 0, "Environmental": 3, "Personal": 0, "Money": 120}},
            {"text": "do nothing", "effect": {"Social": 0, "Environmental": -16, "Personal": 0, "Money": -180}}
        ],
        "facts": "Deer can eat crops, and as a farmer you have to deal with them. "
    },
    {
        "season": "Summer",
        "name": "Market Fad",
        "description": "The Black Eyed Peas come out with a surprise new single named after your crop. Sales skyrocket!",
        "choices": [
            {"text": "Celebrate with \"I got a feeling\"", "effect": {"Social": 12, "Environmental": 0, "Personal": 12, "Money": 300}}
        ],
        "facts": "The Black Eyed Peas are a great band with huge influence."
    },
    {
        "season": "Summer",
        "name": "Farmers Market",
        "description": "The local community is putting on a farmers market and you have been invited to attend as a vendor. You will probably have to sell the produce yourself if you opt in.",
        "choices": [
            {"text": "Sell crops at farmers market", "effect": {"Social": 6, "Environmental": 0, "Personal": -8, "Money": 90}},
            {"text": "Do not sell crops at farmers market", "effect": {"Social": -15, "Environmental": 0, "Personal": 0, "Money": 0}}
        ],
        "facts": "Farmers markets are a great way to connect with the community and sell your produce."
    },
    {
        "season": "Fall",
        "name": "Flash Flood",
        "description": "A flash flood causes your crops to be washed away. There goes your season.",
        "choices": [
            {"text": "Apply for Emergency Aid", "effect": {"Social": 0, "Environmental": 0, "Personal": -30, "Money": -45}},
            {"text": "Install flood protection ($$$)", "effect": {"Social": 0, "Environmental": 0, "Personal": -15, "Money": -900}},
            {"text": "Do Nothing", "effect": {"Social": 0, "Environmental": 3, "Personal": 0, "Money": -1350}}
        ],
        "facts": "Flash floods exist"
    },
    {
        "season": "Fall",
        "name": "Hurricane",
        "description": "Hurricane causes damage to your crops, house, and equipment shed.",
        "choices": [
            {"text": "Apply for Emergency Aid", "effect": {"Social": 0, "Environmental": 0, "Personal": -15, "Money": -45}},
            {"text": "Deal with it", "effect": {"Social": 0, "Environmental": 3, "Personal": 0, "Money": -900}}
        ],
        "facts": "Water/wind damage took out crops so loss of income"
    },
    {
        "season": "Fall",
        "name": "Early freeze",
        "description": "A freeze came earlier than you expected and you suffer a loss of income.",
        "choices": [
            {"text": "Insulate your crops with mulch", "effect": {"Social": 0, "Environmental": 3, "Personal": -15, "Money": 60}},
            {"text": "Do nothing", "effect": {"Social": 0, "Environmental": -16, "Personal": 0, "Money": -270}}
        ],
        "facts": "Early freezes are common and damage yields"
    },
    {
        "season": "Fall",
        "name": "Unseasonal snow",
        "description": "Snow has come earlier than you expected. Do you harvest the wet grain or delay the harvest until the grain has dried?",
        "choices": [
            {"text": "Harvest now", "effect": {"Social": 0, "Environmental": 0, "Personal": -15, "Money": -450}},
            {"text": "Harvest later", "effect": {"Social": 0, "Environmental": 0, "Personal": -15, "Money": -450}}
        ],
        "facts": "Snow can increase crop moisture damage crops and damage machinery if not used properly. Most of the time snow delays the harvest."
    },
    {
        "season": "All",
        "name": "Hail",
        "description": "A surprise hailstorm blows over the farm. After the storm you find that 20 percent of your crops have been destroyed.",
        "choices": [
            {"text": "Contact Insurance", "effect": {"Social": 0, "Environmental": 0, "Personal": -8, "Money": -180}},
            {"text": "Replant", "effect": {"Social": 0, "Environmental": 0, "Personal": -30, "Money": -360}},
            {"text": "Do Nothing", "effect": {"Social": 0, "Environmental": 0, "Personal": -15, "Money": -540}}
        ],
        "facts": "Hail can cause significant damage and stress to crops."
    },
    {
        "season": "Winter",
        "name": "Home Heating Malfunctions",
        "description": "Your heat has stopped working. Your house is cold and your family is suffering.",
        "choices": [
            {"text": "Pay to fix heat ($2,000)", "effect": {"Social": 6, "Environmental": 0, "Personal": 6, "Money": -3000}},
            {"text": "Delay fixing", "effect": {"Social": -15, "Environmental": 0, "Personal": -30, "Money": 0}}
        ],
        "facts": "Heat breaks in the winter is important to fix it but it is expensive"
    },
    {
        "season": "Winter",
        "name": "Hoop House Breaks",
        "description": "Strong winds broke the frame of one of your hoop houses.",
        "choices": [
            {"text": "Pay to fix the hoop house", "effect": {"Social": 0, "Environmental": 0, "Personal": 0, "Money": -180}},
            {"text": "Fix the hoop house yourself", "effect": {"Social": 0, "Environmental": 0, "Personal": -15, "Money": -54}},
            {"text": "Do nothing", "effect": {"Social": 0, "Environmental": 0, "Personal": 0, "Money": -36}}
        ],
        "facts": "Winds exert high pressure on greenhouse frames"
    },
    {
        "season": "Winter",
        "name": "Christmas Gift",
        "description": "Your child really wants a new iPad for Christmas.",
        "choices": [
            {"text": "Buy them one", "effect": {"Social": 0, "Environmental": 0, "Personal": 9, "Money": -900}},
            {"text": "Maybe next year", "effect": {"Social": -15, "Environmental": 0, "Personal": -8, "Money": 0}}
        ],
        "facts": "On a limited income, it can be difficult to treat your family."
    },
    {
        "season": "Winter",
        "name": "Maintenance fees",
        "description": "Your greenhouse needs maintenance.",
        "choices": [
            {"text": "Pay to repair it", "effect": {"Social": 6, "Environmental": 12, "Personal": 9, "Money": -1800}},
            {"text": "Abandon it", "effect": {"Social": -8, "Environmental": -30, "Personal": -15, "Money": 0}}
        ],
        "facts": "With a limited budget, it can be difficult to maintain equipment. Extra expenses for agroecological techniques can be difficult to justify."
    },
    {
        "season": "Spring",
        "name": "Aphid infestation",
        "description": "You notice a large number of aphids on your corn, likely indicating an infestation.",
        "choices": [
            {"text": "Spray more pesticide", "effect": {"Social": 0, "Environmental": -46, "Personal": -15, "Money": -36}},
            {"text": "Introduce natural predators", "effect": {"Social": 0, "Environmental": 9, "Personal": 0, "Money": -30}},
            {"text": "Cut your losses", "effect": {"Social": 0, "Environmental": 0, "Personal": 0, "Money": 0}}
        ],
        "facts": "Aphids are very common on corn can significantly reduce yields"
    },
    {
        "season": "Spring",
        "name": "Late Freeze",
        "description": "Frost destroys newly planted crops. You have to start all over again, delaying harvest.",
        "choices": [
            {"text": "Insulate your crops with mulch", "effect": {"Social": 0, "Environmental": -16, "Personal": -23, "Money": -900}},
            {"text": "Do nothing", "effect": {"Social": 0, "Environmental": 0, "Personal": 0, "Money": -1260}}
        ],
        "facts": "Freeze events in spring are becoming more common with climate change"
    },
    {
        "season": "Spring",
        "name": "Food drive",
        "description": "There is a food drive in your area. You can donate some of your harvest.",
        "choices": [
            {"text": "Donate", "effect": {"Social": 0, "Environmental": 0, "Personal": 0, "Money": -90}},
            {"text": "Don't Donate", "effect": {"Social": -15, "Environmental": 0, "Personal": 0, "Money": 0}}
        ],
        "facts": "Donation is a great way to help those in need, but hard for farmers who are themselves in need."
    },
    {
        "season": "Spring",
        "name": "Market pressure",
        "description": "The crop you're growing is very common this year. More supply means less demand. Lower harvest income.",
        "choices": [
            {"text": "Continue", "effect": {"Social": 0, "Environmental": 0, "Personal": 0, "Money": -1800}}
        ],
        "facts": "Market pressure is a common issue for farmers, as it can lead to lower prices and reduced income."
    },
    {
        "season": "All",
        "name": "Field cultivator breaks down",
        "description": "Your field cultivator breaks down and you have to fix it.",
        "choices": [
            {"text": "Continue", "effect": {"Social": 0, "Environmental": 0, "Personal": 0, "Money": -1800}}
        ],
        "facts": "Break downs happen due to time or lack of maintenance"
    },
    {
        "season": "All",
        "name": "ICE deports workers",
        "description": "One of your workers interrupts you to say that two of their coworkers were arrested by immigration enforcement last night. The community is terrified productivity declines and some of your workers leave the area.",
        "choices": [
            {"text": "Continue", "effect": {"Social": -30, "Environmental": 0, "Personal": 0, "Money": -900}}
        ],
        "facts": "Immigration enforcement agencies often target agricultural workers and surrounding communities."
    },
    {
        "season": "All",
        "name": "Tariffs",
        "description": "The current presidential administration has imposed strict tariffs. In response major corn importers have imposed retaliatory tarrifs considerably reducing export demand. Corn prices are in free-fall.",
        "choices": [
            {"text": "Pray the tariffs are rescinded", "effect": {"Social": 0, "Environmental": 0, "Personal": 0, "Money": -900}},
            {"text": "Give up", "effect": {"Social": 0, "Environmental": 3, "Personal": -1800, "Money": 0}}
        ],
        "facts": "The current adminstration loves to arbitrarily impose tarrifs on agricultural products."
    },
    {
        "season": "All",
        "name": "Drought",
        "description": "Water scarcity casues crops to suffer.",
        "choices": [
            {"text": "use external water supply ($$$)", "effect": {"Social": 0, "Environmental": -60, "Personal": -8, "Money": -900}},
            {"text": "prioritize certain crops", "effect": {"Social": 0, "Environmental": 6, "Personal": 0, "Money": -1800}},
            {"text": "install drip irrigation to conserve water", "effect": {"Social": 0, "Environmental": 12, "Personal": -30, "Money": -900}}
        ],
        "facts": "Water scarcity is common in agricultural regions, including the American west."
    },
    {
        "season": "All",
        "name": "Worker Injury",
        "description": "One of your field workers suffers a broken finger but he does not qualify for health insurance. Will you pay for his care?",
        "choices": [
            {"text": "pay for his care", "effect": {"Social": 4, "Environmental": 0, "Personal": 2, "Money": -540}},
            {"text": "tell him to figure it out", "effect": {"Social": -11, "Environmental": 0, "Personal": -5, "Money": 0}}
        ],
        "facts": "only ~52 percent of crop workers have health insurance"
    },
    {
        "season": "All",
        "name": "Random Cancer Event",
        "description": "You get indicators suggesting you have prostate cancer.",
        "choices": [
            {"text": "get scans", "effect": {"Social": 0, "Environmental": 0, "Personal": 3, "Money": -90}},
            {"text": "do nothing", "effect": {"Social": -15, "Environmental": 0, "Personal": -180, "Money": 0}}
        ],
        "facts": "Methyl bromide found in pesticides has a significant association with prostate cancer; generally speaking there are higher incidences of cancer in agricultural areas"
    },
    {
        "season": "All",
        "name": "Death in the family",
        "description": "Someone close to you has died and you are in charge of paying for the funeral ($10,000)",
        "choices": [
            {"text": "Pay for a traditional burial ($1,000)", "effect": {"Social": 6, "Environmental": 0, "Personal": -30, "Money": -1800}},
            {"text": "cremation ($500)", "effect": {"Social": 3, "Environmental": 0, "Personal": -30, "Money": -900}}
        ],
        "facts": "Funeral costs are a significant financial burden for families, especially those with limited resources."
    },
    {
        "season": "All",
        "name": "EPA audit",
        "description": "An anonymous complaint has been filed regarding your use of pesticides. EPA sends an inspector to your farm.",
        "choices": [
            {"text": "Cooperate with EPA", "effect": {"Social": -8, "Environmental": 0, "Personal": -3, "Money": -90}}
        ],
        "facts": "No evidence is found, but you lose half of a day of work due to the unexpected interruption. This would be a Cause Inspection. The Environmental Protection Agency is responsible for carrying out such inspections under the Federal Insecticide, Fungicide and Rodenticide Act."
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
                print(f"You planted {player['Crop']}!") 
            else:
                player['Social'] += event['choices'][player_choice-1]['effect']['Social']
                player['Personal'] += event['choices'][player_choice-1]['effect']['Personal']
                player['Environmental'] += event['choices'][player_choice-1]['effect']['Environmental']
                player['Money'] += event['choices'][player_choice-1]['effect']['Money']
        else:
            player['Social'] += event['choices'][player_choice-1]['effect']['Social']
            player['Personal'] += event['choices'][player_choice-1]['effect']['Personal']
            player['Environmental'] += event['choices'][player_choice-1]['effect']['Environmental']
            player['Money'] += event['choices'][player_choice-1]['effect']['Money']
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
        if event["season"] == "Spring" or event["season"] == "All":
            spring_events.append(event)
        if event["season"] == "Summer" or event["season"] == "All":
            summer_events.append(event)
        if event["season"] == "Fall" or event["season"] == "All":
            fall_events.append(event)
        if event["season"] == "Winter" or event["season"] == "All":
            winter_events.append(event)
    #Beginning Game Start Menu
    while True:
        initial_money = 2000
        stats_start_value = 100
        minimum_acceptable_wage = 10
        labor_force = 20
        anger_counter = 0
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
                    if anger_counter < 3:
                        print("Your workers do not like that. ")
                        player['Social'] -= 25
                    elif anger_counter == 3:
                         print("Your workers have unionized. Wages cannot go below 15. ")
                         minimum_acceptable_wage = 15
                         player['Social'] -= 30
                    elif anger_counter == 4:
                       print("Your workers have seized the farm. ")
                       player['Social'] = 0
                    anger_counter += 1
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
