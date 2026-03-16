import google.genai as genai
from helper import get_gemini_api_key

# Configure Gemini API
api_key = get_gemini_api_key()
client = genai.Client(api_key=api_key)

# A list of colors in RGB for representing the tokens (though not used now)
colors = [
    '102;194;165', '252;141;98', '141;160;203',
    '231;138;195', '166;216;84', '255;217;47'
]

def show_tokens(text: str, model_name: str = "gemini-2.5-flash"):
    """ Show the token count using Gemini API """

    # Count tokens
    response = client.models.count_tokens(model=model_name, contents=text)
    token_count = response.total_tokens

    print(f"Token count: {token_count}")

    # Note: Gemini API does not provide individual tokens, only count

text = input("Enter text to tokenize: ")

show_tokens(text)
