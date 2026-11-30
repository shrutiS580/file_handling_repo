# deligation means one class gives some of its work to another class of object
# In simple words: instead of doing everything itself, a class asks another object to perform a task.
class printer:
    def print_document(self):
        print("printing document")

class computer:
    def __init__(self):
        self.printer=printer()

    def print_file(self):
        self.printer.print_document()   
        print("this function also print print_documnet function")         


c=computer()
c.print_file()        