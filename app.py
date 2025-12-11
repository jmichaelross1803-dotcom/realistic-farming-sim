from flask import Flask, render_template, session, redirect, url_for, request
import farming_sim.main as game

app = Flask(__name__)
app.secret_key = 'ross1234'  # Required for sessions

@app.route('/')
def index():
    """Start page - welcome screen"""
    return render_template('index.html')

@app.route('/start', methods=['POST'])
def start_game():
    """Initialize a new game"""
    # Initialize player and time
    player = game.init_player(initial_money=2000, stats_start_value=100)
    time = {"year": 1, "month": 1, "season": 0}

    # Store in session
    session['player'] = player
    session['time'] = time
    session['seasons'] = ["Summer", "Fall", "Winter", "Spring"]

    # Initialize events
    events = game.init_events()
    spring_events = [e for e in events if e.get("season") == "Spring"]
    summer_events = [e for e in events if e.get("season") == "Summer"]
    fall_events = [e for e in events if e.get("season") == "Fall"]
    winter_events = [e for e in events if e.get("season") == "Winter"]

    session['spring_events'] = spring_events
    session['summer_events'] = summer_events
    session['fall_events'] = fall_events
    session['winter_events'] = winter_events

    session['anger_counter'] = 0
    session['minimum_acceptable_wage'] = 10
    session['labor_force'] = 20

    return redirect(url_for('game_view'))

@app.route('/game')
def game_view():
    """Main game view - shows current event and stats"""
    if 'player' not in session:
        return redirect(url_for('index'))

    player = session['player']
    time = session['time']
    seasons = session['seasons']

    # Get current event
    event = game.event_selection(
        season=seasons[time['season']],
        time=time,
        spring_events=session['spring_events'],
        summer_events=session['summer_events'],
        fall_events=session['fall_events'],
        winter_events=session['winter_events']
    )

    if event:
        session['current_event'] = event

    worker_message = session.pop('worker_message', None)

    harvest_income = player.get('Harvest Income', 0)
    current_season = seasons[time['season']]
    if harvest_income > 0:
        return render_template('game.html',
                         player=player,
                         time=time,
                         seasons=seasons,
                         event=event,
                         harvest_income=harvest_income,
                         worker_message=worker_message,
                         season=current_season)
    else:
        return render_template('game.html',
                         player=player,
                         time=time,
                         seasons=seasons,
                         event=event,
                         worker_message=worker_message,
                         season=current_season)

@app.route('/choice', methods=['POST'])
def make_choice():
    """Handle player choice"""
    if 'player' not in session:
        return redirect(url_for('index'))

    choice_index = int(request.form.get('choice'))
    player = session['player']
    time = session['time']
    seasons = session['seasons']

    # Get current event
    event = session.get('current_event')
    if not event:
        event = game.event_selection(
            season=seasons[time['season']],
            time=time,
            spring_events=session['spring_events'],
            summer_events=session['summer_events'],
            fall_events=session['fall_events'],
            winter_events=session['winter_events']
        )

    if time['month'] == 1 and seasons[time['season']] != 'Winter':
        if event.get('prompt_for_wage', False):
            session['pending_crop_choice'] = choice_index
            session['current_event'] = event
            return redirect(url_for('set_wage'))

    # Apply choice
    player = game.select_choice(seasons, time, player, event, choice_index)

    # Check for loss
    if game.check_loss(player):
        session['player'] = player
        return redirect(url_for('game_over'))

    # Pass time
    time = game.pass_time(time)

    # Handle harvest (if month 1 after passing time)
    if time['month'] == 1:
        player['Money'] += player.get('Harvest Income', 0)
        player['Harvest Income'] = 0
        player['Crop'] = "None"

    # Handle labor costs
    if 'Monthly Labor Costs' in player:
        player['Money'] -= player['Monthly Labor Costs']

    # Check for loss after labor costs
    if game.check_loss(player):
        session['player'] = player
        return redirect(url_for('game_over'))

    # Save updated state
    session['player'] = player
    session['time'] = time

    return redirect(url_for('game_view'))

