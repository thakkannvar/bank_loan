
from django.contrib import admin
from .models import LoanApplication


@admin.register(LoanApplication)
class LoanApplicationAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "customer",
        "loan_amount",
        "tenure_months",
        "monthly_income",
        "status",
        "applied_at"
    )

    list_filter = (
        "status",
        "applied_at"
    )

    search_fields = (
        "customer__username",
        "customer__email",
        "purpose"
    )

    readonly_fields = (
        "applied_at",
        "reviewed_at"
    )
