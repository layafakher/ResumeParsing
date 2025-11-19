import torch
from transformers import (
    AutoModelForCausalLM,
    BitsAndBytesConfig,
)

compute_dtype = getattr(torch, "float16")

quant_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=compute_dtype,
    bnb_4bit_use_double_quant=False,
)

# Model from Hugging Face hub
base_model = "NousResearch/Llama-2-7b-chat-hf"

# Resume dataset
resume_dataset = "gautamsabba/training_data_llama2_resume_distiller"

# Fine-tuned model
new_model = "llama-2-7b-resume-parser"
model = AutoModelForCausalLM.from_pretrained(
    base_model,
    quantization_config=quant_config,
    device_map={"": 0}
)