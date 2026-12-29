from django import forms
from .models import Transaction, Reservation


class TransactionForm(forms.ModelForm):

    class Meta:
        model = Transaction

        fields = [
            "book",
            "member",
            "due_date",
        ]

        widgets = {
            "due_date": forms.DateInput(
                attrs={
                    "type": "date"
                }
            ),
        }


class ReservationForm(forms.ModelForm):

    class Meta:
        model = Reservation

        fields = [
            "book",
        ]