@app.route('/wage', methods=['GET', 'POST'])
def set_wage():

    if 'player' not in session:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        wage = request.form.get('wage')
        if not wage:
            return redirect(url_for('game_view'))
        
        try:
            wage = int(wage)
        except ValueError:
            return redirect(url_for('game_view'))
        
        if wage <= 0:
            return redirect(url_for('game_view'))
        

        # Handle wage logic
        player = session['player']
        time = session['time']
        seasons = session['seasons']
        event = session.get('current_event')
        choice_index = session.get('pending_crop_choice')

        if not event or not choice_index:
            return redirect(url_for('game_view'))
        
        labor_cost_multiplier = event['choices'][choice_index-1].get('labor_cost_multiplier', 1.0)
        labor_force = session.get('labor_force', 20)
        minimum_wage = session.get('minimum_acceptable_wage', 10)
        anger_counter = session.get('anger_counter', 0)

        if seasons[time['season']] != 'Winter':
            player['Monthly Labor Costs'] = wage * labor_force * labor_cost_multiplier
        else:
            player['Monthly Labor Costs'] = 0

        worker_message = None
        if wage < minimum_wage:
            anger_counter += 1
            session['anger_counter'] = anger_counter

            if anger_counter < 3:
                player['Social'] -= 25
                worker_message = "Your workers do not like their wages."
            if anger_counter == 3:
                session['minimum_acceptable_wage'] = 15
                worker_message = "Your workers have unionized. Wages cannot go below $15."
            if anger_counter >= 4:
                player['Social'] = 0
                worker_message = "Your workers have seized control of the farm."

        player = game.select_choice(seasons, time, player, event, choice_index)
        
        if game.check_loss(player):
            session['player'] = player
            session.pop('pending_crop_choice', None)
            return redirect(url_for('game_over'))

        time = game.pass_time(time)

        if time['month'] == 1:
            player['Money'] += player.get('Harvest Income', 0)
            player['Harvest Income'] = 0
            player['Crop'] = "None"

        if 'Monthly Labor Costs' in player:
            player['Money'] -= player['Monthly Labor Costs']

        # Check for loss after labor costs
        if game.check_loss(player):
            session['player'] = player
            session.pop('pending_crop_choice', None)
            return redirect(url_for('game_over'))

        session['player'] = player
        session['time'] = time
        session.pop('pending_crop_choice', None)

        if worker_message:
            session['worker_message'] = worker_message

        return redirect(url_for('game_view'))

    if 'pending_crop_choice' not in session:
        return redirect(url_for('game_view'))

    event = session.get('current_event')
    choice_index = session.get('pending_crop_choice')

    if not event or not choice_index:
        return redirect(url_for('game_view'))

    selected_choice = event['choices'][choice_index - 1]
    minimum_wage = session.get('minimum_acceptable_wage', 10)
    labor_cost_multiplier = selected_choice.get('labor_cost_multiplier', 1.0)

    # Get current player's monthly labor costs (if any) to display
    player = session.get('player', {})
    monthly_labor_cost = player.get('Monthly Labor Costs', 0)
    
    time = session.get('time', {})
    seasons = session.get('seasons', [])
    current_season = seasons[time['season']] if time.get('season') is not None else 'Summer'

    return render_template('wage.html',
                         minimum_wage=minimum_wage,
                         selected_crop=selected_choice['text'],
                         labor_cost_multiplier=labor_cost_multiplier,
                         monthly_labor_cost=monthly_labor_cost,
                         season=current_season)

@app.route('/quit')
def quit_game():
    """Clear session and return to home page"""
    session.clear()
    return redirect(url_for('index'))

@app.route('/game-over')
def game_over():
    """Display game over screen"""
    player = session.get('player', {})
    time = session.get('time', {})
    seasons = session.get('seasons', [])
    current_season = seasons[time['season']] if time.get('season') is not None else 'Summer'
    return render_template('game_over.html', player=player, season=current_season)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
