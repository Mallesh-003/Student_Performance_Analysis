import pandas as pd
import matplotlib.pyplot as plt

# Load data
data = pd.read_csv("students.csv")

# Process data
data["Total"] = data["Maths"] + data["Science"] + data["English"]
data["Average"] = data["Total"] / 3
data["Rank"] = data["Total"].rank(ascending=False)
data["Result"] = data["Average"].apply(lambda x: "Pass" if x >= 50 else "Fail")

def show_all():
    print("\nStudent Data:")
    print(data)

def show_topper():
    topper = data.loc[data["Total"].idxmax()]
    print("\nTop Performer:")
    print(topper)

def below_average():
    overall_avg = data["Average"].mean()
    result = data[data["Average"] < overall_avg]
    print("\nStudents below overall average:")
    print(result[["Name", "Average"]])

def show_graph():
    plt.bar(data["Name"], data["Total"])
    plt.title("Student Total Marks")
    plt.xlabel("Students")
    plt.ylabel("Total Marks")
    plt.show()

def export_report():
    data.to_excel("Student_Report.xlsx", index=False)
    print("\nReport saved as Student_Report.xlsx")

# Menu
while True:
    try:
        print("\n===== MENU =====")
        print("1. Show All Students")
        print("2. Show Topper")
        print("3. Below Average Students")
        print("4. Show Graph")
        print("5. Export Report")
        print("6. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            show_all()
        elif choice == 2:
            show_topper()
        elif choice == 3:
            below_average()
        elif choice == 4:
            show_graph()
        elif choice == 5:
            export_report()
        elif choice == 6:
            print("Program exited.")
            break
        else:
            print("Invalid choice.")

    except ValueError:
        print("Please enter a valid number.")
