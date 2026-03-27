# with open("weather_data.csv") as data_file:
#     data = data_file.readlines()
#     print(data)

# loop through the data file, to read and extract the data

# import csv
# with open("weather_data.csv") as data_file:
#     data = csv.reader(data_file)
#     temperatures = []
#     # how to get hold of temp data in the list
#     for row in data:
#         if row[1] != "temp":
#             temperatures.append(int(row[1]))
#
#     print(temperatures)

import pandas

# data = pandas.read_csv("weather_data.csv")
# to get hold of a column(series)
# print(data["temp"])

# # convert dataframe to dictionary
# data_dict = data.to_dict()
# print(data_dict)
#
# # convert series into list
# temp_list = data["temp"].to_list()
# print(temp_list)
#
# # to get the mean in a series
# print(data["temp"].mean())
# print(data["temp"].max())
#
# # to get data in columns
# print(data["temp"])
# print(data.temp)

# to get data in row
# print(data[data.day == "Monday"])
# print(data[data.temp == data.temp.max()])

# to return a particular item in a row
# monday = data[data.day == "Monday"]
# print(monday.condition)

# celsius = data.temp[0]
# fah_ren = (9/5 * celsius) + 32
# print(fah_ren)
#
# # create a data frame fom scratch
#
# data_dict = {
#     "students": ["Amy", "James", "Angela"],
#     "scores": [76, 56, 65]
# }
#
# data = pandas.DataFrame(data_dict)
# data.to_csv("new_data.csv")

data1 = pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
gray_squirrels_count = len(data1[data1["Primary Fur Color"] == "Gray"])
black_squirrels_count = len(data1[data1["Primary Fur Color"] == "Black"])
cinnamon_squirrels_count = len(data1[data1["Primary Fur Color"] == "Cinnamon"])

print(gray_squirrels_count)
print(black_squirrels_count)
print(cinnamon_squirrels_count)

data_dict = {
    "Primary Fur Color": ["Gray", "Black", "Cinnamon"],
    "Total Number": [gray_squirrels_count, black_squirrels_count, cinnamon_squirrels_count]
}

data = pandas.DataFrame(data_dict)
data.to_csv("new_squirrel_data.csv")