import ollama

# Define the messages for the conversation (single turn in this case)
messages = [
    {
        'role': 'user',
        'content': 'What is the quantization in LLM?',
    },
]

# Query the local model (replace 'llama3' with your desired model name)
response = ollama.chat(model='gemma3:270m', messages=messages)

# Print the model's response
print(response['message']['content'])
