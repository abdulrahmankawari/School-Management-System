import json
import os

class Students:
   def __init__(self):
      pass
  
    
   def read_data(self, filename):
    if os.path.exists(filename):
        with open(filename, "r") as fileread:
            try:
                data = json.load(fileread)
            except json.JSONDecodeError:
                data = []
    else:
        data = []
    return data


   def append_data(self, filename, new_data):
      data = self.read_data(filename)  # Reuse the read_data method

      data.append(new_data)

      with open(filename, "w") as file:
         json.dump(data, file, indent=4)

      print("Data added successfully!")
