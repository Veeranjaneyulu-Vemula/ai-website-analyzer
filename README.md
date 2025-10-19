# 🧠 AI Website Analyzer

> **A LangChain + OpenAI GPT-4o-mini powered analyzer that extracts and interprets website content through expert perspectives.**

---

## 🌍 Overview

The **AI Website Analyzer** reads any public website, analyzes its content using OpenAI’s GPT models,  
and delivers structured insights as if reviewed by real industry experts —  
**Marketing**, **Business Analysis**, **UX Design**, and **Content Strategy**.

This project demonstrates end-to-end LangChain usage:  
document loading → prompt design → model invocation → structured JSON output.

---

## 🚀 Features

✅ Web scraping via `WebBaseLoader`  
✅ Role-based expert analysis (Marketing, Business, UX, or Content)  
✅ GPT-4o-mini reasoning with dynamic system prompts  
✅ Clean JSON output containing:

- `main_topic`
- `target_audience`
- `3_key_insights`
- `professional_recommendation`
- `quality_score (1–10)`

---

## 🧩 Tech Stack

| Layer | Technology |
|-------|-------------|
| **AI Model** | OpenAI `gpt-4o-mini` |
| **Framework** | LangChain |
| **Environment** | Python 3.11+ |
| **Config** | dotenv |
| **Parsing** | BeautifulSoup4 *(optional)* |

---

## ⚙️ Installation

### 1️⃣ Clone the repository
```bash
git clone https://github.com/<your-github-username>/ai-website-analyzer.git
cd ai-website-analyzer
2️⃣ Create and activate a virtual environment
bash
Copy code
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
3️⃣ Install dependencies
bash
Copy code
pip install -r requirements.txt
4️⃣ Configure environment variables
Copy the example file and insert your OpenAI key:

bash
Copy code
cp .env.example .env
Then open .env and add:

bash
Copy code
OPENAI_API_KEY=sk-yourkeyhere
▶️ Usage
Run the analyzer interactively:

bash
Copy code
python ai_website_analyzer.py
Then:

Enter a website URL when prompted.

Choose your expert role.

View AI-generated insights in structured JSON format.

🧠 Example Output
json
Copy code
{
  "main_topic": "SaaS Product Landing Page",
  "target_audience": "Startup founders and tech teams",
  "3_key_insights": [
    "Strong headline clarity",
    "Weak CTA visibility",
    "Consistent brand tone"
  ],
  "professional_recommendation": "Highlight the value proposition and reposition CTAs.",
  "quality_score": 8
}
🗂️ Project Structure
Copy code
AI_WEBSITE_ANALYZER/
├─ ai_website_analyzer.py
├─ requirements.txt
├─ .gitignore
├─ .env.example
└─ README.md
🧪 Development Notes
Keep your .env file private — never push it to GitHub.

Tested on Python 3.11 with langchain-openai >= 0.3.28.

Extendable: you can wrap this script into a FastAPI or Streamlit app later.

🪪 License
Released under the MIT License.
You’re free to modify, distribute, and use this project commercially with attribution.

yaml
Copy code

---

### ✅ Summary of what’s improved:
| Change | Why |
|--------|-----|
| Proper fenced code blocks for commands (`bash`, `json`) | Renders clean on GitHub |
| Closed code blocks after each command section | Prevents formatting breaks |
| Restored headings (### etc.) for structure | Easier to navigate |
| Consistent spacing between sections | Cleaner visual layout |
| Emojis + markdown syntax balanced | Professional readability |

---

💡 **Next step:**  
Replace `<your-github-username>` with your actual GitHub handle,  
then run:
```bash
git add README.md
git commit -m "docs: finalize README for AI Website Analyzer"
git push origin main

