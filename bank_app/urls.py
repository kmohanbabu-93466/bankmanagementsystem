from django.urls import path
from . import views

urlpatterns=[

    path('',views.home,name='home'),
    path('register/',views.register_view,name='registration'),
    path('login',views.login_view,name='login'), 
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('account/', views.account_view, name='account'),
    path('transaction/', views.transactions, name='transaction'),
    path('transaction_amount/', views.transaction_amount, name='transaction_amount'),
    path('history/', views.history_ts, name='history'),
]