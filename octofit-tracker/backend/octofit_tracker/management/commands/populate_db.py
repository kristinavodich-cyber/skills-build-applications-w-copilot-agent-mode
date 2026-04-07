from django.core.management.base import BaseCommand
from django.conf import settings

from pymongo import MongoClient, ASCENDING
import datetime

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        client = MongoClient('localhost', 27017)
        db = client['octofit_db']

        # Drop collections if they exist
        db.users.drop()
        db.teams.drop()
        db.activities.drop()
        db.leaderboard.drop()
        db.workouts.drop()

        # Create unique index on email for users
        db.users.create_index([('email', ASCENDING)], unique=True)

        # Teams
        teams = [
            {'name': 'Marvel', 'description': 'Team Marvel'},
            {'name': 'DC', 'description': 'Team DC'},
        ]
        db.teams.insert_many(teams)

        # Users
        users = [
            {'name': 'Spider-Man', 'email': 'spiderman@marvel.com', 'team': 'Marvel'},
            {'name': 'Iron Man', 'email': 'ironman@marvel.com', 'team': 'Marvel'},
            {'name': 'Wonder Woman', 'email': 'wonderwoman@dc.com', 'team': 'DC'},
            {'name': 'Batman', 'email': 'batman@dc.com', 'team': 'DC'},
        ]
        db.users.insert_many(users)

        # Workouts
        workouts = [
            {'name': 'Push Ups', 'description': 'Upper body strength'},
            {'name': 'Running', 'description': 'Cardio endurance'},
        ]
        db.workouts.insert_many(workouts)

        # Activities
        activities = [
            {'user': 'spiderman@marvel.com', 'workout': 'Push Ups', 'count': 50, 'date': datetime.datetime.now()},
            {'user': 'ironman@marvel.com', 'workout': 'Running', 'count': 5, 'date': datetime.datetime.now()},
            {'user': 'wonderwoman@dc.com', 'workout': 'Push Ups', 'count': 60, 'date': datetime.datetime.now()},
            {'user': 'batman@dc.com', 'workout': 'Running', 'count': 10, 'date': datetime.datetime.now()},
        ]
        db.activities.insert_many(activities)

        # Leaderboard
        leaderboard = [
            {'user': 'spiderman@marvel.com', 'score': 100},
            {'user': 'ironman@marvel.com', 'score': 80},
            {'user': 'wonderwoman@dc.com', 'score': 120},
            {'user': 'batman@dc.com', 'score': 90},
        ]
        db.leaderboard.insert_many(leaderboard)

        self.stdout.write(self.style.SUCCESS('octofit_db database populated with test data.'))
