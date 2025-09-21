# === apps/inventory/urls.py ===
from django.urls import path
from . import views

app_name = 'inventory'

urlpatterns = [
    path('', views.InventoryListView.as_view(), name='inventory_list'),
    path('movements/', views.MovementListView.as_view(), name='movement_list'),
    path('movements/create/', views.MovementCreateView.as_view(), name='movement_create'),
    path('stock-alerts/', views.StockAlertsView.as_view(), name='stock_alerts'),
]