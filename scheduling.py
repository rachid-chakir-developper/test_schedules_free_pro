# Exemple : python3.10 scheduling.py thibaud 2025-12-01
import sys
import os
import json
from datetime import datetime

# using class static methods to manage datas easier
class File:
    @staticmethod
    def read_file(filetype)-> dict | list:
        filename = 'teams.json' if filetype=='teams' else 'schedule.json'
        if not os.path.exists(filename):
            return {} if filetype=='teams' else []
        with open(filename, "r") as f:
            return json.load(f)
    @staticmethod
    def write_in_file(filetype, data)-> None:
        try:
            filename = 'teams.json' if filetype=='teams' else 'schedule.json'
            with open(filename, 'w') as f:
                json.dump(data, f, indent=4)
        except Exception as e:
            raise ValueError("Une erreur s'est produit lors de l'écriture")

    @staticmethod
    def add_schedule(schedule: str)-> None:
        filetype = 'schedule'
        schedules= File.read_file(filetype)
        schedules.append(schedule)
        File.write_in_file(filetype, schedules)
    @staticmethod
    def list_schedule():
        print(File.read_file('schedule'))

    @staticmethod
    def set_teams(teams: dict)-> None:
        filetype = 'teams'
        File.write_in_file(filetype, teams)
    def get_teams():
        return File.read_file('teams')

    @staticmethod
    def get_squad(squad_name: str)-> None:
        filetype = 'teams'
        teams= File.read_file(filetype)
        return teams.get(squad_name)

    @staticmethod
    def add_squad(squad_name: str)-> None:
        filetype = 'teams'
        teams= File.read_file(filetype)
        teams.update({
            squad_name: {
            "lead_devs": [],
            "developers": []
        }
        })
        File.write_in_file(filetype, teams)

    @staticmethod
    def add_dev(dev_name: str, squad_name:str, position:str) -> None:
        filetype = 'teams'
        teams= File.read_file(filetype)
        teams[squad_name][position].append(dev_name)
        File.write_in_file(filetype, teams)


    @staticmethod
    def list_teams() -> None:
        print(File.read_file('teams'))
    
    
class Schedule:
        team:str
        developer:str
        date:datetime

        def __init__(self, team:str, developer: str, date: datetime):
            self.team = team
            self.developer = developer
            self.date = date

        def __repr__(self):
            return f"Schedule(team='{self.team}', developer='{self.developer}', date='{self.date}')"

class Scheduling:
    
    TEAMS = {
        "squad_1": {
            "lead_devs": ["alexandre", "wahid"],
            "developers": ["thierry", "xavier", "guillaume", "nesrine"]
        },
        "squad_2": {
            "lead_devs": ["thibaud", "jean-christophe"],
            "developers": ["olivier", "thierry", "mustapha", "lucile"]
        }
    }

    def __init__(self):
        # init a team list on file
        File.set_teams(self.TEAMS)

    def add(self, developer: str, date:str) -> bool:
        team = self._find_team_by_developer(developer=developer)    
        if not team:
             raise Exception('Team not found')

        schedule = Schedule(team=team, developer=developer, date=date)
        File.add_schedule(schedule=repr(schedule))
        print('Schedule added')
        return True
    
    def list(self):
         # display file schedule list 
         print(File.list_schedule())
    
    def _find_team_by_developer(self, developer: str) -> str | None:
         # getting a team list from the file
         self.TEAMS = File.get_teams()
         for team, members in self.TEAMS.items():
            if developer in members["lead_devs"] or developer in members["developers"]:
                 return team

    

if __name__ == '__main__':
    if len(sys.argv) != 3:
         raise Exception('Developer and date are required')

    scheduling = Scheduling()
    scheduling.add(developer=sys.argv[1], date=sys.argv[2])
    scheduling.list()
