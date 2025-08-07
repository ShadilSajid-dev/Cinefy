from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.hashers import make_password, check_password
from .models import Reg, Movie, Watchlist,Admin_Reg  # Assuming Watchlist and Movie models exist
import pandas as pd
import difflib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import requests


def home(request):
    if "username" in request.session:  # Check if session exists
        return render(request, "index.html", {"username": request.session["username"]})
    return render(request, "index.html")

  # Default if mood is not set


def main(request):
    movies = Movie.objects.order_by('?')[:6]  # Fetch 6 random movies
    return render(request, "main.html", {"movies": movies})


def test(request):
    return render(request, 'test.html')
def Error(request):
    return render(request, "404.html")
def login_admin(request):
    return render(request, 'admin_login.html')
def movie(request):
    return render(request, 'movie_listing.html')
def movie_search(request):
    query = request.GET.get('q', '')
    category = request.GET.get('category', '')

    movies = Movie.objects.filter(title__icontains=query) if query else []

    return render(request, 'search_results.html', {'movies': movies, 'query': query})

from django.contrib.auth.hashers import make_password  # To hash the password

from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password
from . import models
def reg(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Check if the email already exists
        if models.Reg.objects.filter(email=email).exists():
            return render(request, 'reg.html', {'error': 'Email already exists'})
        
        # Create and save the new user instance
        new_user = models.Reg(username=username, email=email, password=password)
        #new_user.set_password(password)  # Make sure the password is hashed
        new_user.password = make_password(password)  # Secure password hashing
        new_user.save()

        # Manually log the user in by storing their user ID in the session
        request.session['user_id'] = new_user.id  # Store the user ID in session

        # Redirect to the main page after successful registration
        return redirect('main')  # Redirect to the 'main' page (adjust URL name accordingly)
    
    else:
        return render(request, 'reg.html')


    
def movie_single(request):
    return render(request, 'movie_single.html')
def series_single(request):
    return render(request, 'series_single.html')
def user_profile(request):
     return render(request, 'userprofile.html', {'user': request.user})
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
 # Import the password check function
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        # Retrieve the user by email (assuming email is unique)
        user = Reg.objects.filter(email=email).first()
        
        if user and check_password(password, user.password):  # Compare hashed password
            # Authentication successful, manually set user in session
            request.session['user_id'] = user.id  # Store the user ID in the session
            return redirect('main')  # Redirect to the main page
        else:
            # Authentication failed, show error message
            return render(request, 'login.html', {'error': 'Invalid email or password'})
    
    return render(request, 'login.html')

def profile(request):
    # Check if user_id is in the session
    user_id = request.session.get('user_id')

    if user_id:
        # If user_id exists in the session, fetch the user
        try:
            user = Reg.objects.get(id=user_id)
            print(f"User ID: {user.id}")
            print(f"Username: {user.username}")
            print(f"Email: {user.email}")
            return render(request, 'userprofile.html', {'prf': user})
        except Reg.DoesNotExist:
            # If the user does not exist in the database, log them out
            return redirect('login')
    else:
        # If no user_id in session, redirect to login page
        return redirect('login')




def changepassword(request):
    if 'email' in request.session:
        email = request.session['email']
        try:
            user = models.Reg.objects.get(email=email)

            if request.method == 'POST':
                old_password = request.POST.get('old_password')
                new_password = request.POST.get('new_password')
                confirm_new_password = request.POST.get('confirm_new_password')

                # Check if old password is correct
                if not check_password(old_password, user.password):
                    alert = "<script>alert('Old password is incorrect.');window.location.href = '/changepassword/';</script>"
                    return HttpResponse(alert)

                # Check if new password and confirm new password match
                if new_password != confirm_new_password:
                    alert = "<script>alert('New password and confirmation do not match.');window.location.href = '/changepassword/';</script>"
                    return HttpResponse(alert)

                # Optionally, add password strength validation here

                # Hash and save the new password
                user.password = make_password(new_password)
                user.save()

                return redirect('profile')  # Redirect to profile page after update

            return render(request, 'userprofile.html', {'user': user})  # Display the form with current user data

        except models.Reg.DoesNotExist:
            alert = "<script>alert('User not found. Please log in again.');window.location.href = '/login/';</script>"
            return HttpResponse(alert)
    else:
        return redirect('login')

def logout(request):
    # Remove user_id from the session to log out
    if 'user_id' in request.session:
        del request.session['user_id']
    return redirect('/')  # Redirect to login page after logout

# admin-users 26/2/2025

def admin_users(request):
    users = models.Reg.objects.all()
    return render(request, 'admin_users.html', {'users': users})

def delete_users(request, user_id):
    user = get_object_or_404(Reg, id=user_id)
    if request.method == 'POST':
        user.delete()
        messages.success(request, 'User deleted successfully.')
        return redirect('admin_users')
    return render(request, 'delete_user.html', {'user': user})

def movie_search_auto(request):
    # Use the API URL to fetch popular movies (replace 'popular' with the appropriate endpoint)
    api_url = 'http://www.omdbapi.com/?s=movie&apikey=877c9451'  # This fetches a list of movies
    
    try:
        # Make the GET request to the movie API
        response = requests.get(api_url)
        response.raise_for_status()  # This will raise an exception if the request fails
        
        # Parse the response JSON and extract the movie data
        data = response.json()
        movies = data.get('Search', [])  # Get the list of movie results
        
    except requests.exceptions.RequestException as e:
        # Handle any errors that occur with the API request
        movies = []
        print(f"Error fetching data from the API: {e}")
    
    # Pass the movie data to the template
    return render(request, 'movie_search_auto.html', {'movie_data': movies})


def movie_detail(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    return render(request, "movie-detailed.html", {"movie": movie})

def movie_detail2(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    return render(request, "movie-detail2.html", {"movie": movie})


def movie_search_auto(request):
    page = 1
    all_movies_fetched = False  # Flag to track when all movies have been fetched
    while not all_movies_fetched:
        # Construct the API URL with pagination
        api_url = f'http://www.omdbapi.com/?s=movie&apikey=877c9451&page={page}'
        
        try:
            # Make the GET request to the movie API
            response = requests.get(api_url)
            response.raise_for_status()  # This will raise an exception if the request fails
            
            # Parse the response JSON and extract the movie data
            data = response.json()
            movies = data.get('Search', [])  # Get the list of movie results
            
            if not movies:  # If no movies were returned, stop fetching
                all_movies_fetched = True
            else:
                # Loop through the movies and save them in the database
                for movie_data in movies:
                    imdb_id = movie_data.get('imdbID')
                    title = movie_data.get('Title', 'N/A')
                    year = movie_data.get('Year', 'N/A')
                    poster = movie_data.get('Poster', 'N/A')  # Poster might be missing
                    
                    # Save movie data to the Movie model
                    movie, created = Movie.objects.get_or_create(
                        imdb_id=imdb_id,
                        defaults={
                            'title': title,
                            'year': year,
                            'poster': poster
                        }
                    )
                
                page += 1  # Move to the next page of results
                
        except requests.exceptions.RequestException as e:
            # Handle any errors that occur with the API request
            print(f"Error fetching data from the API: {e}")
            break  # Stop the loop if there is an error with the API request

    return render(request, 'movie_search_auto.html', {'movie_data': movies})



def fetch_all_movies(request):
    page = 1
    while True:
        # Fetch movies using a generic search term to get a list of movies (this is required by OMDB API)
        url = f"http://www.omdbapi.com/?s=movie&apikey=877c9451&page={page}"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            if data.get('Response') == 'True':  # Check if the API response is valid
                movies = data.get('Search', [])
                if not movies:  # No more movies, break the loop
                    break

                for movie_data in movies:
                    imdb_id = movie_data.get('imdbID')
                    title = movie_data.get('Title', 'N/A')
                    year = movie_data.get('Year', 'N/A')
                    poster = movie_data.get('Poster', 'N/A')  # Poster might be missing

                    # Save data to the Movie model
                    movie, created = Movie.objects.get_or_create(
                        imdb_id=imdb_id, 
                        defaults={
                            'title': title,
                            'year': year,
                            'poster': poster
                        }
                    )

                page += 1  # Move to the next page of results
            else:
                return HttpResponse(f"Error: {data.get('Error')}", status=500)
        else:
            return HttpResponse("Failed to retrieve data from the API.", status=500)

    return HttpResponse("Movies fetched and saved successfully.")


def movie_list(request):
    movies = Movie.objects.all()  # Fetch all movies from the database
    return render(request, 'movie_page.html', {'movies': movies})


def edit_movie(request, id):
    movie = get_object_or_404(Movie, id=id)  # Get the movie object from the database
    
    # If it's a POST request, handle the update logic
    if request.method == 'POST':
        movie.title = request.POST.get('title', movie.title)  # Update title (if provided)
        movie.year = request.POST.get('year', movie.year)  # Update year (if provided)
        movie.poster = request.POST.get('poster', movie.poster)  # Update poster URL (if provided)
        
        movie.save()  # Save the updated movie object to the database
        
        return redirect('movie_list')  # Redirect back to the movie list page
    
    # For GET requests, just display the movie details (without form)
    return render(request, 'movie_edit.html', {'movie': movie})


def movie_search_data(request):
    query = request.GET.get('query', '').strip()  # Get the search query

    if query:  
        movies = Movie.objects.filter(title__icontains=query)  # Filter movies by title
    else:  
        movies = Movie.objects.all()  # Return all movies if no query

    # Create an HTML response
   
    movie_list = """
    <html>
    <head>
        <title>Movie Search Results</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background-color: #f5f5f5;
                text-align: center;
            }
            .container {
                display: flex;
                flex-wrap: wrap;
                justify-content: center;
                gap: 20px;
                padding: 20px;
            }
            .card {
                background: white;
                border-radius: 10px;
                box-shadow: 0px 4px 6px rgba(0, 0, 0, 0.1);
                width: 250px;
                padding: 15px;
                text-align: center;
            }
            .card img {
                width: 100%;
                height: auto;
                border-radius: 10px;
            }
            .card h3 {
                margin: 10px 0;
                font-size: 18px;
            }
            .card p {
                font-size: 14px;
                color: #555;
            }
        </style>
    </head>
    <body>
        <h2>Movie Search Results</h2>
        <div class="container">
    """

    for movie in movies:
        movie_list += f"""
        <div class="card">
            <img src="{movie.poster}" alt="{movie.title} Poster">
            <h3>{movie.title}</h3>
            <p>{movie.genre}</p>
        </div>
        """

    movie_list += "</div></body></html>"

    return HttpResponse(movie_list)  # Return an HTML response

    return HttpResponse(movie_list) 

from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse

@csrf_exempt  # Disable CSRF for now (remove in production)
def delete_movie(request, imdb_id):
    movie = get_object_or_404(Movie, imdb_id=imdb_id)  # Ensure movie exists

    if request.method == "DELETE":
        movie.delete()
        return JsonResponse({"success": True, "message": "Movie deleted successfully."})

    return JsonResponse({"success": False, "message": "Invalid request method. Please use DELETE."}, status=400)


from django.shortcuts import render
from rest_framework.decorators import api_view


@api_view(['GET'])  # Keep this if using Django REST Framework, otherwise remove it
def search_movies_api(request):
    query = request.GET.get('q', '').strip()  # Get the query from request

    movies = Movie.objects.filter(title__icontains=query) if query else Movie.objects.all()

    # Render an HTML response using a template
    return render(request, 'search_results.html', {'movies': movies, 'query': query})


def recommend_movies(request):
    movie_name = request.GET.get("movie_name", "").strip()

    if not movie_name:
        return HttpResponse("<h2>Please enter a movie name.</h2>")

    # Fetch movie data (including poster)
    movies_data = list(Movie.objects.values('id', 'title', 'genre', 'poster'))
    movies_df = pd.DataFrame(movies_data)

    # Data cleaning
    movies_df['title'] = movies_df['title'].fillna("").str.strip()
    movies_df['genre'] = movies_df['genre'].fillna("Unknown").str.strip()
    movies_df['poster'] = movies_df['poster'].fillna("")
    movies_df['title_lower'] = movies_df['title'].str.lower()

    if movies_df.empty:
        return HttpResponse("<h2>No valid movie data available.</h2>")

    # Vectorize movie titles
    vectorizer = TfidfVectorizer(stop_words="english")
    try:
        feature_vectors = vectorizer.fit_transform(movies_df['title_lower'])
    except ValueError:
        return HttpResponse("<h2>Error: Not enough valid data to process similarity.</h2>")

    similarity = cosine_similarity(feature_vectors)

    # Find closest match
    movie_obj = Movie.objects.filter(title__icontains=movie_name).first()
    if not movie_obj:
        return HttpResponse(f"<h2>Movie '{movie_name}' not found.</h2>")

    movie_name_lower = movie_obj.title.lower()
    movie_titles_lower = movies_df['title_lower'].tolist()
    find_close_match = difflib.get_close_matches(movie_name_lower, movie_titles_lower)

    if not find_close_match:
        return HttpResponse(f"<h2>Movie '{movie_name}' not found in the database.</h2>")

    close_match = find_close_match[0]
    movie_index = movies_df[movies_df['title_lower'] == close_match].index[0]

    similarity_scores = list(enumerate(similarity[movie_index]))
    sorted_similar_movies = sorted(similarity_scores, key=lambda x: x[1], reverse=True)

    # **Exclude the selected movie from recommendations**
    sorted_similar_movies = [movie for movie in sorted_similar_movies if movie[0] != movie_index]

    # **Prepare recommended movies list**
    recommended_movies = []
    for i, movie in enumerate(sorted_similar_movies[:10]):
        index = movie[0]
        recommended_movies.append({
            "id": movies_df.loc[index, 'id'],
            "title": movies_df.loc[index, 'title'],
            "poster": movies_df.loc[index, 'poster']
        })

    return render(request, "recommendations.html", {
        "movie_obj": movie_obj,
        "recommended_movies": recommended_movies
    })

from django.shortcuts import render, redirect
from .models import Reg, Movie, Watchlist  # Assuming Watchlist and Movie models exist

def add_to_watchlist(request, movie_id):
    # Check if user_id is in the session
    user_id = request.session.get('user_id')

    if user_id:
        try:
            # Fetch the user
            user = Reg.objects.get(id=user_id)

            # Fetch the movie
            movie = Movie.objects.get(id=movie_id)

            # Add movie to the watchlist (ensure unique entries)
            watchlist_item, created = Watchlist.objects.get_or_create(user=user, movie=movie)

            if created:
                print(f"Movie '{movie.title}' added to {user.username}'s watchlist.")
            else:
                print(f"Movie '{movie.title}' is already in {user.username}'s watchlist.")

            return redirect('watchlist')  # Redirect to watchlist page
        except (Reg.DoesNotExist, Movie.DoesNotExist):
            return redirect('main')  # Redirect home if user or movie does not exist
    else:
        return redirect('login')  # Redirect to login if not authenticated


from django.shortcuts import render, redirect
from .models import Reg, Watchlist

def watchlist(request):
    # Check if user_id is in the session
    user_id = request.session.get('user_id')

    if user_id:
        try:
            user = Reg.objects.get(id=user_id)  # Fetch the user
            watchlist_movies = Watchlist.objects.filter(user=user)  # Get user's watchlist

            return render(request, 'watchlist.html', {'watchlist_movies': watchlist_movies, 'user': user})
        except Reg.DoesNotExist:
            return redirect('login')
    else:
        return redirect('login')




def chatbot_view(request):
    return render(request, "chatbot.html")

from sentence_transformers import SentenceTransformer, util
import torch
from .models import Movie

# Load the AI model once (to avoid reloading on every request)
model = SentenceTransformer('all-MiniLM-L6-v2')

def chatbot_view(request):
    if request.method == "POST":
        user_input = request.POST.get("user_input", "").strip()
        if not user_input:
            return JsonResponse({"error": "Please provide a movie description."})

        # Fetch all movies from the database
        movies = list(Movie.objects.all())

        # Filter movies with valid descriptions
        valid_movies = [movie for movie in movies if movie.plot and movie.plot.strip()]
        movie_descriptions = [movie.plot.strip() for movie in valid_movies]

        if not valid_movies:
            return JsonResponse({"error": "No movies with descriptions available in the database."})

        try:
            # Encode movie descriptions and user input
            movie_embeddings = model.encode(movie_descriptions, convert_to_tensor=True)
            query_embedding = model.encode(user_input, convert_to_tensor=True)
        except Exception as e:
            return JsonResponse({"error": f"Encoding error: {str(e)}"})

        # Compute cosine similarity
        similarities = util.pytorch_cos_sim(query_embedding, movie_embeddings)[0]

        # Get top 3 most similar movies
        num_movies = len(valid_movies)
        top_results = torch.topk(similarities, k=min(5, num_movies))

        similar_movies = []
        for idx, score in zip(top_results.indices, top_results.values):
            movie = valid_movies[idx]
            similar_movies.append({
                "id": movie.id,  # ✅ Include the movie ID
                "title": movie.title,
                "year": movie.year,
                "poster": movie.poster if movie.poster else None,  # ✅ Ensure poster URL is included
        })


        return JsonResponse({"movies": similar_movies})

    return render(request, "chatbot.html")
    
def search_movie(request):
    """Handles the movie search based on user input."""
    if request.method == "POST":
        user_input = request.POST.get("user_input", "").strip()
        print(f"User Input: {user_input}")  # Debugging line

        if not user_input:
            return JsonResponse({"error": "Please enter a movie description."})

        if movie_embeddings is None or len(movies) == 0:
            return JsonResponse({"error": "No movie data available in the database."})

        # Encode user query
        query_embedding = model.encode(user_input, convert_to_tensor=True)

        # Compute cosine similarity
        similarities = util.pytorch_cos_sim(query_embedding, movie_embeddings)[0]

        # Get top 3 similar movies
        top_results = torch.topk(similarities, k=min(3, len(movies)))

        results = []
        for idx, score in zip(top_results.indices.tolist(), top_results.values.tolist()):
            movie = movies[idx]
            print(f"Matched Movie: {movie['title']}, Score: {score}")  # Debugging line
            results.append({
                "Poster": movie['poster'],
                "title": movie['title'],
                "year": movie.get('year', 'Unknown'),
            })

        return JsonResponse({"movies": results})

    return JsonResponse({"error": "Invalid request."})



def admin_login_view(request):
    if request.method == 'POST':
        email = request.POST.get('username')
        password = request.POST.get('password')
        
        # Retrieve the user by email (assuming email is unique)
        admin = Admin_Reg.objects.filter(email=email).first()
        
        if admin and check_password(password, admin.password):  # Compare hashed password
            return redirect('main')  # Redirect to the main page
        else:
            # Authentication failed, show error message
            return render(request, 'login.html', {'error': 'Invalid email or password'})
    
    return render(request, 'login.html')
