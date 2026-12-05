from django.urls import path
from .import views

urlpatterns=[
    path("",views.home,name='homepage'),
    path('index',views.index,name='indexpage'),
    path('login',views.login,name='login'),
    path('register',views.register,name='register'),
    path('logout',views.logout,name='logout'),
    path('diabetes',views.diabetes,name='diabetes'),
    path('diabetesprediction',views.diabetesprediction,name='diabetespredict'),
    
    

]