import matplotlib.pyplot as plt
import pandas as pd

data = pd.read_csv("C:/Users/dimka/Desktop/codingal/Data Science/Lesson 3/Company Sales Data.csv")
dataFrame = pd.DataFrame(data)
plt.plot(dataFrame["month_number"], dataFrame["total_profit"], linestyle = "dotted", linewidth = "3", mec = "b", marker = "o")
plt.show()
plt.plot(dataFrame["facecream"], marker = "o", linewidth = "3")
plt.plot(dataFrame["facewash"], marker = "o", linewidth = "3")
plt.plot(dataFrame["toothpaste"], marker = "o", linewidth = "3")
plt.plot(dataFrame["bathingsoap"], marker = "o", linewidth = "3")
plt.plot(dataFrame["shampoo"], marker = "o", linewidth = "3")
plt.plot(dataFrame["moisturizer"], marker = "o", linewidth = "3")
plt.show()
plt.bar(dataFrame["month_number"], dataFrame["facecream"])
plt.bar(dataFrame["month_number"], dataFrame["facewash"])
plt.show()