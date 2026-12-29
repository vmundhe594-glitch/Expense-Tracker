from collections import defaultdict
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .forms import ExpenseForm
from .models import Expense



def expense_list(request):
    query = request.GET.get("category", "").strip()
    expenses = Expense.objects.all()
    if query:
        expenses = expenses.filter(category__icontains=query)
    all_expenses = Expense.objects.all()
    total = all_expenses.aggregate(value=Sum("amount"))["value"] or 0
    highest_expense = all_expenses.order_by("-amount").first()
    today = timezone.localdate()
    monthly_total = all_expenses.filter(date__year=today.year, date__month=today.month).aggregate(value=Sum("amount"))["value"] or 0
    return render(request, "expenses/expense_list.html", {"expenses":expenses,"total":total,"monthly_total":monthly_total,"highest_expense":highest_expense,"query":query})

def add_expense(request):
    form = ExpenseForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("expense_list")
    return render(request, "expenses/expense_form.html", {"form":form,"page_title":"Add Expense"})

def edit_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    form = ExpenseForm(request.POST or None, instance=expense)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("expense_list")
    return render(request, "expenses/expense_form.html", {"form":form,"page_title":"Edit Expense"})

def delete_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    if request.method == "POST":
        expense.delete()
        return redirect("expense_list")
    return render(request, "expenses/expense_confirm_delete.html", {"expense":expense})


def reports(request):
    expenses = Expense.objects.all()

    # Category-wise expense calculation
    category_rows = expenses.values("category").annotate(
        total=Sum("amount")
    ).order_by("-total")

    # Monthly expense calculation
    monthly_totals = defaultdict(lambda: 0)

    for item in expenses:
        monthly_totals[item.date.strftime("%Y-%m")] += item.amount

    monthly_rows = [
        {"month": m, "total": v}
        for m, v in sorted(monthly_totals.items(), reverse=True)
    ]

    # Prepare category chart data
    category_chart = {
        "labels": [row["category"] for row in category_rows],
        "values": [float(row["total"] or 0) for row in category_rows]
    }

    # Prepare monthly chart data
    monthly_chart = {
        "labels": sorted(monthly_totals.keys()),
        "values": [
            float(monthly_totals[m])
            for m in sorted(monthly_totals.keys())
        ]
    }

    return render(request, "expenses/reports.html", {
        "category_rows": category_rows,
        "monthly_rows": monthly_rows,
        "highest_expense": expenses.order_by("-amount").first(),
        "grand_total": expenses.aggregate(
            value=Sum("amount")
        )["value"] or 0,

        "category_chart": category_chart,
        "monthly_chart": monthly_chart,
    })
