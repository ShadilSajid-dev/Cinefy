from django.shortcuts import render,redirect,HttpResponse
from .service import fetch_movie_data
from .import models
from django.shortcuts import render

def home(request):
    if "username" in request.session:  # Check if session exists
        return render(request, "index.html", {"username": request.session["username"]})
    return render(request, "index.html")

def main(request):
    return render(request, 'main.html')
def test(request):
    return render(request, 'test.html')
def Err_404(request):
    return render(request, '404.html')
def login_admin(request):
    return render(request, 'admin-login.html')
def movie(request):
    return render(request, 'movie_listing.html')
def movie_search(request):
    query = request.GET.get('q')  # Get search query from URL parameter
    print(query)  # Debugging: Print the search query to the console
    movie_data = None


    if query:
        movie_data = fetch_movie_data(query)  # Fetch movie data using the API

    return render(request, 'movie_search.html', {'movie_data': movie_data})

def reg(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        if models.Reg.objects.filter(email=email).exists():
            return render(request, 'reg.html', {'error': 'Email already exists'})
        else:
            models.Reg(username=username, email=email, password=password).save()
            return redirect('main')
    else:
        return render(request, 'reg.html')
    
def movie_single(request):
    return render(request, 'movie_single.html')
def series_single(request):
    return render(request, 'series_single.html')
def user_profile(request):
    return render(request, 'userprofile.html')
def user_rate(request):
    return render(request, 'userrate.html')
def userfavourite(request):
    return render(request, 'userfavourite.html')
def celebrity(request):
    return render(request, 'celebritygrid02.html')
def celebrity_single(request):
    return render(request, 'celebritysingle.html')
def coming_soon(request):
    return render(request, 'comingsoon.html')
def login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        # Check if the user exists in the database
        user = models.Reg.objects.filter(email=email, password=password).first()
        if user:
            # If user exists, redirect to the main page
            request.session['email']=email
            return redirect('main')
        else:
            # If user does not exist, show an error message
            return render(request, 'login.html', {'error': 'Invalid email or password'})

    return render(request, 'login.html')


def profile(request):
    email = request.session.get('email') 
    if email:
        try:
            us = models.Reg.objects.get(email=email)
            return render(request, 'userprofile.html', {'prf': us})  # Pass a single object
        except models.Reg.DoesNotExist:
            alert = "<script>alert('User not found. Please log in again.');window.location.href = '/login/';</script>"
            return HttpResponse(alert)
    else:
        return redirect('/login/')
    
def update(request):
    if 'email' in request.session:
        email = request.session['email']
        try:
            user = models.Reg.objects.get(email=email)
            if request.method == 'POST':
                user.username = request.POST.get('username')  # Fixed typo from 'usrename'
                user.password = request.POST.get('password')
                user.save()
                return redirect('profile')  # Redirect to profile page after update
            return render(request, 'update_profile.html', {'user': user})  # Display the form with current user data
        except models.Reg.DoesNotExist:
            alert = "<script>alert('User not found. Please log in again.');window.location.href = '/login/';</script>"
            return HttpResponse(alert)
    else:
        return redirect('login')
def logout(request):
    if 'email' in request.session:
        del request.session['email']
    return redirect('home')
