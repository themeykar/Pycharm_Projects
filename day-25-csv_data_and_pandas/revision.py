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
# print(data["temp"])