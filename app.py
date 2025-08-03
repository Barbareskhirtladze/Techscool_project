from flask import Flask, jsonify , request
import os
import json

from list_file import find_book

app = Flask(__name__)
DATA_FILE = "books.json"

def load_books():
      if not os.path.exists(DATA_FILE):
          return []
      with open(DATA_FILE, "r") as books :
             return json.load(books)

def save_book(new_book):
    with open(DATA_FILE, "w") as books:
        json.dump(new_book,books)


@app.route("/home")
def main_page() :
    return jsonify(" This is home page."
                   " You can see the books which you like. "
                   " Also, you can add your favourite books and its authors."
                   " you can write a genre you like and you will find the list which cossists this genre's books."),200

@app.route("/my_library") # ყველა წიგნის ჩვენება
def all_books():
    books = load_books()
    found = False
    return jsonify(books),200

@app.route("/genre_books/<string:genre>") # ჟანრის მიხედვით წიგნის მოძებნა
def see_concrete_books(genre):
     books =load_books()
     genre_list_1 = [books[0], books[1], books[2], books[3], books[4]]
     genre_list_2 = [books[5], books[6], books[7], books[8], books[9]]
     genre_list_3 = [books[10], books[11], books[12], books[13], books[14]]
     genre_list_4 = [books[15], books[16], books[17], books[18], books[19]]
     genre_list_5 = [books[20], books[21], books[22], books[23], books[24]]
     for book in books:
         if genre == "Classic":
           return jsonify(genre_list_1),200
         if genre == "Romance":
             return jsonify(genre_list_2),200
         if genre == "Detective":
             return jsonify(genre_list_3),200
         if genre == "Historic":
             return jsonify(genre_list_4),200
         if genre == "Science-fiction":
             return jsonify(genre_list_5),200
         else:
            return jsonify("not found"),404


@app.route("/detail_page/<int:index>") # დეტალური გვერდის ჩვენება
def your_book(index):
    books = load_books()
    for book in books:
       if  book['id'] == index:
         return jsonify(book),200
    return jsonify("Not found"),404

@app.route("/delete/<int:book_id>",methods=['DELETE']) # წაშლის ფუნქცია
def delete_book(book_id):
    books = load_books()

    for book in books :
        if book['id'] == book_id:
            books.remove(book)
            found = True
            break
    if found:
         save_book(books)
    return jsonify({"comment":"წიგნი წარმატებით წაიშალა"}),200

@app.route("/add_book", methods=['POST'])  # წიგნის დამატება
def add_book():
     data = request.get_json()
     books = load_books()
     new_book = {
        "title": data.get("title"),
         "Author": data.get("Author"),
         "id": len(books)+1,
         "year" : data.get(int),
         "Genre": data.get("Genre"),
         "rate": data.get(int),
    }
     books.append(new_book)
     save_book(books)
     return jsonify(new_book),200

@app.route("/edit_book/<int:book_id>",methods=["PUT"] ) # წიგნის დარედაქტირება/შეფასების მიცემა
def edit_book(book_id):
    books = load_books()
    update_data = request.json

    for book in books :
        if book['id'] == book_id:
            book['title'] = update_data['title']
            book['Author'] =update_data['Author']
            book['rate'] = update_data['rate']
            save_book(books)

            return jsonify(book)
            return jsonify({"message":"წიგნი წარმატებით დარედაქტირდა"}),200

    return jsonify({"ერორია":"თქვენს მიერ არჩეული წიგნი არ მოიძებნა"}),404
app.run(debug=True)

