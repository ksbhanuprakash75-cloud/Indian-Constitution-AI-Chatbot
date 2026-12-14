# Indian Constitution AI Chatbot · ಸಂವಿಧಾನ

Samvidhana helps students look up constitutional rights, institutions and articles in English or Kannada. It selects from **37 bilingual study notes** based on selected NCERT chapters for Classes 6–12. Each answer links to a chapter.

| Try asking | Expected result |
| --- | --- |
| ಶಿಕ್ಷಣದ ಹಕ್ಕು ಯಾವ ಅನುಚ್ಛೇದ? | ಅನುಚ್ಛೇದ 21A · ಉಚಿತ ಮತ್ತು ಕಡ್ಡಾಯ ಶಿಕ್ಷಣ |
| What is Article 21? | Protection of life and personal liberty |
| Explain the Preamble | Constitutional values and goals |
| Who won the cricket match? | No matching note |

## Quick start on macOS or Linux

Use Python 3.10 or newer. The built-in web interface works without an API key or extra packages.

```bash
git clone https://github.com/ksbhanuprakash75-cloud/Indian-Constitution-AI-Chatbot.git
cd Indian-Constitution-AI-Chatbot
python3 app.py
```

Open [the local chatbot](http://127.0.0.1:8765). Press Ctrl+C to stop it.

## Run with Streamlit

From the project directory, run the following commands.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

Open [Streamlit](http://localhost:8501). Both interfaces use the same study notes. Choose Auto, ಕನ್ನಡ or English for answers.

## Enable Groq

1. Create a key in the [Groq Console](https://console.groq.com/keys).
2. Run `cp -n .env.example .env` and edit `.env` locally. Set `GROQ_API_KEY` to your key.
3. The default model is `openai/gpt-oss-120b`. If Groq returns `model_not_found`, set `GROQ_MODEL` to an available model that supports JSON object responses.
4. Restart the app. Environment variables take precedence over the file.

Keep credentials out of Git, chat messages and screenshots. Revoke any exposed key. Without a key, use short topic phrases or article numbers.

## Deploy on Streamlit Community Cloud

Open [Streamlit Community Cloud](https://share.streamlit.io/) and create an app from GitHub.

| Setting | Value |
| --- | --- |
| Repository | `ksbhanuprakash75-cloud/Indian-Constitution-AI-Chatbot` |
| Branch | `main` |
| Main file | `streamlit_app.py` |

For Groq, add `GROQ_API_KEY` as a top-level quoted string in the app’s **Secrets** settings. Deploy and try the questions above. Limit app access if you want to control API usage. GitHub Pages alone cannot run this Python backend.

## ಪ್ರಾರಂಭಿಸುವುದು

1. ZIP ಅನ್ನು ಸಂಪೂರ್ಣವಾಗಿ extract ಮಾಡಿ. Python 3.10 ಅಥವಾ ಹೊಸ ಆವೃತ್ತಿ ಬಳಸಿ. ಬೇರೆ ಪ್ಯಾಕೇಜ್ ಬೇಕಿಲ್ಲ.
2. Windows ನಲ್ಲಿ Start.bat ತೆರೆಯಿರಿ. ಮೊದಲ ಬಾರಿ .env ಫೈಲ್ ಸೃಷ್ಟಿಯಾಗುತ್ತದೆ. Groq ಬಳಸಲು ಅದರಲ್ಲಿ GROQ_API_KEY= ನಂತರ ನಿಮ್ಮ key ಬರೆದು ಉಳಿಸಿ. ಸರ್ವರ್ ಮರುಪ್ರಾರಂಭಿಸಿ.
3. Mac / Linux ನಲ್ಲಿ Terminal ಮೂಲಕ ಈ ಫೋಲ್ಡರ್‌ಗೆ ಬಂದು ಕೆಳಗಿನ ಆಜ್ಞೆಗಳನ್ನು ಬಳಸಿ. ಮೊದಲು .env.example ಅನ್ನು .env ಎಂದು ನಕಲಿಸಿ ನಿಮ್ಮ key ಸೇರಿಸಿ.
4. ಬ್ರೌಸರ್‌ನಲ್ಲಿ http://127.0.0.1:8765 ತೆರೆಯಿರಿ. ನಿಲ್ಲಿಸಲು Ctrl+C ಬಳಸಿ.

## Scope and sources

37 bilingual study notes on selected constitutional topics. These are original summaries based on the following NCERT books in the editions available through Philoid.

- VI–VIII Social and Political Life I–III
- IX–X Democratic Politics I–II
- XI Indian Constitution at Work
- XII Politics in India Since Independence

Each result links to its relevant chapter. A chapter supplies the concept and may omit the article number. Article numbers are lookup labels cross-referenced with https://github.com/civictech-India/constitution-of-india . Check current legal text at https://legislative.gov.in/constitution-of-india/ . Editions and numbering can differ. The ZIP contains no textbook scans. This is a limited school study aid. It does not cover every provision, case, or textbook and cannot give personal legal advice.

## How it works

train.py fits a TF-IDF index on bilingual keywords in lessons.txt. The bundled index.json is rebuilt when the data changes. This is retrieval training only. Groq's language model weights remain unchanged. In Groq mode, the server sends the question and ranked English note catalogue to Groq for selection. It accepts only an in-range integer ID and checks explicit article references. Only local notes can appear as answers. A rejected question yields an empty object and a status notice. A model may still choose a wrong note or miss a valid question. Each question is independent.

Keep .env private. Do not share a configured folder. No API key is sent to the browser. Avoid entering private details in questions. The server binds to localhost for personal use. Source links require internet. If Groq fails, check the key, model availability, network and rate limits. Clear the key and restart for local search.

## Maintenance

Each UTF-8 line in lessons.txt contains chapter codes, reference, keywords, English and Kannada separated by vertical bars. Only add verified Constitution material. Source keys in sources.json use the NCERT file code. Update source() for other URL formats. Run `python train.py` and `python -m unittest -v` from this folder, then restart. Tests use simulated Groq responses and require no credentials.
