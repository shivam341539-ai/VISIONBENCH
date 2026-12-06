
import matplotlib.pyplot as plt
import random

def generate_chart():

    fruits = ["Apple", "Banana", "Orange", "Grapes"]

    values = {
        fruit: random.randint(10, 100)
        for fruit in fruits
    }

    plt.figure(figsize=(8, 4))

    plt.bar(
        values.keys(),
        values.values(),
        color="skyblue"
    )

    plt.title("Fruit Sales Analysis")
    plt.xlabel("Fruits")
    plt.ylabel("Sales")

    plt.tight_layout()
    plt.savefig("chart.png")
    plt.close()

    correct_answer = max(values, key=values.get)

    return values, correct_answer
