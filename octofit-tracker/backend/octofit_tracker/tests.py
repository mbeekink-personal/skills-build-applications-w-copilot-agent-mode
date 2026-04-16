from rest_framework.test import APITestCase
from django.urls import reverse
from .models import User, Team, Activity, Workout, LeaderboardEntry

class UserTests(APITestCase):
    def test_create_user(self):
        url = reverse('user-list')
        data = {'username': 'testuser', 'password': 'testpass123'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, 201)

class TeamTests(APITestCase):
    def test_create_team(self):
        user = User.objects.create_user(username='member', password='pass')
        url = reverse('team-list')
        data = {'name': 'TeamA', 'members': [user.id]}
        self.client.force_authenticate(user=user)
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, 201)

class ActivityTests(APITestCase):
    def test_create_activity(self):
        user = User.objects.create_user(username='active', password='pass')
        url = reverse('activity-list')
        data = {
            'user': user.id,
            'activity_type': 'run',
            'duration': 30,
            'distance': 5.0,
            'calories': 300,
            'date': '2024-01-01'
        }
        self.client.force_authenticate(user=user)
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, 201)

class WorkoutTests(APITestCase):
    def test_create_workout(self):
        user = User.objects.create_user(username='workout', password='pass')
        url = reverse('workout-list')
        data = {'name': 'Cardio', 'description': 'Cardio session'}
        self.client.force_authenticate(user=user)
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, 201)

class LeaderboardEntryTests(APITestCase):
    def test_create_leaderboard_entry(self):
        user = User.objects.create_user(username='leader', password='pass')
        url = reverse('leaderboardentry-list')
        data = {'user': user.id, 'score': 100, 'period': 'weekly'}
        self.client.force_authenticate(user=user)
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, 201)
