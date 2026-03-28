from django.urls import path
from main import views

urlpatterns = [
     path('', views.index, name='index'),
     path('signup/', views.signup, name='signup'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('halls/', views.halls, name='halls'),
    path('dress/', views.dress, name='dress'),
    path('add_hall/', views.add_hall, name='add_hall'),
    path('book/<int:id>/', views.book_hall, name='book_hall'),
    ]