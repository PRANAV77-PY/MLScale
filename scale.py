import pandas
from sklearn import linear_model
from sklearn.preprocessing import StandardScaler
scale = StandardScaler()

df = pandas.read_csv('D:\Software engg Professional training\Python advanced\Machine learning\MultipleRegression.py\dataM.csv')

x = df [['Weight','Volume']]

scaledx = scale.fit_transform(x)

print(scaledx)
