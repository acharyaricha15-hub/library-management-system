from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from datetime import date

from .models import Transaction
from .forms import TransactionForm


FINE_RATE = 10


def transaction_list(request):

    transactions = Transaction.objects.all()

    return render(
        request,
        "transactions/transaction_list.html",
        {
            "transactions": transactions
        }
    )


def transaction_create(request):

    if request.method == "POST":

        form = TransactionForm(request.POST)

        if form.is_valid():

            transaction = form.save(commit=False)

            book = transaction.book

            # Business Logic
            if book.available_quantity > 0:

                transaction.status = "Issued"

                transaction.save()

                book.available_quantity -= 1
                book.save()

                messages.success(
                    request,
                    "Book issued successfully!"
                )

                return redirect("transaction_list")

            else:

                messages.error(
                    request,
                    "This book is not available."
                )

    else:

        form = TransactionForm()

    return render(
        request,
        "transactions/transaction_form.html",
        {
            "form": form
        }
    )


def transaction_return(request, id):

    transaction = get_object_or_404(
        Transaction,
        id=id
    )

    # Prevent returning the same book twice
    if transaction.status == "Returned":

        messages.error(
            request,
            "This book has already been returned."
        )

        return redirect("transaction_list")

    if request.method == "POST":

        return_date = date.today()

        # Calculate fine
        if return_date > transaction.due_date:

            late_days = (
                return_date - transaction.due_date
            ).days

            transaction.fine = late_days * FINE_RATE

        else:

            transaction.fine = 0

        # Update transaction
        transaction.return_date = return_date
        transaction.status = "Returned"

        # Increase available quantity
        transaction.book.available_quantity += 1
        transaction.book.save()

        transaction.save()

        messages.success(
            request,
            "Book returned successfully!"
        )

        return redirect("transaction_list")

    return render(
        request,
        "transactions/transaction_confirm_return.html",
        {
            "transaction": transaction
        }
    )

