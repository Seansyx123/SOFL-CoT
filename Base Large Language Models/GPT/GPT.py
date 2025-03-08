import openai

# Set OpenAI API Key (Replace with your actual API Key)
openai.api_key = "your-openai-api-key"

def generate_code_with_openai(model_name, prompt):
    response = openai.ChatCompletion.create(
        model=model_name,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.8,  # Control output randomness
        max_tokens=512,    # Limit the length of generated code
        top_p=0.95,        # Sampling range
        n=5,               # Generate 5 candidate code outputs
        stop=["\n\n"]      # Prevent overly long responses
    )
    return [choice["message"]["content"] for choice in response["choices"]]

# Input prompt for code generation
prompt = "Write a Python function to compute Fibonacci numbers."

# Generate code using GPT-4-Turbo
print("GPT-4-Turbo Code Output:")
gpt4_results = generate_code_with_openai("gpt-4-turbo", prompt)
for idx, code in enumerate(gpt4_results):
    print(f"\nCandidate {idx + 1}:\n{code}")

# Generate code using GPT-3.5-Turbo
print("\nGPT-3.5-Turbo Code Output:")
gpt3_results = generate_code_with_openai("gpt-3.5-turbo", prompt)
for idx, code in enumerate(gpt3_results):
    print(f"\nCandidate {idx + 1}:\n{code}")
