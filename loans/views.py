
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db import transaction
from django.utils import timezone

from .models import LoanApplication

from .forms import (
    RegisterForm,
    LoanApplicationForm,
    LoanReviewForm
)


# HOME PAGE

def home(request):

    return render(request, "loans/home.html")


# CUSTOMER REGISTRATION

def register_view(request):

    if request.user.is_authenticated:

        return redirect("dashboard")

    form = RegisterForm(request.POST or None)

    if request.method == "POST":

        if form.is_valid():

            user = form.save()

            login(request, user)

            messages.success(
                request,
                "Registration successful."
            )

            return redirect("dashboard")

    return render(
        request,
        "loans/register.html",
        {"form": form}
    )


# CUSTOMER DASHBOARD

@login_required
def dashboard(request):

    applications = LoanApplication.objects.filter(
        customer=request.user
    )

    total_applications = applications.count()

    return render(
        request,
        "loans/dashboard.html",
        {
            "applications": applications,
            "total_applications": total_applications
        }
    )


# APPLY FOR LOAN

@login_required
def apply_loan(request):

    form = LoanApplicationForm(request.POST or None)

    if request.method == "POST":

        if form.is_valid():

            application = form.save(commit=False)

            application.customer = request.user

            application.save()

            messages.success(
                request,
                "Loan application submitted successfully."
            )

            return redirect("dashboard")

    return render(
        request,
        "loans/apply_loan.html",
        {"form": form}
    )


# CUSTOMER LOAN DETAILS

@login_required
def loan_detail(request, pk):

    application = get_object_or_404(
        LoanApplication,
        pk=pk,
        customer=request.user
    )

    return render(
        request,
        "loans/loan_details.html",
        {"application": application}
    )


# STAFF PERMISSION

def is_staff_user(user):

    return user.is_authenticated and user.is_staff


# STAFF LOAN LIST

@user_passes_test(is_staff_user, login_url="login")
def staff_loan_list(request):

    applications = LoanApplication.objects.select_related(
        "customer"
    ).all()

    return render(
        request,
        "loans/staff_loan_list.html",
        {"applications": applications}
    )


# APPROVE OR REJECT LOAN

@user_passes_test(is_staff_user, login_url="login")
def review_loan(request, pk):

    with transaction.atomic():

        application = get_object_or_404(
            LoanApplication.objects.select_for_update(),
            pk=pk
        )

        if application.status != "PENDING":

            messages.warning(
                request,
                "This loan has already been reviewed."
            )

            return redirect("staff_loan_list")

        form = LoanReviewForm(
            request.POST or None,
            instance=application
        )

        if request.method == "POST":

            if form.is_valid():

                loan = form.save(commit=False)

                loan.reviewed_at = timezone.now()

                loan.save()

                messages.success(
                    request,
                    "Loan application reviewed successfully."
                )

                return redirect("staff_loan_list")

    return render(
        request,
        "loans/review_loan.html",
        {
            "application": application,
            "form": form
        }
    )
