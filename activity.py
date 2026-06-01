dictionary = { 
    "Id": [1,2,3,4],
    "Name": ["Pankaj", "Meghna", "David", "Lisa"],
    "Role": ["CEO", None, None, None],
    "Salary": [100, 200, None, None]
}

import pandas 

frame = pandas.DataFrame(dictionary)
print(frame, "\n")
print(frame.head(2), "\n")
print(frame.tail(2), "\n")
print(frame.info(), "\n")
print("Total number of null values in the dataframe is", frame.isnull().sum().sum(), "\n")

frame1 = frame.dropna(axis=0)
print(frame1, "\n")

frame2 = frame.dropna(axis=1)
print(frame2, "\n")

frame.fillna({"Salary": 300}, inplace=True)
print(frame, "\n")

frame.fillna({"Role":"CEO"}, inplace=True)
print(frame, "\n")

#frame.fillna({"Salary": 300, "Role": "CEO"}, inplace=True)
#print(frame, "\n")
#It can be combined as well, but did it separately to show the effect of each one.

