from method_loading import *
from dotenv import load_dotenv, find_dotenv
import os

load_dotenv()
FILE_PATH = os.getenv("FILE_PATH")

def print_dict(d, indent=0):
    for key, value in d.items():
        if isinstance(value, dict):
            print('  ' * indent + key)
            print_dict(value, indent + 1)
        elif isinstance(value, list):
            print('  ' * indent + key + ':')
            for item in value:
                print('  ' * (indent + 1) + '- ' + str(item))
        else:
            try:
                temp_d = value.__dict__
                print_dict(temp_d, indent + 1)
            except Exception as e:
                print('  ' * indent + key + ': ' + str(value))


# Fila path for fairness
# Method loading and instance creation
my_methods = load_methods_from_card(file_path=FILE_PATH)

print("Fairness loaded.")

print('Found methods: ', len(my_methods))
print("----------- NAMES -----------")
for i in my_methods:
    # print(i.__dict__)
    print(i.overview.method, " - ", i.overview.perspective)
    i.create_graph()


