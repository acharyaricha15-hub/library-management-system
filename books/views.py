from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.utils import timezone
from django.core.paginator import Paginator

from .models import Book, Category
from .forms import BookForm

from members.models import Member
from transactions.models import Transaction


# =========================
# READ + SEARCH + FILTER
# =========================

@login_required
def book_list(request):

    books = Book.objects.all()

    # Search
    search = request.GET.get("search")

    if search:
        books = books.filter(
            Q(title__icontains=search) |
            Q(author__icontains=search) |
            Q(isbn__icontains=search) |
            Q(category__name__icontains=search)
        )

    # Category filter
    category = request.GET.get("category")

    if category:
        books = books.filter(category_id=category)

    # Author filter
    author = request.GET.get("author")

    if author:
        books = books.filter(author__icontains=author)

    # Availability filter
    availability = request.GET.get("availability")

    if availability == "available":
        books = books.filter(
            available_quantity__gt=0
        )

    elif availability == "unavailable":
        books = books.filter(
            available_quantity=0
        )

    # Get categories for filter dropdown
    categories = Category.objects.all()

    # Pagination
    paginator = Paginator(books, 10)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    return render(
        request,
        "books/book_list.html",
        {
            "books": page_obj,
            "page_obj": page_obj,
            "categories": categories,
            "search": search,
            "selected_category": category,
            "selected_author": author,
            "availability": availability,
        }
    )


# =========================
# CREATE
# =========================

@login_required
@permission_required(
    "books.add_book",
    raise_exception=True
)
def book_create(request):

    if request.method == "POST":

        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("book_list")

    else:
        form = BookForm()

    return render(
        request,
        "books/book_form.html",
        {
            "form": form
        }
    )


# =========================
# UPDATE
# =========================

@login_required
@permission_required(
    "books.change_book",
    raise_exception=True
)
def book_update(request, id):

    book = get_object_or_404(
        Book,
        id=id
    )

    if request.method == "POST":

        form = BookForm(
            request.POST,
            instance=book
        )

        if form.is_valid():
            form.save()
            return redirect("book_list")

    else:
        form = BookForm(
            instance=book
        )

    return render(
        request,
        "books/book_form.html",
        {
            "form": form
        }
    )


# =========================
# DELETE
# =========================

@login_required
@permission_required(
    "books.delete_book",
    raise_exception=True
)
def book_delete(request, id):

    book = get_object_or_404(
        Book,
        id=id
    )

    if request.method == "POST":

        book.delete()

        return redirect("book_list")

    return render(
        request,
        "books/book_confirm_delete.html",
        {
            "book": book
        }
    )


# =========================
# DASHBOARD
# =========================

@login_required
def dashboard(request):

    # -------------------------
    # Total Books
    # -------------------------

    total_books = Book.objects.count()


    # -------------------------
    # Available Books
    # -------------------------

    available_books = Book.objects.filter(
        available_quantity__gt=0
    ).count()


    # -------------------------
    # Issued Books
    # -------------------------

    issued_books = Transaction.objects.filter(
        status="Issued"
    ).count()


    # -------------------------
    # Total Members
    # -------------------------

    total_members = Member.objects.count()


    # -------------------------
    # Overdue Books
    # -------------------------

    today = timezone.now().date()

    overdue_books = Transaction.objects.filter(
        status="Issued",
        due_date__lt=today
    ).count()


    # -------------------------
    # Recent Transactions
    # -------------------------

    recent_transactions = (
        Transaction.objects
        .select_related("book", "member")
        .order_by("-issue_date")[:5]
    )


    # -------------------------
    # Send data to template
    # -------------------------

    return render(
        request,
        "books/dashboard.html",
        {
            "total_books": total_books,
            "available_books": available_books,
            "issued_books": issued_books,
            "total_members": total_members,
            "overdue_books": overdue_books,
            "recent_transactions": recent_transactions,
        }
    )