
from django.urls import path
from django.contrib.auth import views as auth_views

from . import views


urlpatterns = [

    path("", views.home, name="home"),

    path(
        "register/",
        views.register_view,
        name="register"
    ),

    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="loans/login.html"
        ),
        name="login"
    ),

    path(
        "logout/",
        auth_views.LogoutView.as_view(),
        name="logout"
    ),

    path(
        "dashboard/",
        views.dashboard,
        name="dashboard"
    ),

    path(
        "apply-loan/",
        views.apply_loan,
        name="apply_loan"
    ),

    path(
        "loan-details/<int:pk>/",
        views.loan_detail,
        name="loan_detail"
    ),

    path(
        "staff/loans/",
        views.staff_loan_list,
        name="staff_loan_list"
    ),

    path(
        "staff/loans/<int:pk>/review/",
        views.review_loan,
        name="review_loan"
    ),

]
