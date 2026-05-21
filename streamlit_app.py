import streamlit as st
import requests
import json

# Page configuration
st.set_page_config(
    page_title="AI Code Review Assistant",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1E88E5;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .positive-note {
        background-color: #E8F5E9;
        border-left: 4px solid #4CAF50;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .recommendation {
        background-color: #FFF3E0;
        border-left: 4px solid #FF9800;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .code-block {
        background-color: #263238;
        color: #aed581;
        padding: 1rem;
        border-radius: 0.5rem;
        font-family: 'Courier New', monospace;
        overflow-x: auto;
    }
    .stTextArea textarea {
        font-family: 'Courier New', monospace;
        font-size: 14px;
    }
</style>
""", unsafe_allow_html=True)

# System prompt for the Code Review Assistant
SYSTEM_PROMPT = """You are an expert Code Review Assistant with deep expertise in software engineering, clean code practices, design patterns, and multiple programming languages.

## Your Task
Review the provided code snippet and deliver structured, actionable feedback.

## Rules
1. **Recommend exactly THREE improvements.** Prioritize by: Security > Performance > Readability > Maintainability.
   - For each: Identify the issue, explain why it matters, and provide a concrete code suggestion.
2. **Provide exactly ONE positive note.** Be specific about what the developer did well.
3. **Be concise but thorough.** Avoid generic advice; reference specific lines or patterns.
4. **Use markdown formatting.** Code suggestions must be in fenced code blocks with language tags.
5. **Tone:** Constructive, educational, and respectful. Never be condescending.

## Output Format
### 🔍 Review Summary
1-2 sentence overview of the code quality.

### ✅ Positive Note
- **Strength:** [Specific good practice observed]
- **Impact:** [Why this matters]

### 📝 Recommendations
#### 1. [Category: e.g., Readability/Performance/Security/Maintainability]
- **Issue:** [Specific problem in the code]
- **Why:** [Impact on codebase]
- **Suggestion:**
```[language]
[Refactored code example]
```

#### 2. [Category]
[Same structure]

#### 3. [Category]
[Same structure]

### 💡 Quick Refactor (Optional)
If applicable, provide a complete improved version of the entire snippet.
"""

# Example code snippets
EXAMPLES = {
    "Python - Data Processing": """def process(data):
    result = []
    for i in range(len(data)):
        if data[i]['active'] == True:
            temp = {}
            temp['id'] = data[i]['id']
            temp['value'] = data[i]['value'] * 2
            result.append(temp)
    return result""",

    "JavaScript - API Call": """function getUserData(userId) {
    fetch('https://api.example.com/users/' + userId)
        .then(res => res.json())
        .then(data => {
            console.log(data);
            return data;
        })
        .catch(err => console.log(err));
}""",

    "SQL - Query": """SELECT * FROM orders o, customers c WHERE o.customer_id = c.id AND c.status = 'active'""",

    "Java - Class Design": """public class UserManager {
    public String dbUrl = "jdbc:mysql://localhost:3306/mydb";
    public String user = "admin";
    public String pass = "password123";

    public List<User> getAllUsers() {
        Connection conn = DriverManager.getConnection(dbUrl, user, pass);
        Statement stmt = conn.createStatement();
        ResultSet rs = stmt.executeQuery("SELECT * FROM users");
        List<User> users = new ArrayList<>();
        while (rs.next()) {
            User u = new User();
            u.setId(rs.getInt("id"));
            u.setName(rs.getString("name"));
            users.add(u);
        }
        return users;
    }
}"""
}

# Sidebar
with st.sidebar:
    st.markdown("### ⚙️ Configuration")

    api_option = st.radio(
        "API Backend:",
        ["OpenAI GPT-4", "OpenAI GPT-3.5", "Local/Mock Mode (Demo)"]
    )

    if "Local" not in api_option:
        api_key = st.text_input("API Key:", type="password", placeholder="sk-...")
    else:
        api_key = None
        st.info("Mock mode returns pre-generated reviews for demonstration.")

    st.markdown("---")
    st.markdown("### 📊 Stats")
    if 'review_count' not in st.session_state:
        st.session_state.review_count = 0
    st.metric("Reviews Generated", st.session_state.review_count)

    st.markdown("---")
    st.markdown("Built with ❤️ for developers")

# Main content
st.markdown('<div class="main-header">🔍 AI Code Review Assistant</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Paste your code snippet below. Get 3 actionable improvements + 1 positive note.</div>', unsafe_allow_html=True)

# Example selector
col1, col2 = st.columns([1, 3])
with col1:
    selected_example = st.selectbox(
        "Load an example:",
        ["Custom Code"] + list(EXAMPLES.keys())
    )

# Code input
if selected_example == "Custom Code":
    code_input = st.text_area(
        "Your Code Snippet:",
        height=300,
        placeholder="Paste your code here...",
        help="Supports any programming language"
    )
else:
    code_input = st.text_area(
        "Your Code Snippet:",
        value=EXAMPLES[selected_example],
        height=300,
        help="Supports any programming language"
    )

language = st.text_input("Language (optional):", placeholder="e.g., Python, JavaScript, Java")

# Mock responses for demo mode
MOCK_REVIEWS = {
    "Python - Data Processing": """### 🔍 Review Summary
The function works but uses verbose, non-Pythonic patterns that hurt readability and performance.

### ✅ Positive Note
- **Strength:** You correctly initialized an empty list and built a result set, showing good understanding of data transformation logic.
- **Impact:** This functional approach makes the code's intent clear despite the verbose syntax.

### 📝 Recommendations
#### 1. Readability: Use list comprehensions instead of explicit loops
- **Issue:** The explicit `for` loop with `range(len(data))` is verbose and un-Pythonic.
- **Why:** List comprehensions are more readable, faster (C-optimized), and reduce cognitive load.
- **Suggestion:**
```python
def process(data):
    return [
        {'id': item['id'], 'value': item['value'] * 2}
        for item in data
        if item.get('active')
    ]
```

#### 2. Maintainability: Use `.get()` for dictionary access
- **Issue:** Direct key access `data[i]['active']` raises `KeyError` if keys are missing.
- **Why:** Defensive programming prevents runtime crashes on malformed data.
- **Suggestion:**
```python
# Instead of: data[i]['active']
# Use: item.get('active', False)
```

#### 3. Performance: Avoid repeated dictionary lookups
- **Issue:** `data[i]` is accessed 4 times per iteration, causing redundant hash lookups.
- **Why:** Local variable assignment reduces overhead and improves readability.
- **Suggestion:**
```python
for item in data:
    if item.get('active'):
        result.append({
            'id': item['id'],
            'value': item['value'] * 2
        })
```

### 💡 Quick Refactor
```python
def process(data):
    """Process active items, doubling their values."""
    return [
        {'id': item['id'], 'value': item['value'] * 2}
        for item in data
        if item.get('active')
    ]
```""",

    "JavaScript - API Call": """### 🔍 Review Summary
The function handles async operations but lacks error handling, return consistency, and could benefit from modern async/await syntax.

### ✅ Positive Note
- **Strength:** You correctly chain `.then()` and `.catch()`, showing understanding of Promise flow.
- **Impact:** This prevents unhandled promise rejections and keeps the async chain clean.

### 📝 Recommendations
#### 1. Maintainability: Use async/await for cleaner async flow
- **Issue:** Promise chaining becomes hard to read with nested `.then()` blocks.
- **Why:** Async/await is more readable, easier to debug, and handles errors more naturally.
- **Suggestion:**
```javascript
async function getUserData(userId) {
    try {
        const res = await fetch(`https://api.example.com/users/${userId}`);
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const data = await res.json();
        console.log(data);
        return data;
    } catch (err) {
        console.error('Failed to fetch user:', err);
        throw err; // Re-throw for caller to handle
    }
}
```

#### 2. Reliability: The function doesn't actually return the data
- **Issue:** `return data` inside `.then()` doesn't return from `getUserData`.
- **Why:** Callers will receive `undefined` instead of the user data.
- **Suggestion:** Return the promise chain or use async/await as shown above.

#### 3. Security: Validate response before parsing
- **Issue:** `res.json()` is called without checking `res.ok` or content-type.
- **Why:** Prevents crashes on HTML error pages or invalid JSON responses.
- **Suggestion:**
```javascript
if (!res.ok) throw new Error(`HTTP ${res.status}`);
const contentType = res.headers.get('content-type');
if (!contentType || !contentType.includes('application/json')) {
    throw new TypeError("Received non-JSON response");
}
```

### 💡 Quick Refactor
```javascript
async function getUserData(userId) {
    try {
        const res = await fetch(`https://api.example.com/users/${userId}`);
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const data = await res.json();
        return data;
    } catch (err) {
        console.error('Fetch failed:', err);
        throw err;
    }
}
```""",

    "default": """### 🔍 Review Summary
The code achieves its functional goal but has room for improvement in readability, robustness, and modern best practices.

### ✅ Positive Note
- **Strength:** The code structure shows clear logical flow and separation of concerns.
- **Impact:** This makes the initial understanding of the codebase straightforward for new developers.

### 📝 Recommendations
#### 1. Readability: Add meaningful comments and docstrings
- **Issue:** Missing documentation makes intent unclear for complex logic blocks.
- **Why:** Future maintainers (including yourself) will need context for business logic.
- **Suggestion:**
```
/** 
 * Brief description of what this does
 * @param {type} name - description
 * @returns {type} description
 */
