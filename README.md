# TranslateGemma: Offline Confidential Translator

A privacy-focused translation tool powered by Google's **TranslateGemma 4B** and **Ollama**. This project demonstrates how sensitive enterprise data can be translated locally without ever leaving your infrastructure.

## 🛡️ Offline Privacy vs. Cloud APIs

| Feature | TranslateGemma (Offline) | Cloud Translation APIs (Google/Azure/OpenAI) |
| :--- | :--- | :--- |
| **Data Privacy** | 100% Local. No data leaves the machine. | Data is sent to external servers for processing. |
| **Security** | Air-gapped compatible. | Requires internet connectivity. |
| **Compliance** | Ideal for HIPAA, GDPR, and NDA-restricted data. | Requires complex Data Processing Agreements (DPAs). |
| **Cost** | Free (Self-hosted). | Pay-per-character/token. |
| **Latency** | Dependent on local hardware (GPU/CPU). | Dependent on network and API load. |

## 🚀 Installation & Setup

1. **Install Ollama**: Download from [ollama.com](https://ollama.com).
2. **Pull TranslateGemma**:
   ```bash
   ollama pull translategemma:4b
   ```
3. **Install dependencies**:
   ```bash
   pip install ollama
   ```

## 🛠️ Usage

Translate the sensitive paragraphs in `sample_sensitive.txt`:

```bash
python translate.py
```

## 📊 Performance Testing

The system is designed to provide near-instant translations. Local performance on modern hardware (e.g., RTX 30/40 series or Apple M-series) typically achieves sub-5 second latency for short paragraphs.
