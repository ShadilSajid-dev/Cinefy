from django.urls import path
from . import views  # Import views from the same directory

urlpatterns = [
    path('', views.home, name='home'),  # URL for the homepage
    path('main/', views.main, name='main'),
    path('test/', views.test, name='test'),
    path('404/', views.Err_404, name='error'),
    path('admin-login/', views.login_admin, name='admin-login'),
    path('search/', views.movie_search, name='movie_search'),
    path('movie/', views.movie, name='movie'),
    path('reg/', views.reg, name='reg'),
    path('movie-single/', views.movie_single, name='movie_single'),
    path('series-single/', views.series_single, name='series_single'),
    path('user-profile/', views.user_profile, name='user_profile'),
    path('user-rate/', views.user_rate, name='user_rate'),
    path('user-favourite/', views.userfavourite, name='userfavourite'),
    path('celebrity/', views.celebrity, name='celebrity'),
    path('celebrity-single/', views.celebrity_single, name='celebrity_single'),
    path('coming-soon/', views.coming_soon, name='coming_soon'),
    path('login/',views.login,name='Login_Page'),
    path('profile/',views.profile,name='profile'),
    path('update/',views.update,name='update'),
    path('logout/',views.logout,name='logout'),
]
