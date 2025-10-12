def get_num_words(text_to_be_counted):
    text_word_list = text_to_be_counted.split()
    word_count = 0
    for word in text_word_list:
        word_count += 1
    return word_count

def get_chara_count(text_to_be_counted):
    lowercase_text = text_to_be_counted.lower()
    chara_count_dict = {}
    for c in lowercase_text:
        if c in chara_count_dict:
            chara_count_dict[c] += 1
        else:
            chara_count_dict[c] = 1
    return chara_count_dict

def get_sorted_list(original_dictionary):
    list_of_characters = []
    for character in original_dictionary:
        new_dict = {}
        new_dict["char"] = character
        new_dict["num"] = original_dictionary[character]
        list_of_characters.append(new_dict)
    
    def sort_on(items):
        return items["num"]
    
    list_of_characters.sort(reverse=True, key=sort_on)
    return list_of_characters
