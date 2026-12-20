
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import LoanApplication


# CUSTOMER REGISTRATION

class RegisterForm(UserCreationForm):

    email = forms.EmailField(required=True)

    class Meta:
        model = User

        fields = [
            "username",
            "first_name",
            "last_name",
            "email",
            "password1",
            "password2"
        ]

    def clean_email(self):

        email = self.cleaned_data["email"]

        if User.objects.filter(email__iexact=email).exists():

            raise forms.ValidationError(
                "This email is already registered."
            )

        return email


# LOAN APPLICATION

class LoanApplicationForm(forms.ModelForm):

    class Meta:

        model = LoanApplication

        fields = [
            "loan_amount",
            "tenure_months",
            "monthly_income",
            "purpose"
        ]

        widgets = {

            "loan_amount": forms.NumberInput(
                attrs={
                    "placeholder": "Enter loan amount",
                    "min": "1000"
                }
            ),

            "tenure_months": forms.NumberInput(
                attrs={
                    "placeholder": "Enter months",
                    "min": "1",
                    "max": "60"
                }
            ),

            "monthly_income": forms.NumberInput(
                attrs={
                    "placeholder": "Enter monthly income"
                }
            ),

            "purpose": forms.Textarea(
                attrs={
                    "placeholder": "Explain why you need the loan",
                    "rows": 4
                }
            ),
        }

    def clean(self):

        cleaned_data = super().clean()

        amount = cleaned_data.get("loan_amount")

        income = cleaned_data.get("monthly_income")

        if amount is not None and income is not None:

            if amount > income * 30:

                self.add_error(
                    "loan_amount",
                    "Loan amount cannot exceed 30 times monthly income."
                )

        return cleaned_data


# ADMIN REVIEW

class LoanReviewForm(forms.ModelForm):

    class Meta:

        model = LoanApplication

        fields = [
            "status",
            "admin_note"
        ]

        widgets = {

            "status": forms.Select(),

            "admin_note": forms.Textarea(
                attrs={
                    "placeholder": "Enter review remarks",
                    "rows": 4
                }
            )
        }

    def clean_status(self):

        status = self.cleaned_data["status"]

        if status == "PENDING":

            raise forms.ValidationError(
                "Select Approved or Rejected."
            )

        return status
