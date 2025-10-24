import sqlite3
import matplotlib.pyplot as plt
conn = sqlite3.connect('nutrients.db')
cursor = conn.cursor()
name = input("Enter your name")
print(f"Hello! {name.strip()}")
height = int(input("Enter height in cm"))
weight = float(input("Enter weight in kg"))
calories = weight*30
protein = weight*1.2
fat = calories*0.25/9
list1 = [] #take inputs of food items from user
print("Enter the food items that you ate?")
print("Type 'done' if list is finished! ")
while True:
 food = input().lower()
 if food.lower() == "done":
   break
 cursor.execute("SELECT * FROM Foods WHERE name = ?",(food,))
 food = cursor.fetchone()
 if food:
  list1.append(food)
 else:
   print("food items not found!") 
print(list1)
totals = [0.0,0.0,0.0] #used to add the parameters of calories and nutrients
for item in list1:
  totals[0] += item[2]
  totals[1] += item[3]
  totals[2] += item[4]
print("Ideal parameters:")
print(f"Calories = {calories}kcal, Protein = {protein}g, Fats = {fat}g")
print("You consume:")
print(f"Total Calories = {totals[0]}kcal, Total Proteins = {totals[1]}g, and Total Fats = {totals[2]}g ")

remaining_calories = calories - totals[0]
remaining_protein = protein - totals[1]
remaining_fats = fat - totals[2]
fooditems = []
suggestions = set()
if (remaining_calories<0) or (remaining_protein<0) or (remaining_fats<0):
  print("You ate more than required")
else:
  print("You are undernourished!")  

  print("Here are some recommended food items")
  for rec_food in cursor.execute("SELECT * FROM Foods"):
      if rec_food[3]<remaining_protein and rec_food[4]<remaining_fats :
        fooditems.append(rec_food[1])
      else:
        pass    
  for items in fooditems:
    food1 = items.lower()
    suggestions.add(food1)    
print(suggestions)        

conn.close()   


recommended = [calories,protein,fat]  #ploting graph inputs
actual = totals      

labels = ['Calories', 'Protein (g)', 'Fat (g)']
x = range(len(labels))

# Plotting
plt.bar([i - 0.2 for i in x], recommended, width=0.4, label='Recommended', color='blue')
plt.bar([i + 0.2 for i in x], actual, width=0.4, label='Actual', color='green')

plt.xticks(x, labels)
plt.ylabel('Amount')
plt.title('Recommended vs Actual Intake')
plt.legend()
plt.grid(axis='y', linestyle='--', alpha=0.7)

plt.tight_layout()
plt.show() 

