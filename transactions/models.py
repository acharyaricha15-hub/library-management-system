from django.db import models
from books.models import Book
from members.models import Member


class Transaction(models.Model):

    STATUS_CHOICES = [
        ("Issued", "Issued"),
        ("Returned", "Returned"),
    ]

    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name="transactions"
    )

    member = models.ForeignKey(
        Member,
        on_delete=models.CASCADE,
        related_name="transactions"
    )

    issue_date = models.DateField(auto_now_add=True)

    due_date = models.DateField()

    return_date = models.DateField(
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Issued"
    )

    fine = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    def __str__(self):
        return f"{self.book.title} - {self.member.name}"


class Reservation(models.Model):

    STATUS_CHOICES = [
        ("Pending", "Pending"),
        ("Available", "Available"),
        ("Completed", "Completed"),
        ("Cancelled", "Cancelled"),
    ]

    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE
    )

    member = models.ForeignKey(
        Member,
        on_delete=models.CASCADE
    )

    reservation_date = models.DateTimeField(
        auto_now_add=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Pending"
    )

    def __str__(self):
        return f"{self.member} - {self.book}"