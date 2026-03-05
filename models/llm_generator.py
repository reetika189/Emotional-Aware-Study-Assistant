from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch

class LLMGenerator:
    def __init__(self):
        # 🔹 Use better model (more accurate than small)
        self.model_name = "google/flan-t5-large"
        
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(self.model_name)

    def generate(self, question, mode):

        # 🔹 Emotion-based explanation style
        if mode == "calm":
            style_instruction = "Explain in a very simple, calm, and reassuring way."
        elif mode == "motivate":
            style_instruction = "Explain in an encouraging and motivating way."
        elif mode == "detailed":
            style_instruction = "Explain clearly with proper details and step-by-step points."
        else:
            style_instruction = "Explain clearly in simple terms."

        # 🔹 Structured Prompt (reduces hallucination)
        prompt = f"""
You are an intelligent and knowledgeable study assistant.

Your task:
- Give a factually correct explanation.
- Keep it student-friendly.
- Use simple language.
- Avoid unrelated topics.

Style:
{style_instruction}

Concept:
{question}

Provide a structured explanation.
"""

        # Tokenize
        inputs = self.tokenizer(prompt, return_tensors="pt", truncation=True)

        # Generate response
        outputs = self.model.generate(
            **inputs,
            max_new_tokens=250,
            do_sample=True,
            temperature=0.3,        # lower = more accurate
            top_p=0.9,
            repetition_penalty=1.2,
            no_repeat_ngram_size=3
        )

        # Decode
        generated_text = self.tokenizer.decode(
            outputs[0],
            skip_special_tokens=True
        )

        return generated_text.strip()