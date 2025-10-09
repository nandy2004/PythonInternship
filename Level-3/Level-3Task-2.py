import pandas as pd
import matplotlib.pyplot as plt

def visualize_data():
    # Example dataset
    data = {
        "Name": ["Alice", "Bob", "Charlie", "David", "Eva"],
        "Age": [25, 30, 35, 40, 28],
        "Salary": [50000, 60000, 75000, 80000, 65000]
    }
    
    df = pd.DataFrame(data)

    # Plot Salary vs Name
    plt.bar(df["Name"], df["Salary"], color="skyblue")
    plt.xlabel("Employee Name")
    plt.ylabel("Salary")
    plt.title("Salary Comparison")
    plt.show()

# Run visualization
visualize_data()
