import pandas

pets = pandas.read_csv("data/pets.csv")
print("pandas", pandas.__version__)
print("pets on the list:", len(pets))
