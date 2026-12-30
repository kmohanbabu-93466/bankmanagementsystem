from django.contrib import admin

# Register your models here.

from .models import Customer,accounts,Enrollment

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['customer_id', 'user', 'phone', 'join_date']
    search_fields = ['customer_id', 'user_username', 'user_email']

@admin.register(accounts)
class accounts(admin.ModelAdmin):
    list_display = ['ifsc_code', 'accounter_name',  'account_number']
    list_filter = ['category', 'is_active']
    search_fields = ['ifsc_code', 'accounter_name']

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['customer', 'account', 'status', 'created_date', 'grade']
    list_filter = ['status', 'created_date']
    search_fields = ['customer_userusername', 'account_ifsc_code']

