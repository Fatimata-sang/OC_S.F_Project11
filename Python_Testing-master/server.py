import json
from datetime import datetime
from flask import Flask, render_template, request, redirect, flash, url_for

app = Flask(__name__)
app.secret_key = 'something_special'


def loadClubs():
    with open('clubs.json') as c:
         listOfClubs = json.load(c)['clubs']
         return listOfClubs


def loadCompetitions():
    with open('competitions.json') as comps:
         listOfCompetitions = json.load(comps)['competitions']
         return listOfCompetitions


competitions = loadCompetitions()
clubs = loadClubs()


def competition_has_passed(competition):
    competition_date = datetime.fromisoformat(competition['date'])

    # Si seule la date est fournie (YYYY-MM-DD)
    if len(competition['date']) == 10:
        return competition_date.date() < datetime.now().date()

    # Si la date et l'heure sont fournies
    return competition_date <= datetime.now()

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/showSummary', methods=['POST'])
def showSummary():
    email = request.form.get('email')

    club = next(
        (club for club in clubs if club['email'] == email),
        None
    )

    if club is None:
        flash('Club not found. Please check your email address.')
        return redirect(url_for('index'))

    return render_template(
        'welcome.html',
        club=club,
        competitions=competitions
    )




@app.route('/book/<competition>/<club>')
def book(competition, club):
    foundClub = next(
        (c for c in clubs if c['name'] == club),
        None
    )

    foundCompetition = next(
        (c for c in competitions if c['name'] == competition),
        None
    )
    if competition_has_passed(foundCompetition):
        flash('You cannot book a place for a past competition.')
        return render_template(
            'welcome.html',
            club=foundClub,
            competitions=competitions
        )

    if foundClub is None or foundCompetition is None:
        flash("Unknown club or competition. Please try again.")
        return redirect(url_for('index'))

    return render_template(
        'booking.html',
        club=foundClub,
        competition=foundCompetition
    )




@app.route('/purchasePlaces', methods=['POST'])
def purchasePlaces():
    competition = next(
        (c for c in competitions if c['name'] == request.form.get('competition')),
        None
    )
    club = next(
        (c for c in clubs if c['name'] == request.form.get('club')),
        None
    )
    if competition is None or club is None:
        flash('Unknown club or competition. Please try again.')
        return redirect(url_for('index'))

    if competition_has_passed(competition):
        flash('You cannot book a place for a past competition.')
        return render_template(
            'welcome.html',
            club=club,
            competitions=competitions
        )

    if competition is None or club is None:
        flash('Unknown club or competition. Please try again.')
        return redirect(url_for('index'))
    try:
        placesRequired = int(request.form.get('places', ''))
    except (ValueError, TypeError):
        flash('Please enter a valid number of places.')
        return render_template(
            'welcome.html',
            club=club,
            competitions=competitions
        )
    if placesRequired <= 0:
        flash('You must book at least one place.')
        return render_template(
            'welcome.html',
            club=club,
            competitions=competitions
        )
    if placesRequired > 12:
        flash('You cannot book more than 12 places for a competition.')
        return render_template(
            'welcome.html',
            club=club,
            competitions=competitions
        )
    clubPoints = int(club['points'])

    if placesRequired > clubPoints:
        flash('Not enough points available.')
        return render_template(
            'welcome.html',
            club=club,
            competitions=competitions
        )

    availablePlaces = int(competition['numberOfPlaces'])

    if placesRequired > availablePlaces:
        flash('Not enough places available for this competition.')
        return render_template(
            'welcome.html',
            club=club,
            competitions=competitions
        )

    competition['numberOfPlaces'] = availablePlaces - placesRequired
    club['points'] = clubPoints - placesRequired

    flash('Great-booking complete!')
    return render_template(
        'welcome.html',
        club=club,
        competitions=competitions
    )


@app.route('/points')
def points():
    sorted_clubs = sorted(
        clubs,
        key=lambda club: int(club['points']),
        reverse=True
    )
    return render_template('points.html', clubs=sorted_clubs)


@app.route('/logout')
def logout():
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)


