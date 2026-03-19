from django.shortcuts import render
from django.contrib.auth import authenticate
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.authtoken.models import Token
from Rides.serializers import UserSerializer , RideSerializer
from Rides.models import RideDb
from rest_framework import status, permissions, viewsets

# Create your views here.

class UserViewSet(viewsets.ViewSet):

    # Register API
    @action(detail=False, methods=['post'])
    def register(self, request):
        serializer = UserSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.save()

            # Create token for new user
            token, created = Token.objects.get_or_create(user=user)

            return Response(
                {
                    "message": "User registered successfully",
                    "token": token.key
                },
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # Login API
    @action(detail=False, methods=['post'])
    def login(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(username=username, password=password)

        if user:
            token, created = Token.objects.get_or_create(user=user)

            return Response(
                {
                    "message": "Login successful",
                    "token": token.key
                },
                status=status.HTTP_200_OK
            )

        return Response(
            {"error": "Invalid username or password"},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    #Logout API
    @action(detail=False, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def logout(self, request):
        request.user.auth_token.delete()
        return Response({"message": "Logged out successfully"})

class RideViewSet(viewsets.ModelViewSet):
    queryset = RideDb.objects.all()
    serializer_class = RideSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(rider=self.request.user)

    @action(detail=True, methods=['post'])
    def update_status(self, request, pk=None):
        ride = self.get_object()
        status_value = request.data.get('status')

        ride.status = status_value
        ride.save()

        return Response({"message": "Status updated"})
    
    # Manual Accept
    @action(detail=True, methods=['post'])
    def accept_ride(self, request, pk=None):
        ride = self.get_object()

        #Check role
        if request.user.first_name != 'driver':
            return Response(
                {"error": "Only drivers can accept rides"},
                status=status.HTTP_403_FORBIDDEN
            )

        # Check if already accepted
        if ride.driver is not None:
            return Response(
                {"error": "Ride already accepted"},
                status=status.HTTP_400_BAD_REQUEST
            )

        ride.driver = request.user
        ride.status = 'accepted'
        ride.save()

        return Response({"message": "Ride accepted successfully"})

    # Auto Match
    @action(detail=False, methods=['post'])
    def auto_match(self, request):
        driver_location = request.data.get('location')

        #Check role
        if request.user.first_name != 'driver':
            return Response(
                {"error": "Only drivers can use auto match"},
                status=403
            )

        if not driver_location:
            return Response({"error": "Location required"}, status=400)

        available_rides = RideDb.objects.filter(
            driver__isnull=True,
            status='requested'
        )

        matched_ride = None

        # Match by location
        for ride in available_rides:
            if ride.pickup_location.lower() == driver_location.lower():
                matched_ride = ride
                break

        # fallback
        if not matched_ride and available_rides.exists():
            matched_ride = available_rides.first()

        if not matched_ride:
            return Response({"message": "No rides available"}, status=404)

        matched_ride.driver = request.user
        matched_ride.status = 'accepted'
        matched_ride.save()

        return Response({
            "message": "Ride matched successfully",
            "ride_id": matched_ride.id
        })

    # Auto Accept
    @action(detail=True, methods=['post'])
    def update_location(self, request, pk=None):
        ride = self.get_object()

        location = request.data.get('current_location')

        if not location:
            return Response({"error": "Location required"}, status=400)

        ride.current_location = location
        ride.save()

        return Response({"message": "Location updated"})
    
