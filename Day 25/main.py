import csv
import pandas
# with open ('weather_data.csv', 'r') as f:
#     data = list(csv.reader(f))
#     temps = []
#     for row in data[1:]:
#         temps.append(int(row[1]))
#     print(temps)
#
#
# data = pandas.read_csv('weather_data.csv')
#print(data["temp"])
#
# temp_list = data['temp'].to_list()
# sum = 0
# for temp in temp_list:
#     sum += temp
#
# average = sum / len(temp_list)
# print(average)
#
# average = data['temp'].mean()
# max = data['temp'].max()
# print(max)
#
# print(data[data.temp == max])
#
# print(data[data.day == 'Monday'].temp*9/5 +32)

data = pandas.read_csv('Squirrel_Data.csv')
colors = data['Primary Fur Color'].unique()
colors_count = data['Primary Fur Color'].value_counts()
data.info()
print(colors_count)
colors_count.to_csv('colors.csv')