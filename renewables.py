# Comment to create conflict # first branch comment
# Import relevant libraries
import pandas as pd
import matplotlib.pyplot as plt

# Load data file
renewables = pd.read_csv("renewables.csv")
# print(renewables)

# Select only data from 2020
renew2020 = renewables[renewables["Year"]==2020]
# print(renew2020)

#Plot and save a bar chart
ax = renew2020.plot.bar(x="Entity",y="Electricity-renewables-TWh")
ax.set_ylabel("TWh")
plt.savefig('bar_chart.png',bbox_inches='tight')
print('Bar chart created')
