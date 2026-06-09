from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Humara Fake Database (Movies ki list)
movies = [
    {"id": 1, "title": "Inception", "genre": "Sci-Fi", "rating": "8.8", "review": "Mind-bending masterpiece."},
    {"id": 2, "title": "The Dark Knight", "genre": "Action", "rating": "9.0", "review": "Best superhero movie ever made."},
    {"id": 3, "title": "Interstellar", "genre": "Sci-Fi", "rating": "8.6", "review": "Emotional and visually stunning."},
    {"id": 4, "title": "Pulp Fiction", "genre": "Crime", "rating": "8.9", "review": "Brilliant dialogue and non-linear story."}
]
id_counter = 5

# 1. HOME ROUTE: Movies ko screen par dikhane ke liye
@app.route('/')
def index():
    # URL se filter check karna (jaise: /?genre=Sci-Fi)
    selected_genre = request.args.get('genre')
    
    if selected_genre:
        filtered_movies = [m for m in movies if m['genre'].lower() == selected_genre.lower()]
    else:
        filtered_movies = movies
        
    return render_template('index.html', movies=filtered_movies, current_genre=selected_genre)

# 2. ADD ROUTE: Nayi movie form se lekar list me daalne ke liye
@app.route('/add', methods=['POST'])
def add_movie():
    global id_counter
    title = request.form.get('title')
    genre = request.form.get('genre')
    rating = request.form.get('rating')
    review = request.form.get('review')
    
    if title and genre:
        new_movie = {
            "id": id_counter,
            "title": title,
            "genre": genre,
            "rating": rating if rating else "N/A",
            "review": review if review else "No review added."
        }
        movies.append(new_movie)
        id_counter += 1
        
    return redirect(url_for('index'))

# 3. DELETE ROUTE: Movie ko list se hatane ke liye
@app.route('/delete/<int:movie_id>')
def delete_movie(movie_id):
    global movies
    movies = [m for m in movies if m['id'] != movie_id]
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)