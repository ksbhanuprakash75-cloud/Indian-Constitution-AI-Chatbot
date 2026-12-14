# Samvidhana | ಸಂವಿಧಾನ

## ಪ್ರಾರಂಭಿಸುವುದು

1. ZIP ಅನ್ನು ಸಂಪೂರ್ಣವಾಗಿ extract ಮಾಡಿ. Python 3.10 ಅಥವಾ ಹೊಸ ಆವೃತ್ತಿ ಬಳಸಿ. ಬೇರೆ ಪ್ಯಾಕೇಜ್ ಬೇಕಿಲ್ಲ.
2. Windows ನಲ್ಲಿ Start.bat ತೆರೆಯಿರಿ. ಮೊದಲ ಬಾರಿ .env ಫೈಲ್ ಸೃಷ್ಟಿಯಾಗುತ್ತದೆ. Groq ಬಳಸಲು ಅದರಲ್ಲಿ GROQ_API_KEY= ನಂತರ ನಿಮ್ಮ key ಬರೆದು ಉಳಿಸಿ. ಸರ್ವರ್ ಮರುಪ್ರಾರಂಭಿಸಿ.
3. Mac / Linux ನಲ್ಲಿ Terminal ಮೂಲಕ ಈ ಫೋಲ್ಡರ್‌ಗೆ ಬಂದು ಕೆಳಗಿನ ಆಜ್ಞೆಗಳನ್ನು ಬಳಸಿ. ಮೊದಲು .env.example ಅನ್ನು .env ಎಂದು ನಕಲಿಸಿ ನಿಮ್ಮ key ಸೇರಿಸಿ.
4. ಬ್ರೌಸರ್‌ನಲ್ಲಿ http://127.0.0.1:8765 ತೆರೆಯಿರಿ. ನಿಲ್ಲಿಸಲು Ctrl+C ಬಳಸಿ.

## Setup

Requires only Python 3.10+ and a browser. Extract the entire folder. To enable Groq, copy .env.example to .env and set GROQ_API_KEY using a key from https://console.groq.com/keys. The optional GROQ_MODEL must support JSON object responses. Shell variables take priority. Restart after editing.

Windows users can double-click Start.bat or run `py app.py`. On macOS or Linux run `python3 app.py`. Visit http://127.0.0.1:8765. With a blank key, try “Article 21”, “ಶಿಕ್ಷಣದ ಹಕ್ಕು ಯಾವ ಅನುಚ್ಛೇದ?” or a sample button. Local search supports short, recognised phrases. Use Auto for script detection or choose a language for the answer. English chapter titles are retained.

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

## Streamlit

Install with `python3 -m pip install -r requirements.txt`. Start with `python3 -m streamlit run streamlit_app.py`. The standalone server and Streamlit share the same notes and optional Groq configuration. Both default to `openai/gpt-oss-120b`.

For Streamlit Community Cloud select this repository, the main branch and `streamlit_app.py`. Set GROQ_API_KEY as a top-level string in the service's Secrets settings, then restart. Never commit your key. Without a key, short queries work locally. Keep access private to limit API charges. GitHub Pages cannot run the Python backend.
