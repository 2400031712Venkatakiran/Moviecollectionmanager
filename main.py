class Movie:
    def __init__(self,movie_id,title,genre,rating):
        self.movie_id=movie_id
        self.title=title
        self.genre=genre
        self.rating=rating
    def display(self):
        return f"Movie id :{self.movie_id}\nTitle :{self.title}\nGenre :{self.genre}\nRating :{self.rating}\n"

class MovieCollection:
    def __init__(self):
        self.movies=[]
    def add_movie(self,movie):
        self.movies.append(movie)
        return f"Movie has added"

    def search_movie(self,movie_id):
        for movie in self.movies:
            if movie.movie_id==movie_id:
                return movie.display()
        return f"movie not found"
    def delete_movie(self,movie_id):
        for movie in self.movies:
            if movie.movie_id==movie_id:
                self.movies.remove(movie)
                return f"movie was deleted"
        return f"movie was not found"

    def display_movies(self):
        for movie in self.movies:
            movie.display()
def main():
    manager=MovieCollection()
    while True:
        print(f"1. Add Movie\n2. View Movies\n3. Search Movie\n4. Delete Movie\n5. Exit\n")
        choice=int(input("Enter the choice"))
        if choice==1:
            movie_id=int(input("Enter the movie id"))
            title=input("Enter the movie title")
            genre=input("Enter the genre of the movie")
            rating=input("Enter the rating of the movie")
            print(manager.add_movie(Movie(movie_id,title,genre,rating)))
        elif choice==2:
            manager.display_movies()
        elif choice==3:
            movie_id=int(input("enter the movie id"))
            print(manager.search_movie(movie_id))
        elif choice==4:
            movie_id = int(input("enter the movie id to delete the movie"))
            print(manager.delete_movie(movie_id))
        elif choice==5:
            break
