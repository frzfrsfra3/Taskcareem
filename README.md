# 🔍 AI Code Review Assistant

A production-ready Streamlit application that reviews code snippets using a carefully engineered LLM prompt. Delivers **3 actionable improvements + 1 positive note** for any programming language.

## 📦 Deliverables

| File | Description |
|------|-------------|
| `streamlit_app.py` | Full Streamlit application with mock mode + OpenAI API support |
| `SYSTEM_PROMPT.md` | The engineered system prompt with design rationale |
| `requirements.txt` | Python dependencies |

## 🚀 Quick Start (Local)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the app
streamlit run streamlit_app.py
```

The app will open at `http://localhost:8501`.

## 🌐 Deploy to Streamlit Community Cloud (Public Link)

1. Push these files to a public GitHub repository
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repo and deploy
4. Add your `OPENAI_API_KEY` in the Streamlit secrets manager (optional — mock mode works without it)

## 🎯 Features

- **Structured Reviews:** Consistent markdown format (Summary → Positive Note → 3 Recommendations → Quick Refactor)
- **Mock Mode:** Works without API keys for demos and testing
- **4 Example Snippets:** Python, JavaScript, SQL, Java pre-loaded
- **Export:** Download reviews as Markdown files
- **Priority Logic:** Security > Performance > Readability > Maintainability

## 💡 The Prompt Architecture

The system prompt enforces:
1. **Exactly 3 recommendations** (prevents overwhelm)
2. **Exactly 1 positive note** (morale + habit reinforcement)
3. **Concrete code examples** in every suggestion (copy-paste ready)
4. **Constructive educator tone** (senior mentor, not critic)

See `SYSTEM_PROMPT.md` for the full prompt engineering breakdown.

## 📊 Dataset

No external dataset is required for the zero-shot LLM prototype. For fine-tuning enhancement, see:
- [CodeReviewSE (StackExchange)](https://archive.org/details/stackexchange) — Public code review discussions
- [CodeXGlue](https://github.com/microsoft/CodeXGlue) — Microsoft code understanding dataset

## 📝 100-Word Summary

The AI Code Review Assistant is a Streamlit-based prototype that automates preliminary code reviews before human inspection. It uses a rigorously engineered system prompt to analyze any code snippet and return exactly three prioritized recommendations (Security > Performance > Readability) plus one specific positive note. The prompt enforces structured markdown output with concrete refactoring examples, ensuring feedback is actionable rather than generic. The app includes a mock mode for immediate demonstration without API keys, plus OpenAI integration for production use. This approach reduces senior developer review burden, accelerates junior developer learning, and standardizes code quality feedback across teams.

---

**Built for:** Developers, Engineering Managers, Bootcamp Instructors  
**Time to build:** ~45 minutes  
**Cost to run:** Free (mock mode) or ~$0.01-0.03 per review (OpenAI API)
