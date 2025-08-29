#append
animal = ["goat", "lion", "pig", "gorilla", "hen", "sheep",]
animal.append("snake")
print(animal)

#extend
animal = ["goat", "lion", "pig", "gorilla", "hen", "sheep",]
animal.extend(["ape", "tortise"])
print(animal)
#insert
animal = ["goat", "lion", "pig", "gorilla", "hen", "sheep",]
animal.insert(3, "frog")
print(animal)

#remove
animal = ["goat", "lion", "pig", "gorilla", "hen", "sheep",]
animal.remove("lion")
print(animal)

#remove by index
animal = ["goat", "lion", "pig", "gorilla", "hen", "sheep",]
animal.pop(4)
print(animal)

#clear list
animal = ["goat", "lion", "pig", "gorilla", "hen", "sheep",]
animal.clear()
print(animal)

#change an item
animal = ["goat", "lion", "pig", "gorilla", "hen", "sheep",]
animal[1] = "women"
print(animal)

#sort the list
alphabet = ["a", "b", "d", "c"]
alphabet.sort ()
print(alphabet)

#reverse
animal = ["goat", "lion", "pig", "gorilla", "hen", "sheep",]
animal.reverse()
print(animal)

#slicing 
animal = ["goat", "lion", "pig", "gorilla", "hen", "sheep",]
print(animal[1:5])
