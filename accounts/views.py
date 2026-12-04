from django.shortcuts import render,redirect
from django.contrib.auth import login,logout,authenticate
# Create your views here.

def user_login(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect("patient_list")
        return render(request,'accounts/login.html',{'error':'Invalid user or password'})
    return render(request,'accounts/login.html')

def user_logout(request):
    logout(request)
    return redirect('login')

def home(request):
    return redirect('login')