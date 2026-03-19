from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from .models import RideDb


class RideSystemTest(APITestCase):

    def setUp(self):
        # Create rider
        self.rider = User.objects.create_user(username='rider', password='1234')
        self.rider.first_name = 'rider'
        self.rider.save()

        # Create driver
        self.driver = User.objects.create_user(username='driver', password='1234')
        self.driver.first_name = 'driver'
        self.driver.save()

        # Tokens
        self.rider_token = Token.objects.create(user=self.rider)
        self.driver_token = Token.objects.create(user=self.driver)

    #Test Ride Creation
    def test_create_ride(self):
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.rider_token.key)

        response = self.client.post('/rides/', {
            "pickup_location": "Kochi",
            "dropoff_location": "Aluva"
        })

        self.assertEqual(response.status_code, 201)

    #Test Accept Ride
    def test_accept_ride(self):
        ride = RideDb.objects.create(
            rider=self.rider,
            pickup_location="Kochi",
            dropoff_location="Aluva"
        )

        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.driver_token.key)

        response = self.client.post(f'/rides/{ride.id}/accept_ride/')

        self.assertEqual(response.status_code, 200)
        ride.refresh_from_db()
        self.assertEqual(ride.driver, self.driver)

    #Test Status Update
    def test_status_update(self):
        ride = RideDb.objects.create(
            rider=self.rider,
            pickup_location="Kochi",
            dropoff_location="Aluva"
        )

        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.rider_token.key)

        response = self.client.post(f'/rides/{ride.id}/update_status/', {
            "status": "completed"
        })

        self.assertEqual(response.status_code, 200)
        ride.refresh_from_db()
        self.assertEqual(ride.status, "completed")

    #Test Auto Match
    def test_auto_match(self):
        RideDb.objects.create(
            rider=self.rider,
            pickup_location="Kochi",
            dropoff_location="Aluva"
        )

        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.driver_token.key)

        response = self.client.post('/rides/auto_match/', {
            "location": "Kochi"
        })

        self.assertEqual(response.status_code, 200)