from flask import Flask, jsonify, request

app = Flask(__name__)

books = [
    {"id": 1, "title": "The Quran", "author": "Allah (SWT)", "year": "610"},
    {"id": 2, "title": "The Alchemist", "author": "Paulo Coelho", "year": "1988"}
]

@app.route('/')
def index():
    return jsonify({"message": "Welcome to the Book Store API!"})

@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(books)

@app.route('/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    book = next((b for b in books if b["id"] == book_id), None)
    return jsonify(book) if book else ({"error": "Book not found"}, 404)

@app.route('/books', methods=['POST'])
def add_book():
    data = request.get_json()
    new_id = max([b["id"] for b in books], default=0) + 1
    new_book = {
        "id": new_id,
        "title": data.get("title"),
        "author": data.get("author"),
        "year": data.get("year")
    }
    books.append(new_book)
    return jsonify(new_book), 201

@app.route('/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    data = request.get_json()
    for book in books:
        if book["id"] == book_id:
            book["title"] = data.get("title", book["title"])
            book["author"] = data.get("author", book["author"])
            book["year"] = data.get("year", book["year"])
            return jsonify(book)
    return {"error": "Book not found"}, 404

@app.route('/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    global books
    books = [b for b in books if b["id"] != book_id]
    return {"message": "Book deleted (if it existed)"}, 200

if __name__ == '__main__':
    app.run(debug=True)
