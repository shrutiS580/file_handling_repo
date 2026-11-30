# def calculate_fine(fine):
#         if fine() > 7:
#             extra_days = fine() - 7
#             fine = extra_days * 5
#             return fine
#         else:
#             return 0
# fine.py

def calculate_fine(book_days):
    if book_days > 7:
        extra_days = book_days - 7
        fine = extra_days * 5
        return fine
    else:
        return 0
        