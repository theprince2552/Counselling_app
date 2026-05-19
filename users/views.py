from django.shortcuts import redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from counselling_app.models import Enrollment
from django.contrib.auth import get_user_model
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt
import json
import random
from datetime import timedelta

User = get_user_model()


# 🔢 OTP GENERATE
def generate_otp():
    return str(random.randint(100000, 999999))


# 📩 REGISTER → SEND OTP
@csrf_exempt
def register_view(request):
    if request.method == "POST":
        data = json.loads(request.body)

        email = data.get("email")
        name = data.get("name")
        password = data.get("password")

        if not email or not password:
            return JsonResponse({"error": "Email and password required"}, status=400)

        user, created = User.objects.get_or_create(email=email)

        user.name = name
        user.set_password(password)

        otp = generate_otp()
        user.otp = otp
        user.otp_created_at = timezone.now()
        user.is_verified = False
        user.save()

        from django.core.mail import send_mail
        send_mail(
            "Your OTP Code",
            f"Your OTP is {otp}",
            "theprince2552@gmail.com",
            [email],
            fail_silently=False,
        )

        return JsonResponse({"message": "OTP sent successfully"})

    return JsonResponse({"error": "Invalid request"}, status=400)


# ✅ VERIFY OTP
@csrf_exempt
def verify_otp_view(request):
    if request.method == "POST":
        data = json.loads(request.body)

        email = data.get("email")
        otp = data.get("otp")

        try:
            user = User.objects.get(email=email)

            # ⏱️ expiry check
            if timezone.now() > user.otp_created_at + timedelta(minutes=5):
                return JsonResponse({"error": "OTP expired"}, status=400)

            if user.otp != otp:
                return JsonResponse({"error": "Invalid OTP"}, status=400)

            user.is_verified = True
            user.otp = None
            user.save()

            return JsonResponse({"message": "Registration successful"})

        except User.DoesNotExist:
            return JsonResponse({"error": "User not found"}, status=404)

    return JsonResponse({"error": "Invalid request"}, status=400)


# 🔐 LOGIN (API BASED)
@csrf_exempt
def login_view(request):
    if request.method == "POST":
        data = json.loads(request.body)

        email = data.get("email")
        password = data.get("password")

        user = authenticate(request, username=email, password=password)

        if user is not None:
            if not user.is_verified:
                return JsonResponse({"error": "Please verify OTP first"}, status=400)

            login(request, user)

            return JsonResponse({
                "message": "Login successful",
                "user": {
                    "email": user.email,
                    "name": user.name,
                }
            })

        return JsonResponse({"error": "Invalid credentials"}, status=400)

    return JsonResponse({"error": "Invalid request"}, status=400)


# 📊 DASHBOARD DATA (API)
@login_required
def dashboard_view(request):
    enrollments = Enrollment.objects.filter(user=request.user)

    data = [
        {
            "id": e.id,
            "counselling_name": e.counselling_name,
            "fee": e.fee
        }
        for e in enrollments
    ]

    return JsonResponse({"enrollments": data})


# 📝 ENROLL (API)
@csrf_exempt
@login_required
def enroll_view(request):
    if request.method == "POST":
        data = json.loads(request.body)

        name = data.get("name")
        fee = data.get("fee")

        Enrollment.objects.create(
            user=request.user,
            counselling_name=name,
            fee=fee
        )

        return JsonResponse({"message": "Enrolled successfully"})

    return JsonResponse({"error": "Invalid request"}, status=400)


# 🚪 LOGOUT
def logout_view(request):
    logout(request)
    return JsonResponse({"message": "Logged out successfully"})