from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from log import settings
from django.core.mail import send_mail

# Create your views here.

def home(request):
    return render(request,"authentication/index.html")

def signup(request):

    if request.method=="POST":
        username = request.POST.get('username')
        fname = request.POST['fname']
        lname = request.POST['lname']
        email = request.POST['email']
        pass1 = request.POST['pass1']
        pass2 = request.POST['pass2']

        if User.objects.filter(username=username):
            messages.error(request, "Username already exist! Try other username")
            return redirect('home')
        
        if User.objects.filter(email=email):
            messages.error(request,"Email already exist!")
            return redirect('home')
        
        if len(username)>10:
            messages.error(request,"Username must be under 10 characters")

        if pass1 != pass2:
            messages.error(request, "passwords didn't match!")

        if not username.isalnum():
            messages.error(request,"Username must be alpha-numeric")


        myuser = User.objects.create_user(username,email,pass1)
        myuser.first_name = fname
        myuser.last_name = lname 

        myuser.save()

        messages.success(request,"your account has been successfully created. We have sent you an confirmation e-mail,please confirm your e-mail to activate your account")

        # welcome Email

        subject="Welcome to Joe's login application"
        message="Hello " + myuser.first_name + "!!\n" + "welcome to my application\n Thank you for visiting\n we have also sent you an confirmation email in order to activate your account.\n\n Thanking you\n Jotheesan"
        from_email = settings.EMAIL_HOST_USER
        to_list = [myuser.email]
        send_mail(subject,message,from_email,to_list,fail_silently=True)






        return redirect('signin')        


    return render(request,"authentication/signup.html")



def signin(request):

    if request.method=='POST':
        username=request.POST['username']
        pass1=request.POST['pass1']

        user = authenticate(username=username,password=pass1)

        if user is not None:
            login(request,user)
            fname=user.first_name
            return render(request,"authentication/index.html",{'fname':fname})

        else:
            messages.error(request,"Invalid Username OR Password")
            return redirect('home')


    return render(request,"authentication/signin.html")

def signout(request):
    logout(request)
    messages.success(request,"logged out successfully!")
    return redirect('home')

