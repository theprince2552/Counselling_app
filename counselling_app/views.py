from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Enrollment, Payment
from django.contrib import messages
import uuid
from django.http import JsonResponse
import json
from django.views.decorators.csrf import csrf_exempt
from .models import CounsellingApplication
from django.contrib.auth import get_user_model
import razorpay
from django.views.decorators.csrf import csrf_exempt


@login_required
def counsellings_view(request):
    counsellings = [
        {"name": "JOSSA", "fee": 499},
        {"name": "CSAB", "fee": 499},
        {"name": "JAC", "fee": 499},
        {"name": "JAC Chandigarh", "fee": 499},
        {"name": "AKTU", "fee": 499},
        {"name": "HBTU", "fee": 499},
        {"name": "MMMUT", "fee": 499},

        {"name": "CSJMU", "fee": 399},
        {"name": "MPDTU", "fee": 399},
        {"name": "BITS", "fee": 399},
        {"name": "VIT", "fee": 399},
    ]

    return render(request, 'counselling_app/counsellings.html', {
        "counsellings": counsellings
    })
@login_required
def enroll_view(request):
    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect('login')

        name = request.POST.get('name')
        fee = request.POST.get('fee')

        Enrollment.objects.create(
            user=request.user,
            counselling_name=name,
            fee=fee
        )

        return redirect('dashboard')
@login_required    
def payment_view(request):
    name = request.GET.get('name')
    fee = request.GET.get('fee')

    return render(request, 'counselling_app/payment.html', {
        'name': name,
        'fee': fee
    })
@login_required
def complete_payment(request):
    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect('login')

        name = request.POST.get('name')
        fee = request.POST.get('fee')

        Enrollment.objects.create(
            user=request.user,
            counselling_name=name,
            fee=fee
        )

        return redirect('dashboard')


@login_required
def payment_view(request):
    name = request.GET.get('name')
    fee = request.GET.get('fee')

    if request.method == "POST":
        
        # 🔥 FAKE PAYMENT SUCCESS

        # 1️⃣ Payment save
        payment = Payment.objects.create(
            user=request.user,
            amount=fee,
            payment_id=str(uuid.uuid4()),  # fake id
            status="success"
        )

        # 2️⃣ Enrollment save
        if not Enrollment.objects.filter(user=request.user, counselling_name=name).exists():
            Enrollment.objects.create(
                user=request.user,
                counselling_name=name,
                fee=fee
            )
        messages.success(request, "Payment Successful & Enrollment Done 🎉")

        return redirect('dashboard')  # ya counselling page

    return render(request, 'counselling_app/payment.html', {
        'name': name,
        'fee': fee
    })

@login_required
def dashboard_view(request):
    enrollments = Enrollment.objects.filter(user=request.user)

    return render(request, 'counselling_app/dashboard.html', {
        'enrollments': enrollments
    })
User = get_user_model()

@csrf_exempt
def submit_counselling(request):
    if request.method == "POST":
        data = json.loads(request.body)

        email = data.get("email")  # frontend se bhejna hoga

        try:
            user = User.objects.get(email=email)

            CounsellingApplication.objects.create(
                user=user,
                category=data.get("category"),
                rank=data.get("rank"),
                preferred_branch=data.get("preferred_branch"),
                state=data.get("state"),
                phone=data.get("phone"),
            )

            return JsonResponse({"message": "Saved successfully"})

        except User.DoesNotExist:
            return JsonResponse({"error": "User not found"}, status=404)

    return JsonResponse({"error": "Invalid request"}, status=400)

client = razorpay.Client(auth=("rzp_test_SiUkWhOUMqQlJT", "LTkasxREDquFS2LBB31IfVu4"))

@csrf_exempt
def create_order(request):
    if request.method == "POST":
        data = json.loads(request.body or "{}")

        amount = 500  # ₹5 test (change kar sakta hai)

        order = client.order.create({
            "amount": amount * 100,
            "currency": "INR",
            "payment_capture": 1
        })

        return JsonResponse(order)

    return JsonResponse({"error": "Invalid request"}, status=400)
# Create your views here.
