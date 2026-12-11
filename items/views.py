
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.views.decorators.http import require_POST

from .models import Item
from .forms import ItemForm



def home(request):
    items = Item.objects.all().order_by('-date_reported')

    search = request.GET.get('search')
    item_type = request.GET.get('item_type')
    status = request.GET.get('status')
    category = request.GET.get('category')

    if search:
        items = items.filter(item_name__icontains=search)

    if item_type:
        items = items.filter(item_type=item_type)
    if status:
        items = items.filter(status=status)
    if category:
        items = items.filter(category=category)

    # Dashboard statistics
    total_items = Item.objects.count()
    total_lost = Item.objects.filter(item_type='Lost').count()
    total_found = Item.objects.filter(item_type='Found').count()
    total_returned = Item.objects.filter(status='Returned').count()

    return render(request, 'items/home.html', {
        'items': items,
        'search': search or '',
        'selected_type': item_type or '',
        'selected_status': status or '',
        'selected_category': category or '',
        'total_items': total_items,
        'total_lost': total_lost,
        'total_found': total_found,
        'total_returned': total_returned,
    })

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {
        'form': form
    })


@login_required
def add_item(request):
    if request.method == 'POST':
        form = ItemForm(request.POST)

        if form.is_valid():
            item = form.save(commit=False)
            item.user = request.user
            item.save()

            messages.success(request, 'Item reported successfully!')
            return redirect('home')
    else:
        form = ItemForm()

    return render(request, 'items/item_form.html', {
        'form': form,
        'heading': 'Report an Item'
    })


@login_required
def my_reports(request):
    items = Item.objects.filter(
        user=request.user
    ).order_by('-date_reported')

    return render(request, 'items/my_reports.html', {
        'items': items
    })


@login_required
def edit_item(request, id):
    item = get_object_or_404(
        Item,
        id=id,
        user=request.user
    )

    if request.method == 'POST':
        form = ItemForm(request.POST, instance=item)

        if form.is_valid():
            form.save()
            messages.success(request, 'Item updated successfully!')
            return redirect('my_reports')
    else:
        form = ItemForm(instance=item)

    return render(request, 'items/item_form.html', {
        'form': form,
        'heading': 'Edit Item'
    })


@login_required
@require_POST
def delete_item(request, id):
    item = get_object_or_404(
        Item,
        id=id,
        user=request.user
    )

    item.delete()
    messages.success(request, 'Item deleted successfully!')

    return redirect('my_reports')
@login_required
@require_POST
def mark_returned(request, id):
    item = get_object_or_404(
        Item,
        id=id,
        user=request.user
    )

    item.status = 'Returned'
    item.save()

    messages.success(request, 'Item marked as returned!')

    return redirect('my_reports')
def item_detail(request, id):
    item = get_object_or_404(Item, id=id)

    return render(request, 'items/item_detail.html', {
        'item': item
    })