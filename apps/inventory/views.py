# === apps/inventory/views.py ===
from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView, TemplateView
from django.urls import reverse_lazy
from django.contrib import messages
from django import forms
from django.db.models import Sum
from .models import InventoryMovement
from apps.products.models import Product

class MovementForm(forms.ModelForm):
    class Meta:
        model = InventoryMovement
        fields = ['product', 'movement_type', 'quantity', 'reason', 'notes']
        labels = {
            'product': 'Produit',
            'movement_type': 'Type de mouvement',
            'quantity': 'Quantité',
            'reason': 'Motif',
            'notes': 'Notes',
        }
        widgets = {
            'notes': forms.Textarea(attrs={'rows': 3}),
        }

class InventoryListView(LoginRequiredMixin, ListView):
    template_name = 'inventory/inventory_list.html'
    context_object_name = 'products'
    paginate_by = 10

    def get_queryset(self):
        products = Product.objects.select_related('category').all()
        # Ajouter le stock actuel pour chaque produit
        for product in products:
            movements = InventoryMovement.objects.filter(product=product)
            stock_in = sum(m.quantity for m in movements.filter(movement_type='IN'))
            stock_out = sum(m.quantity for m in movements.filter(movement_type='OUT'))
            product.current_stock = stock_in - stock_out
        return products

class MovementListView(LoginRequiredMixin, ListView):
    model = InventoryMovement
    template_name = 'inventory/movement_list.html'
    context_object_name = 'movements'
    paginate_by = 20

    def get_queryset(self):
        return InventoryMovement.objects.select_related('product', 'created_by').order_by('-created_at')

class MovementCreateView(LoginRequiredMixin, CreateView):
    model = InventoryMovement
    form_class = MovementForm
    template_name = 'inventory/movement_form.html'
    success_url = reverse_lazy('inventory:movement_list')

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        messages.success(self.request, 'Mouvement d\'inventaire enregistré avec succès.')
        return super().form_valid(form)

class StockAlertsView(LoginRequiredMixin, TemplateView):
    template_name = 'inventory/stock_alerts.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Produits avec stock faible (moins de 10)
        low_stock_products = []
        for product in Product.objects.all():
            if product.current_stock < 10:
                low_stock_products.append({
                    'product': product,
                    'current_stock': product.current_stock
                })
        
        context['low_stock_products'] = low_stock_products
        return context