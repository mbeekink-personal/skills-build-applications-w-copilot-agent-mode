from django.core.management.base import BaseCommand
from django.conf import settings
from django.db import connection

from bson import ObjectId

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        db = connection.cursor().db_conn

        # Drop collections if they exist
        db.users.drop()
        db.teams.drop()
        db.activities.drop()
        db.leaderboard.drop()
        db.workouts.drop()

        # Users (superheroes)
        users = [
            {"_id": ObjectId(), "name": "Superman", "email": "superman@dc.com", "team": "dc"},
            {"_id": ObjectId(), "name": "Batman", "email": "batman@dc.com", "team": "dc"},
            {"_id": ObjectId(), "name": "Wonder Woman", "email": "wonderwoman@dc.com", "team": "dc"},
            {"_id": ObjectId(), "name": "Iron Man", "email": "ironman@marvel.com", "team": "marvel"},
            {"_id": ObjectId(), "name": "Captain America", "email": "cap@marvel.com", "team": "marvel"},
            {"_id": ObjectId(), "name": "Black Widow", "email": "widow@marvel.com", "team": "marvel"},
        ]
        db.users.insert_many(users)
        db.users.create_index("email", unique=True)

        # Teams
        teams = [
            {"_id": ObjectId(), "name": "marvel", "members": [u["name"] for u in users if u["team"] == "marvel"]},
            {"_id": ObjectId(), "name": "dc", "members": [u["name"] for u in users if u["team"] == "dc"]},
        ]
        db.teams.insert_many(teams)

        # Activities
        activities = [
            {"_id": ObjectId(), "user": "Superman", "activity": "Flight", "duration": 120},
            {"_id": ObjectId(), "user": "Batman", "activity": "Martial Arts", "duration": 90},
            {"_id": ObjectId(), "user": "Iron Man", "activity": "Suit Training", "duration": 60},
            {"_id": ObjectId(), "user": "Wonder Woman", "activity": "Lasso Practice", "duration": 80},
            {"_id": ObjectId(), "user": "Captain America", "activity": "Shield Throw", "duration": 70},
            {"_id": ObjectId(), "user": "Black Widow", "activity": "Espionage", "duration": 100},
        ]
        db.activities.insert_many(activities)

        # Leaderboard
        leaderboard = [
            {"_id": ObjectId(), "user": "Superman", "score": 1000},
            {"_id": ObjectId(), "user": "Iron Man", "score": 950},
            {"_id": ObjectId(), "user": "Batman", "score": 900},
            {"_id": ObjectId(), "user": "Wonder Woman", "score": 850},
            {"_id": ObjectId(), "user": "Captain America", "score": 800},
            {"_id": ObjectId(), "user": "Black Widow", "score": 750},
        ]
        db.leaderboard.insert_many(leaderboard)

        # Workouts
        workouts = [
            {"_id": ObjectId(), "name": "Strength Training", "suggested_for": ["Superman", "Wonder Woman"]},
            {"_id": ObjectId(), "name": "Tech Mastery", "suggested_for": ["Iron Man"]},
            {"_id": ObjectId(), "name": "Stealth", "suggested_for": ["Batman", "Black Widow"]},
            {"_id": ObjectId(), "name": "Shield Skills", "suggested_for": ["Captain America"]},
        ]
        db.workouts.insert_many(workouts)

        self.stdout.write(self.style.SUCCESS('octofit_db database populated with test data.'))
