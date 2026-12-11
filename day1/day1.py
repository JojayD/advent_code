import collections
import os

def parse_txt_to_list(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError("File not found")
    with open(file_path, 'r') as file:
        lines = file.readlines()
    return [int(line.strip()) for line in lines]

def multiply_list(list1: list, k:int):
    res = 1
    counts = sorted(collections.Counter(list1).items(), key=lambda x: x[1], reverse=True)
    for id, count in list(counts)[:k]:
        res *= id
    return res


if __name__ == "__main__":
    file_path = "input.txt" 
    common_id = parse_txt_to_list(file_path)

    multiplied_result = multiply_list(common_id, 3)
    
    print(f"Multiplied result of the most common IDs: {multiplied_result}")

  
