from django.shortcuts import render, redirect
from .models import Transaction
from .forms import TransactionForm
from django.db.models import Sum
from django.db.models.functions import TruncMonth

def home(request):
    transactions = Transaction.objects.all()
    total_income = Transaction.objects.filter(type='Income').aggregate(Sum('amount'))['amount__sum'] or 0
    total_expense = Transaction.objects.filter(type='Expense').aggregate(Sum('amount'))['amount__sum'] or 0

    balance = total_income - total_expense

    monthly = Transaction.objects.annotate(
        month=TruncMonth('date')
    ).values('month').annotate(total=Sum('amount'))

    return render(request, 'home.html', {
        'transactions': transactions,
        'income': total_income,
        'expense': total_expense,
        'balance': balance,
        'monthly': monthly
    })


def add_transaction(request):
    form = TransactionForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('/')

    return render(request, 'add.html', {'form': form})

def delete_transaction(request, id):
    transaction = Transaction.objects.get(id=id)
    transaction.delete()
    return redirect('/')

def edit_transaction(request, id):
    transaction = Transaction.objects.get(id=id)
    form = TransactionForm(request.POST or None, instance=transaction)

    if form.is_valid():
        form.save()
        return redirect('/')

    return render(request, 'add.html', {'form': form})