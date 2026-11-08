def tribonacci(signature, n):
    #pass
    result = signature[:]
    
    if n == 0:
        return[]
    
    while len(result) < n:
        next_num = result[-1] + result[-2] + result[-3]
        result.append(next_num)
        
    return result[:n]   



def binary_array_to_number(arr):
    return int("".join(map(str, arr)),2)
  # your code



def duplicate_count(text):
    # Your code goes here
    #pass
    text = text.lower()
    return sum(1 for char in set(text)if text.count(char) > 1) 
 
def add_binary(a,b):
    #your code here
    return bin(a + b)[2:]

def order(sentence):
    if not sentence:
        return ""
    result = []    #the list that will eventually become our setence
      
    split_up = sentence.split() #the original sentence turned into a list
  
    for i in range(1,10):
        for item in split_up:
            if str(i) in item:
                 result.append(item)    #adds them in numerical order since it cycles through i first
  
    return " ".join(result)

def accum(st):
    #pass
    return "-".join(char.upper() + char.lower() * i for i, char in enumerate(st))

def solutions(s):
    if len(s) % 2 != 0:
        s +='_'

    return [s[i:i+2] for i in range(0, len(s), 2)]   

# hashtag generater
def generate_hashtag(s):
    if not s or len(s) > 140:
        return False

    words = s.split()
    hashtag = '#' + ''.join(word.capitalize() for word in words)
    
    return hashtag     

#deleting occurence of an element if it occurs more than once in a list

def delete_nth(order, max_e):
   # pass
    result = []
    counts = {}
    
    for num in order:
        if counts.get(num, 0) < max_e:
            result.append(num)
        counts[num] = counts.get(num, 0) + 1
        
    return result    

#count smiley faces
def count_smileys(arr):
    eyes = [":", ";"]
    noses = ["", "-", "~"]
    mouths = [")", "D"]
    count = 0
    for eye in eyes:
        for nose in noses:
            for mouth in mouths:
                face = eye + nose + mouth
                count += arr.count(face)
    return count
#write numbers in expanded form
def expanded_form(num):
   # pass
    digits = str(num)
    result = []
    #place = 1
    
    for i in range(len(digits)):
        digit = int(digits[i])
        
        if digit !=0:
            value = digit * (10 ** (len(digits) -i -1))
            result.append(str(value))
            
    return ' + '.join(result)        