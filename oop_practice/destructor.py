# A destructor is a special method that Python may call when an object is being destroyed or garbage-collected.
class student:
    def __del__(self):
        print("object distroid")

s=student()
del s