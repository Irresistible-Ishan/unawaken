import transformers
from transformers import AutoTokenizer
import time , random


tokeniser = AutoTokenizer.from_pretrained("gpt2")

ishantokens = []
line = ""
while "ishan" not in line.lower():
    line = ""
    for j in range(100):
        ran = random.randint(1,50257)
        line+= tokeniser.decode(ran) + " "
        if "ishan" in tokeniser.decode(ran).lower():
            print(tokeniser.decode(ran) , ran , "\n")
            ishantokens.append(ran)
    #print(line + " \n")
