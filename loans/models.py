
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


class LoanApplication(models.Model):

    STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("APPROVED", "Approved"),
        ("REJECTED", "Rejected"),
    ]

    customer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="loan_applications"
    )

    loan_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[
            MinValueValidator(1000),
            MaxValueValidator(5000000)
        ]
    )

    tenure_months = models.PositiveIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(60)
        ]
    )

    monthly_income = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[
            MinValueValidator(1)
        ]
    )

    purpose = models.CharField(max_length=250)

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default="PENDING"
    )

    admin_note = models.TextField(blank=True)

    applied_at = models.DateTimeField(auto_now_add=True)

    reviewed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    class Meta:
        ordering = ["-applied_at"]

    def __str__(self):
        return f"{self.customer.username} - {self.loan_amount}"
