from transformers import AutoTokenizer

s = "low low low low low lower lower lowest"
tok = AutoTokenizer.from_pretrained("gpt2")

ids = tok.encode(s)
print(ids)
out = tok.decode(ids)
print(out)

# lets see a random token 
print(tok.decode([1,120 ,32498]))


import tokenizers

print(tokenizers.Tokenizer(s))
print(models.BPE)