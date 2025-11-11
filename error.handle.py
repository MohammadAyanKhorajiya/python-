file = open("ayan.txt", "w")
try:
    file.write("ayan learn python")
finally:
    file.close()

with open("youtube.txt", "w") as file:
    file.write("ayan khorajiya")
