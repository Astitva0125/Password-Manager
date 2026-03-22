import json
employee = {"name": "Astitva",
            "age": 17,
            "Job": "Manager"
            }

file_path = "C:\\Users\\hp\\Desktop\\output.json"
try:
    with open(file_path, "w") as file:
        json.dump(employee, file, indent=4)
        print(f"jsom file'{file_path} was created.")
except FileExistsError:
    print("That file already exists.")

