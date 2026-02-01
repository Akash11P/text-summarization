from transformers import pipeline

# Load HuggingFace summarizer model
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def generate_summary(text: str) -> str:
   
    if not text.strip():
        return 
    
    summary = summarizer(text, max_length=60, min_length=20, do_sample=False)
    return summary[0]['summary_text']
