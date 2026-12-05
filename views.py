from django.shortcuts import render,redirect
from django.contrib.auth.models import User,auth

# Create your views here.
from django.http import HttpResponse
from django.http import HttpResponseRedirect
from django.contrib import messages

def home(request):
    return HttpResponse("Welcome to Customer Dashboard")

def index(request):
    return render(request,"index.html")

def register(request):
    if request.method=="POST":
        first=request.POST['fname']
        last=request.POST['lname']
        un=request.POST['uname']
        em=request.POST['email']
        p1=request.POST['psw']
        p2=request.POST['psw1']
        if p1==p2:
            if User.objects.filter(username=un).exists():
                messages.info(request,"Username Exists")
                print("Username Exists")
                return render(request,"register.html")
            elif User.objects.filter(email=em).exists():
                messages.info(request,"Email Exists")
                return render(request,"register.html")
            else:
                user=User.objects.create_user(first_name=first,last_name=last,username=un,email=em,password=p1)
                
                return HttpResponseRedirect('login')
                
        else:
            messages.info(request,"Password Not Matching")
            return render(request,"register.html")       
    else:
        return render(request,"register.html")
    return render(request,"register.html") 

def login(request):
    if request.method=="POST":
        uname=request.POST['uname']
        psw=request.POST['psw']
        user=auth.authenticate(username=uname,password=psw)
        if user is not None:
            auth.login(request,user)
            return HttpResponseRedirect('index')
        else:
            messages.info(request,"Invalid Credentials")
            return render(request,"login.html")
    return render(request,"login.html")      

def logout(request):
    auth.logout(request)
    return HttpResponseRedirect('index') 

def diabetes(request):
    return render(request,"diabetes.html")

def diabetesprediction(request):
    if request.method=="POST":
        pregnan=int(request.POST['pregnan'])
        glu=int(request.POST['glu'])
        blood=int(request.POST['blood'])
        skin=int(request.POST['skin'])
        insu=int(request.POST['insu'])
        bmi=float(request.POST['bmi'])
        diabetes=float(request.POST['diabetes'])
        age=int(request.POST['age'])
        

        
        import pandas as pd 
        df=pd.read_csv(r"static/Dataset/diabetes (1).csv")
        print(df.head())
        print("Null Values")
        print(df.isnull().sum())
        
       
        print(df.head())
        x=df.drop("Outcome",axis=1)
        print(x)
        y=df["Outcome"]
        from sklearn.linear_model import LogisticRegression
        log=LogisticRegression()
        log.fit(x,y)
        import numpy as np 
        pred_input=np.array([[pregnan,glu,blood,skin,insu,bmi,diabetes,age]],dtype=object)
        predicted_output=log.predict(pred_input)
        return render(request,"diabetesprediction.html",{"pregnan":pregnan,"glu":glu,"blood":blood,"skin":skin,
        "insu":insu,"bmi":bmi,"diabetes":diabetes,"age":age,"prediction":predicted_output})


    return render(request,"diabetesprediction.html")



