def get_num_words(text):
    return len(text.split())

def get_occurence_characters(text):
    lower_text = text.lower()
    oc_dict = {}
    for chr in lower_text:
        if chr in oc_dict:
            oc_dict[chr]+=1
        else:
            oc_dict[chr] = 1
    return oc_dict

def prettier(oc_dict):
    final_list = [{"char":key, "num":value} for key,value in oc_dict.items()]
    final_list.sort(reverse=True, key = lambda x: x["num"])
    return final_list
    