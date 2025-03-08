from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

# Select the model (can be changed to "deepseek-ai/deepseek-coder-1.3b" or "deepseek-ai/deepseek-coder-33b")
model_name = "deepseek-ai/deepseek-coder-6.7b"
device = "cuda" if torch.cuda.is_available() else "cpu"

# Load the tokenizer and model
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name, torch_dtype=torch.float16, device_map="auto")

# Input prompt for code generation
prompt = "Write a Python function to compute Fibonacci numbers."
inputs = tokenizer(prompt, return_tensors="pt").to(device)

# Generate code
with torch.no_grad():
    output = model.generate(
        **inputs,
        max_length=512,  # Limit the length of generated code
        temperature=0.8,  # Control output randomness
        top_p=0.95,       # Sampling range
        num_return_sequences=5  # Generate 5 candidate code outputs
    )

# Print the generated code
print(f"\n{model_name} Code Output:")
for idx, seq in enumerate(output):
    print(f"\nCandidate {idx + 1}:\n{tokenizer.decode(seq, skip_special_tokens=True)}")
