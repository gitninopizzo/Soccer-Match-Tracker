
from app import app
from tables import Team, Competition, Stadium

with app.app_context():

    print("\nTEAMS")
    for team in Team.query.all():
        print(team.team_id, team.name, team.city)

    print("\nCOMPETITIONS")
    for competition in Competition.query.all():
        print(competition.competition_id, competition.name)

    print("\nSTADIUMS")
    for stadium in Stadium.query.all():
        print(stadium.stadium_id, stadium.name)
