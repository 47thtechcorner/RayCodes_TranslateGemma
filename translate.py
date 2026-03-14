import ollama
import time
import sys
import os

# Ensure stdout supports UTF-8 for printing Hindi characters
if sys.stdout.encoding != 'utf-8':
    try:
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    except Exception:
        pass

def translate_text(text, target_lang="Hindi"):
    """
    Translates text using the local TranslateGemma 4B model via Ollama.
    """
    model = "translategemma:4b"
    
    # Construct the prompt as per TranslateGemma expectations
    prompt = f"Translate this into {target_lang}: {text}"
    
    start_time = time.time()
    
    # We use chat to ensure the chat template is applied
    # think=false is often a request to disable thinking tokens/chain
    # In Ollama, we can set options if needed, but 4B doesn't have 'thinking' usually.
    response = ollama.chat(
        model=model,
        messages=[
            {'role': 'user', 'content': prompt},
        ],
        options={
            'temperature': 0.1,
            'num_predict': 256,
        }
    )
    
    end_time = time.time()
    latency = end_time - start_time
    
    return response['message']['content'], latency

def main():
    if not os.path.exists("sample_sensitive.txt"):
        print("Error: sample_sensitive.txt not found.")
        return

    with open("sample_sensitive.txt", "r") as f:
        content = f.read()

    # Split into paragraphs
    paragraphs = [p.strip() for p in content.split("\n\n") if p.strip()]
    
    print("--- TranslateGemma Local Confidential Translation ---")
    print(f"Model: translategemma:4b (Offline)\n")

    for i, p in enumerate(paragraphs):
        print(f"--- Paragraph {i+1} (Source) ---")
        print(p)
        print(f"\nTranslating...")
        
        output, latency = translate_text(p)
        
        print(f"--- Paragraph {i+1} (Translated - Hindi) ---")
        print(output)
        print(f"\nLatency: {latency:.2f} seconds")
        print("-" * 50)

if __name__ == "__main__":
    main()
