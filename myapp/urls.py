from django.urls import path
from . import views  # Import views from the same directory
from django.conf import settings
from django.conf.urls.static import static




urlpatterns = [
    path('', views.home, name='home'),  # URL for the homepage
    path('main/', views.main, name='main'),
    path('test/', views.test, name='test'),
    path('error/', views.Error, name='error'),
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
    path('coming_soon/', views.coming_soon, name='coming_soon'),
    path('login/', views.login_view, name='login'), 
    path('profile/',views.profile,name='profile'),
    path('logout/',views.logout,name='logout'),
    path('changepassword/',views.changepassword,name='changepassword'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('adminusers/', views.admin_users, name='admin_users'),
    path('delete_users/<int:user_id>/', views.delete_users, name='delete_user'),
   # path('movie_search_auto/', views.movie_search_auto, name='movie_search_auto'),
    path("movie/<int:movie_id>/", views.movie_detail, name="movie_detail"),
    path("movie2/<int:movie_id>/", views.movie_detail2, name="movie_detail2"),
     #path('fetch_movies/', views.fetch_all_movies, name='fetch_all_movies'),
    path('movies/', views.movie_list, name='movie_list'),
    path('Movie_search_data/', views.movie_search_data, name='movie_search_data'),
    path('edit/<int:id>/', views.edit_movie, name='movie_edit'),
    path('movies/<str:imdb_id>/', views.delete_movie, name='delete_movie'),
    path('searchapi/', views.search_movies_api, name='search_movies_api'),
    path('add-to-watchlist/<int:movie_id>/', views.add_to_watchlist, name='add_to_watchlist'),
    path('watchlist/', views.watchlist, name='watchlist'),
    path('chatbot/', views.chatbot_view, name='chatbot'),  # Chatbot UI,
    path('search_movie/', views.search_movie, name='search_movie'),
  
]
