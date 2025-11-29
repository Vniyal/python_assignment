#1st question
def finance_tracker():
    try:
        income = float(input("Enter your income: "))
        expenses = list(map(float, input("Enter expenses (comma-separated): ").split(',')))
        total_expenses = sum(expenses)
        savings = income - total_expenses
        savings_percentage = (savings / income) * 100 if income > 0 else 0

        if total_expenses < income * 0.3:
            category = "LOW"
            message = "Good control!"
        elif total_expenses < income * 0.7:
            category = "MODERATE"
            message = "Be careful!"
        else:
            category = "HIGH"
            message = "Financial Risk!"

        print(f"Savings Percentage: {savings_percentage:.2f}%")
        print(f"Spending Category: {category}")
        print(f"Suggestion: {message}")
    except Exception as e:
        print(f"Error: {e}")

finance_tracker()



#3rd question
def add_record():
    name = input("Name: ")
    vaccine = input("Vaccine: ")
    date = input("Date: ")
    with open("vaccination_records.txt", "a") as f:
        f.write(f"{name},{vaccine},{date}\n")

def read_records():
    with open("vaccination_records.txt", "r") as f:
        print("Name\tVaccine\tDate")
        for line in f:
            print(line.strip().replace(",", "\t"))

add_record()
read_records()

#4th question
library = {}
book_ids = set()

def add_book():
    book_id = input("Book ID: ")
    if book_id in book_ids:
        print("Duplicate ID!")
        return
    name = input("Name: ")
    author = input("Author: ")
    category = input("Category: ")
    library[book_id] = {"name": name, "author": author, "category": category}
    book_ids.add(book_id)

def search_books(keyword):
    for book_id, info in library.items():
        if keyword in info['name']:
            print(f"{book_id}: {info}")

def update_delete_book():
    book_id = input("Book ID: ")
    if book_id in library:
        action = input("Update or Delete? ")
        if action == "Update":
            library[book_id]["name"] = input("New Name: ")
        elif action == "Delete":
            del library[book_id]
            book_ids.remove(book_id)

def save_load_records():
    import json
    with open("library.json", "w") as f:
        json.dump({"library": library, "book_ids": list(book_ids)}, f)
    with open("library.json", "r") as f:
        data = json.load(f)
        library.update(data["library"])
        book_ids.update(data["book_ids"])

                                        #ASSIGNMENT-2
                                        #PART-A

#1st question
from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, name):
        self._name = name  

    @abstractmethod
    def make_sound(self):
        pass

class Dog(Animal):
    def make_sound(self):
        return "Woof!"

class Cat(Animal):
    def make_sound(self):
        return "Meow!"

animals = [Dog("Buddy"), Cat("Whiskers")]
for animal in animals:
    print(f"{animal._name}: {animal.make_sound()}")


#2nd question
class Vehicle:
    def calculate_fare(self, distance):
        pass

class Auto(Vehicle):
    def calculate_fare(self, distance):
        return distance * 10

class Bike(Vehicle):
    def calculate_fare(self, distance):
        return distance * 5

class Sedan(Vehicle):
    def calculate_fare(self, distance):
        return distance * 15

vehicles = [Auto(), Bike(), Sedan()]
for v in vehicles:
    print(v.calculate_fare(10))


#3rd question
class Staff:
    def __init__(self, name, role):
        self.name = name
        self.role = role

    def display_info(self):
        print(f"Name: {self.name}, Role: {self.role}")

class Doctor(Staff):
    def perform_surgery(self):
        print("Performing surgery.")

class Nurse(Staff):
    def assist_patient(self):
        print("Assisting patient.")

doctor = Doctor("Dr. Smith", "Doctor")
nurse = Nurse("Nurse Jane", "Nurse")
doctor.display_info()
doctor.perform_surgery()
nurse.display_info()
nurse.assist_patient()


#4th question
class BankAccount:
    def __init__(self, balance, pin):
        self.__balance = balance
        self.__pin = pin

    def get_balance(self, pin):
        if pin == self.__pin:
            return self.__balance
        else:
            return "Access denied"

    def set_balance(self, amount, pin):
        if pin == self.__pin:
            self.__balance = amount
        else:
            print("Access denied")

account = BankAccount(1000, 1234)
print(account.get_balance(1234))


#5th question
class Student:
    def __init__(self, name, marks, medical_leaves):
        self.__name = name
        self.__marks = marks
        self.__medical_leaves = medical_leaves

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if marks >= 0 and marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks")

student = Student("John", 85, 2)
print(student.get_marks())


#6th question
from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class UPI(Payment):
    def pay(self, amount):
        print(f"Paid {amount} via UPI")

class CreditCard(Payment):
    def pay(self, amount):
        print(f"Paid {amount} via Credit Card")

payment = UPI()
payment.pay(100)


                                        #PART-B


#1st question
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv("health_data.csv")
plt.hist(data['BMI'])
plt.show()

sns.boxplot(data['BMI'])
plt.show()

sns.heatmap(data.corr(), annot=True)
plt.show()


#2nd question
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.DataFrame({
    'Age': [25, 30, 35],
    'Gender': ['M', 'F', 'M'],
    'Stepsperday': [8000, 6000, 10000],
    'SleepHours': [7, 8, 6],
    'BMI': [22, 25, 20],
    'Workoutminutes': [30, 45, 60]
})

data.fillna(data.mean(), inplace=True)
correlation = data[['Workoutminutes', 'BMI', 'SleepHours']].corr()
sns.heatmap(correlation, annot=True)
plt.show()

sns.scatterplot(data=data, x='Workoutminutes', y='BMI')
plt.show()


                                              #PART-C

#1st question
data = pd.read_csv("dataset.csv")

data.isnull().sum()
data.fillna(data.mean(), inplace=True)

sns.boxplot(data['column'])
data = data[(data['column'] < upper_bound) & (data['column'] > lower_bound)]

data.describe()

sns.histplot(data['column'])
sns.boxplot(data['column'])
sns.heatmap(data.corr())


#2nd question
from scipy import stats
import numpy as np

z_scores = np.abs(stats.zscore(data['withdrawal']))
outliers_z = data[z_scores > 3]

Q1 = data['withdrawal'].quantile(0.25)
Q3 = data['withdrawal'].quantile(0.75)
IQR = Q3 - Q1
outliers_iqr = data[(data['withdrawal'] < Q1 - 1.5*IQR) | (data['withdrawal'] > Q3 + 1.5*IQR)]

data['withdrawal'] = np.where(data['withdrawal'] > upper_bound, upper_bound, data['withdrawal'])