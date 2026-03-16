from transformers import AutoTokenizer

# define the sentence to tokenize
sentence = "Hello world!"

# load the pretrained tokenizer
tokenizer = AutoTokenizer.from_pretrained("bert-base-cased")

# apply the tokenizer to the sentence and extract the token ids
token_ids = tokenizer(sentence).input_ids

print(token_ids)

for id in token_ids:
    print(tokenizer.decode(id))

colors = [
    '102;194;165', '252;141;98', '141;160;203',
    '231;138;195', '166;216;84', '255;217;47'
]

for idx, t in enumerate(token_ids):
    print(
        f'\x1b[0;30;48;2;{colors[idx % len(colors)]}m' +
        tokenizer.decode(t) +
        '\x1b[0m',
        end=' '
    )
    