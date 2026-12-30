
from django.db import models

# Create your models here.
from django.contrib.auth.models import User
from django.core.validators import RegexValidator

class Customer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    customer_id = models.CharField(max_length=20, unique=True)
    phone = models.CharField(max_length=15, validators=[
        RegexValidator(regex=r'^\+?1?\d{9,15}$', message="Phone number invalid")
    ])
    date_of_birth = models.DateField()
    address = models.TextField()
    profile_pic = models.ImageField(upload_to='profiles/', blank=True, null=True)
    join_date = models.DateTimeField(auto_now_add=True)
    
    def _str_(self):
        return f"{self.user.get_full_name()} - {self.customer_id}"
    
    class Meta:
        ordering = ['-join_date']
class accounts(models.Model):
    CATEGORY_CHOICES = [
         ('main', 'Main account'),
         ('Zero', 'Zero accont'),
       ('Saving', 'Saving account')
      
    ]
    
    ifsc_code = models.CharField(max_length=10)
    accounter_name = models.CharField(max_length=200)
    category = models.CharField(max_length=9, choices=CATEGORY_CHOICES)
    account_number=models.BigIntegerField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    amount=models.BigIntegerField(default=2000)

    
    def _str_(self):
        return f"{self.ifsc_code} - {self.accounter_name}"
    
    @property
    def account_count(self):
        return self.amount
    
   

    
   
    
class Enrollment(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('Processing', 'Processing'),
        
        ('completed', 'Completed'),
    ]
    
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    account = models.ForeignKey(accounts, on_delete=models.CASCADE)
    created_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    grade = models.CharField(max_length=2, blank=True, null=True)
    
    class Meta:
        unique_together = ('customer', 'account')
        ordering = ['-created_date']
    
    def _str_(self):
        return f"{self.customer.user.username} - {self.account.ifsc_code}"
class Transaction(models.Model):
    transaction_name = models.ForeignKey(Customer, on_delete=models.CASCADE)
    bank_CHOICES = [
        ('SBI', 'SBI'),
        ('TGB', 'TGB'),
        
        ('UNION', 'UNION'),
        ('KOTAK', 'KOTAK'),
    ]
    transaction_amount=models.BigIntegerField()
    send_time=models.DateTimeField(auto_now_add=True)
    accounter_name=models.CharField(max_length=250)
    bank_type=models.CharField(max_length=50,choices=bank_CHOICES)

    def _str_(self):
        return f"{self.transaction_name} - {self.accounter_name}"
    




