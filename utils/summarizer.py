from transformers import pipeline

def load_summarizer():
    # Load Hugging Face summarization pipeline
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    return summarizer

def generate_summary(text, max_len=150, min_len=40):
    summarizer = load_summarizer()
    summary = summarizer(text, max_length=max_len, min_length=min_len, do_sample=False)
    return summary[0]['summary_text']
