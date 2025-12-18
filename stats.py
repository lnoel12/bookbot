
def word_count(text):
  return len(text.split())

def count_char(text):
  char_list = {}
  for char in text.lower():
      char = char.lower()
      if char in char_list:
        char_list[char] += 1
      else:
        char_list[char]= 1
    
  return char_list

def get_sorted(char_dict):
  char_list = []
  for char, count in char_dict.items():
      char_list.append({"char": char, "num": count})
  def sort_on(dict_item):
    return dict_item["num"]
  
  char_list.sort(reverse=True , key= sort_on)
  return char_list
  






