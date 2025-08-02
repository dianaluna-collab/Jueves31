import matplotlib.pyplot as plt
import mysql.connector
import pandas as pd

db = mysql.connector.connect(
    host="localhost",
    user="root",           
    password="Diana1002741026luna",     
    database="ViernesJulio" 
)
cursor = db.cursor(dictionary=True)
resultadosPersonas = []
cursor.execute("SELECT * FROM persona")
resultadosPersonas = cursor.fetchall()
print(resultadosPersonas)
personas = pd.DataFrame(resultadosPersonas)
print(personas)

nombre = ["jorge","ana","luis"]
edad = [31,26,37]

plt.plot(personas['nombre'],personas['edad'])
plt.title("Grafico de edad por persona")
plt.show()

plt.bar(nombre,edad)
plt.title("Grafico de barras por edad por persona")
plt.xlabel("nombre")
plt.ylabel("edad")
plt.show()

plt.scatter(nombre,edad)
plt.title("Grafico de dispercion por edad por persona")
plt.xlabel("nombre")
plt.ylabel("edad")
plt.show()

#VALOR DEL DOLAR POR AÑO

año = ["2010", "2011", "2012", "2013", "2014", "2015", "2016", "2017", "2018", "2019", "2020", "2021", "2022", "2023"]
valorDelDolar = [1887,1798,1768,1868,2000,2545,3050,2950,2955,3280,3700,3750,4200,4800]

plt.plot(año,valorDelDolar)
plt.title("Grafico de valor del dolar por año")
plt.show()

plt.bar(año,valorDelDolar)
plt.title("Grafico de barras de valor del dolar por año")
plt.xlabel("año")
plt.ylabel("valor del dolar")
plt.show()

plt.scatter(año,valorDelDolar)
plt.title("Grafico de dispercion de valor del dolar por año")
plt.xlabel("año")
plt.ylabel("valor del dolar")
plt.show()



#VENTAS POR MES

labels = ["Marzo","Abril","Mayo","Junio"]
sizes = [23,56,12,32]

plt.pie(sizes,labels = labels, autopct='%1.1f%%',startangle=90)
plt.title("Grafico de torta de ventas por mes")
plt.axis('equal')
plt.show()

#valor del dolar en diagrama de torta

labels = ["2010", "2011", "2012", "2013", "2014", "2015", "2016", "2017", "2018", "2019", "2020", "2021", "2022", "2023"]
sizes = [1887,1798,1768,1868,2000,2545,3050,2950,2955,3280,3700,3750,4200,4800]

plt.pie(sizes,labels = labels, autopct='%1.1f%%',startangle=90)
plt.title("Grafico de torta de valor del dolar por año")
plt.axis('equal')
plt.show()

