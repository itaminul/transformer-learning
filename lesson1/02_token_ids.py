from transformers import AutoTokenizer
#Load GPT-2 tokenizer
tokenizer = AutoTokenizer.from_pretrained("gpt2")
text = "I love learning Artificial Intelligence"

# Convert text into tokens
tokens = tokenizer.tokenize(text)
# Convert text to token IDs
token_ids = tokenizer.encode(text)
# print("tokenizer Text:", tokenizer)
print("Original Text:", text)
print("Tokens:", tokens)
print("Token IDs:", token_ids)
print("Number of Tokens:", len(token_ids))

# Convert IDs back into tokens
decoded_text = tokenizer.decode(token_ids)

print("Decoded Text:", decoded_text)