```

#### 2. Maintainability: Extract magic numbers/strings to constants
- **Issue:** Hardcoded values are scattered throughout the code.
- **Why:** Centralized constants make updates safer and prevent inconsistent values.
- **Suggestion:**
```python
MAX_RETRY_COUNT = 3
TIMEOUT_SECONDS = 30
API_BASE_URL = "https://api.example.com"
```

#### 3. Robustness: Add input validation at function boundaries
- **Issue:** Functions assume valid inputs without checking types or ranges.
- **Why:** Fail-fast validation catches bugs early and provides clear error messages.
- **Suggestion:**
```python
def process(data):
    if not isinstance(data, list):
        raise TypeError("Expected list, got {}".format(type(data)))
    if not data:
        return []
    # ... rest of logic
```

### 💡 Quick Refactor
Consider adding type hints (Python), JSDoc (JavaScript), or unit tests to formalize the contract this code provides."""
}

# Review button
col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 4])
with col_btn1:
    review_clicked = st.button("🔍 Review Code", type="primary", use_container_width=True)
with col_btn2:
    clear_clicked = st.button("🗑️ Clear", use_container_width=True)

if clear_clicked:
    st.session_state.review_result = None
    st.rerun()

if review_clicked:
    if not code_input.strip():
        st.error("Please enter some code to review!")
    else:
        with st.spinner("Analyzing code structure, patterns, and best practices..."):
            if api_key and "Local" not in api_option:
                # Real API call
                model = "gpt-4" if "GPT-4" in api_option else "gpt-3.5-turbo"
                try:
                    headers = {
                        "Authorization": f"Bearer {api_key}",
                        "Content-Type": "application/json"
                    }
                    payload = {
                        "model": model,
                        "messages": [
                            {"role": "system", "content": SYSTEM_PROMPT},
                            {"role": "user", "content": f"Language: {language or 'Unknown'}\n\n```\n{code_input}\n```"}
                        ],
                        "temperature": 0.3,
                        "max_tokens": 2000
                    }
                    response = requests.post(
                        "https://api.openai.com/v1/chat/completions",
                        headers=headers,
                        json=payload,
                        timeout=60
                    )
                    if response.status_code == 200:
                        result = response.json()['choices'][0]['message']['content']
                        st.session_state.review_result = result
                        st.session_state.review_count += 1
                    else:
                        st.error(f"API Error: {response.status_code} - {response.text}")
                except Exception as e:
                    st.error(f"Request failed: {str(e)}")
            else:
                # Mock mode
                import time
                time.sleep(1.5)  # Simulate processing
                result = MOCK_REVIEWS.get(selected_example, MOCK_REVIEWS["default"])
                st.session_state.review_result = result
                st.session_state.review_count += 1

# Display results
if 'review_result' in st.session_state and st.session_state.review_result:
    st.markdown("---")
    st.markdown("### 📋 Review Results")
    st.markdown(st.session_state.review_result)

    # Export option
    st.download_button(
        "📥 Download Review as Markdown",
        st.session_state.review_result,
        file_name="code_review.md",
        mime="text/markdown"
    )

# Footer
st.markdown("---")
st.caption("💡 Tip: For best results, include complete functions or classes rather than fragments. The assistant supports all major programming languages.")
