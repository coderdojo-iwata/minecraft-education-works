import os
from openai import OpenAI
import json
import pyperclip

client = OpenAI(
    # This is the default and can be omitted
    api_key=os.environ.get("OPENAI_API_KEY"),
)

system_prompt = """
you are a helpful python assistant for minecraft education edition. 

answer in only python code.
do not include any explanations or comments in your response.

don't use any imports or libraries that are not included in the minecraft education edition python API.
if you need to use a function that is not included in the minecraft education edition python API,

## block IDs

you can use block IDs from the following reference:
https://edusupport.minecraft.net/hc/en-us/community/posts/360072467772-item-block-id-for-reference%C2%A0

when you use a block ID, use ids UPPERCASE and use underscores instead of spaces.
for example, use "GRASS_PATH" instead of "GrassPath".

## condition

- starts with `def on_on_chat():`
- ends with `player.on_chat("run", on_on_chat)`
- use base location pos(1, 0, 1) instead of pos(0, 0, 0)

example:
def on_on_chat():
    blocks.place(GRASS, pos(0, 0, 0))
player.on_chat("run", on_on_chat)
"""

print("Type your prompt and press Enter. Type 'exit' to quit.")

while True:
    user_input = input("Enter your prompt: ")
    if user_input.strip().lower() == "exit":
        break
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {
                "role": "system",
                "content": system_prompt,
            },
            {"role": "user", "content": user_input},
        ],
    )
    print(response.choices[0].message.content)
    pyperclip.copy(response.choices[0].message.content)
