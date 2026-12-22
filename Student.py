import pymongo

# Establishing a connection to MongoDB
client = pymongo.MongoClient("mongodb+srv://vishantsingh781:Vishant1234@cluster0.8ol2xh2.mongodb.net/?retryWrites=true&w=majority")
db = client["mydatabase"]  # Replace 'mydatabase' with your preferred database name
collection = db["students"]  # Replace 'students' with your preferred collection name

# Model for Student
class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade
        self.attendance = []

    @staticmethod
    def insert_student(student):
        student_data = {
            "name": student.name,
            "age": student.age,
            "grade": student.grade,
            "attendance": student.attendance
        }
        result = collection.insert_one(student_data)
        print("Student added with ID:", result.inserted_id)

    @staticmethod
    def get_all_students():
        students = collection.find()
        return list(students)

    @staticmethod
    def find_student_by_name(name):
        query = {"name": name}
        student = collection.find_one(query)
        return student

    @staticmethod
    def update_student(name, status):
        query = {"name": name}
        new_values = {"$push": {"attendance": status}}
        collection.update_one(query, new_values)
        print("Student updated successfully.")

    @staticmethod
    def delete_student(name):
        query = {"name": name}
        collection.delete_one(query)
        print("Student deleted successfully.")

# Example usage
if __name__ == "__main__":
    # Creating a student instance
    student1 = Student("Alice", 20, "A")

    # Inserting the student into the database
    student1.insert_student()

    # Retrieving all students
    all_students = Student.get_all_students()
    print("All students:")
    for student in all_students:
        print(student)

    # Finding a student by name
    found_student = Student.find_student_by_name("Alice")
    print("Found student:", found_student)

    # Updating a student's age
    Student.update_student("Alice", 21)

    # Deleting a student
    Student.delete_student("Alice")