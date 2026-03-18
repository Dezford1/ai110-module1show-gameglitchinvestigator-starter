dictionary = {"audrey": 90, "Char": 60, "Mario": 95, "Kyra": 12}
#expected output

def get_top_player(dictionary):
    highscore = 0
    top_player = ""
    for name, score in dictionary.items():
        if score > highscore:
            highscore = score
            top_player = name 
        return top_player
    
print(get_top_player(dictionary))