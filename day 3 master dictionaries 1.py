'''1. Books
Create a dictionary of 3 books. Each book has a title, author, and year.

Print the author of the second book.

Print the year of the third book.'''

#solution
books = {"book_1":{"author": "Innocent","title": "Python basics", "year": "2013"},
         "book_2": {"author": "Mukwaya", "title": "python essentials", "year": "2020"},
         "book_3":{"author": "Jerin","title":"perfectiuonism trap", "year": "2022"}
         }
print(books["book_2"]["author"])
print(books["book_3"]["year"])
