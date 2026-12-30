# from django import forms
# from django.contrib.auth.forms import UserCreationForm
# from django.contrib.auth.models import User
# from .models import Customer, Status

# class CustomerRegistrationForm(UserCreationForm):
#     email = forms.EmailField(required=True)
#     first_name = forms.CharField(max_length=30, required=True)
#     last_name = forms.CharField(max_length=30, required=True)
#     customer_id = forms.CharField(max_length=20)
#     phone = forms.CharField(max_length=15)
#     date_of_birth = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
#     address = forms.CharField(widget=forms.Textarea)
#     profile_pic = forms.ImageField(required=False)
    
#     class Meta:
#         model = User
#         fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']
    
#     def save(self, commit=True):
#         user = super().save(commit=False)
#         user.email = self.cleaned_data['email']
#         user.first_name = self.cleaned_data['first_name']
#         user.last_name = self.cleaned_data['last_name']
        
#         if commit:
#             user.save()
#             Customer.objects.create(
#                 user=user,
#                 customer_id=self.cleaned_data['student_id'],
#                 phone=self.cleaned_data['phone'],
#                 date_of_birth=self.cleaned_data['date_of_birth'],
#                 address=self.cleaned_data['address'],
#                 profile_pic=self.cleaned_data.get('profile_pic')
#             )
#         return user

# class CourseEnrollmentForm(forms.ModelForm):
#     class Meta:
#         model = Status
#         fields = []

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Customer,Enrollment,accounts,Transaction

class CustomerRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)
    customer_id = forms.CharField(max_length=20)
    phone = forms.CharField(max_length=15)
    date_of_birth = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    address = forms.CharField(widget=forms.Textarea)
    profile_pic = forms.ImageField(required=False)
    
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        
        if commit:
            user.save()
            Customer.objects.create(
                user=user,
                customer_id=self.cleaned_data['customer_id'],
                phone=self.cleaned_data['phone'],
                date_of_birth=self.cleaned_data['date_of_birth'],
                address=self.cleaned_data['address'],
                profile_pic=self.cleaned_data.get('profile_pic')
            )
        return user
class accountform(forms.ModelForm):
    
    class Meta:
        model = accounts
        fields = ['ifsc_code', 'accounter_name', 'amount','category','account_number']
    
    def save(self):
        account = super().save()
        account.ifsc_code = self.cleaned_data['ifsc_code']
        account.accounter_name = self.cleaned_data['accounter_name']

        account.account_number=self.cleaned_data['account_number']
        
        
  
        return account
    
class transaction_form(forms.ModelForm):
    
    class Meta:
        model = Transaction
        fields = ['transaction_name', 'transaction_amount', 'accounter_name']
    
    def save(self):
        transaction = super().save()
        transaction.transaction_name = self.cleaned_data['transaction_name']
        transaction.transaction_amount = self.cleaned_data['transaction_amount']

        transaction.accounter_name = self.cleaned_data['accounter_name']
        
        
  
        return transaction
    

class CourseEnrollmentForm(forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = []


