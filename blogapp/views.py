# accounts/views.py
from django.contrib.auth import authenticate
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

class SignInView(APIView):
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')

        if not email or not password:
            return Response(
                {"error": "Please provide both email and password."}, 
                status=status.HTTP_400_BAD_REQUEST
            )

        # Authenticate using Django's built-in system
        # Note: If your User model uses email as the username, this works automatically.
        user = authenticate(username=email, password=password)

        if user is not None:
            if user.is_active:
                # Generate JWT Tokens
                refresh = RefreshToken.for_user(user)
                return Response({
                    "message": "Login successful",
                    "access": str(refresh.access_token),
                    "refresh": str(refresh),
                    "user": {
                        "username": user.username,
                        "email": user.email
                    }
                }, status=status.HTTP_200_OK)
            else:
                return Response({"error": "Account is disabled."}, status=status.HTTP_403_FORBIDDEN)
        
        return Response({"error": "Invalid email or password."}, status=status.HTTP_401_UNAUTHORIZED)