# slicing works for both lists and tuples
piano_keys = ["a", "b", "c", "d", "e", "f", "g"]
piano_tuple = ("do", "re", "mi", "fa", "so", "la", "ti")
# to get the items between position 2 and 5
print(piano_keys[2:5])

# this will give us everything in the list other than the first item
print(piano_keys[2:])

# to get items from position 2 all the way to the end
print(piano_keys[2:])

# to get all the items up to position 5
print(piano_keys[:5])

# to slice item with the increment of 2
print(piano_keys[2:5:2])

# to get hold of every second item in the list
# this goes from the beginning to the end, and skips every second item
print(piano_keys[::2])

# using -1 as the increment, reverses the list, going from right to the end, to the beginning
print(piano_keys[::-1])
