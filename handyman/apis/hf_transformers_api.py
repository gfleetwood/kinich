'''
from transformers import pipeline
pipe = pipeline("text-generation", model="distilgpt2")
'''

from transformers import AutoTokenizer, AutoModelForSequenceClassification

# Load the tokenizer and model
tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")
model = AutoModelForSequenceClassification.from_pretrained("bert-base-uncased")

# Define the input text
input_text = "I didn't like the movie. The performances were suboptimal!"

# Tokenize the input text
inputs = tokenizer(input_text, padding=True, truncation=True, return_tensors="pt")

# Perform the classification
outputs = model(**inputs)
predicted_label = outputs.logits.argmax().item()

# Get the predicted label name
label_list = ["Negative", "Positive"]  # Example label names
predicted_label_name = label_list[predicted_label]

# Print the predicted label
print("Predicted label:", predicted_label_name)
