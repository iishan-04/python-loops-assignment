# Name: [Ishan sisodiya]
# Roll Number: [2602387]
# Assignment: Python Loops & Automation - Subjective Question

print("===== Task 1: Find Maximum and Minimum =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
max_temp = temperatures[0]
min_temp = temperatures[0]

for temp in temperatures:
    if temp > max_temp:
        max_temp = temp
    if temp < min_temp:
        min_temp = temp

print(f'maximum temperature: {max_temp}')
print(f'minimum temperature: {min_temp}')

print("\n===== Task 2: Count Hot Days =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
hot_days_count = 0

for temp in temperatures:
    if temp <= 30:
        continue
    hot_days_count += 1

print(f'number of hot days is : {hot_days_count}')


print("\n===== Task 3: Alert System =====")
temperatures = [28, 32, 35, 40, 31, 33, 30]
hot_days = 0
days_count = 1

for temp in temperatures:
    
    if temp >= 40:
      print(f'Hot Days before alert: {hot_days}')
      print(f'Alert! Extreme temperature {temp}°C  detected on Day {days_count}')

      break
    if temp > 30:
      hot_days += 1
     
    days_count += 1 


