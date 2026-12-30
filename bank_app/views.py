# from django.shortcuts import render, redirect, get_object_or_404
# from django.contrib.auth import login, authenticate, logout
# from django.contrib.auth.decorators import login_required
# from django.contrib import messages
# from django.db.models import Q
# from .forms import CustomerRegistrationForm
# from .models import Customer, accounts, Status

# # Create your views here.
# def home(request):
#     return render(request,"home.html")

# def register_view(request):
#     # if request.user.is_authenticated:
#     #     return redirect('dashboard')
    
#     if request.method == 'POST':
#         form = CustomerRegistrationForm(request.POST, request.FILES)
#         if form.is_valid():
#             user = form.save()
#             login(request, user)
#             messages.success(request, 'Registration successful! Welcome to your dashboard.')
#             return redirect('home')
#         else:
#             messages.error(request, 'Please correct the errors below.')
#     else:
#         form = CustomerRegistrationForm()
    
#     return render(request, 'register.html', {'form': form})

# def login_view(request):
#     # if request.user.is_authenticated:
#     #     return redirect('dashboard')
    
#     if request.method == 'POST':
#         username = request.POST['username']
#         password = request.POST['password']
#         user = authenticate(request, username=username, password=password)
        
#         if user is not None:
#             login(request, user)
#             messages.success(request, f'Welcome back, {user.first_name}!')
#             return redirect('dashboard')
#         else:
#             messages.error(request, 'Invalid username or password.')
    
#     return render(request, 'login.html')

# def logout_view(request):
#     logout(request)
#     messages.info(request, 'You have been logged out successfully.')
#     return redirect('login')


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .forms import CustomerRegistrationForm,accountform,transaction_form
from .models import Customer,accounts,Enrollment,Transaction

# Create your views here.
def home(request):
    
    return render(request,"home.html")
    
    

def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = CustomerRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful! Welcome to your dashboard.')
            return redirect('dashboard')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = CustomerRegistrationForm()
    
    return render(request, 'register.html', {'form': form})

def account_view(request):
    

    if request.method == 'POST':
        form = accountform(request.POST, request.FILES)
        if form.is_valid():
            form = form.save()
            
            messages.success(request, 'account successful! Welcome to your SBI.')
            return redirect('dashboard')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = accountform()
    
    return render(request, 'account.html', {'form': form})

def transaction_amount(request):
    

    if request.method == 'POST':
        form = transaction_form(request.POST, request.FILES)
        if form.is_valid():
            form = form.save()
            
            messages.success(request, 'amount successful! send ')
            return redirect('dashboard')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = transaction_form()
    
    return render(request, 'transaction_amount.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('login')

@login_required
def dashboard_view(request):
    return render(request,"dashboard.html")

@login_required
def dashboard_view(request):
    try:
        customer = request.user.customer
        enrollments = Enrollment.objects.filter(customer=customer)
        enrolled_account = enrollments.filter(status='enrolled')
        pending_enrollments = enrollments.filter(status='pending')
        completed_courses = enrollments.filter(status='completed')
        
        
        context = {
            'customer': customer,
            'enrolled_account': enrolled_account,
            'pending_enrollments': pending_enrollments,
            'completed_courses': completed_courses,
            
        }
       
        
        return render(request, 'dashboard.html', context)
    except Customer.DoesNotExist:
        messages.error(request, 'Student profile not found.')
        return redirect('login')
    
def transactions(request):
    account = accounts.objects.all()
    return render(request,"transaction.html",{'account':account})
def history_ts(request):

    ts = Transaction.objects.all()
    return render(request,"history_ts.html" ,{'ts':ts})






