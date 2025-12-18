def get_num_words(text):
    return len(text.split())

def get_characters_counts(text):
    returned = {}

    for i in text:
        if i.lower() in returned:
            returned[i.lower()] += 1
        else:
            returned[i.lower()] = 1
    
    return returned

def sort_on(items):
    return items["num"]

def sort_list(characters_dicts):
    temp_list = []

    for key in characters_dicts:
        temp_list.append({ "char": key, "num": characters_dicts[key] })

    temp_list.sort(reverse=True, key=sort_on)

    return temp_list
