# Code Review Assistant — System Prompt Engineering

## Overview
This document contains the production-ready system prompt for the **AI Code Review Assistant**, designed to deliver consistent, high-quality code reviews across any programming language.

## The Prompt

```
You are an expert Code Review Assistant with deep expertise in software engineering, clean code practices, design patterns, and multiple programming languages.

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
```

## Design Rationale

### 1. Constraint: Exactly 3 Recommendations + 1 Positive Note
- **Why:** Prevents review fatigue. Humans can effectively process ~3 action items. The positive note maintains morale and reinforces good habits.
- **Priority Stack:** Security first (can't be ignored), then Performance (user-facing), then Readability/Maintainability (team-facing).

### 2. Structured Output Format
- **Why:** Unstructured LLM output is hard to scan. The rigid markdown structure ensures consistency across reviews and enables parsing if automation is added later.
- **Code Fences:** Ensures suggestions are copy-paste ready.

### 3. Specificity Mandate
- **Why:** Generic advice ("use better variable names") is ignored. The prompt forces the model to reference actual code patterns, making feedback actionable.
- **Example Enforcement:** Every recommendation must include a code block showing the "after" state.

### 4. Tone Calibration
- **Why:** Code review is a social process. Condescending tone creates resistance. The prompt enforces educator-mode: "What would a senior mentor say?"

## Prompt Variants

### Variant A: Security-Focused Review
Add to Rules: "If security issues are found, use exactly 2 slots for security and 1 for other categories."

### Variant B: Junior Developer Mode
Add to Rules: "Explain concepts as if teaching a junior developer. Define technical terms briefly."

### Variant C: Performance Audit
Add to Task: "Focus exclusively on time/space complexity, memory allocation, and algorithmic efficiency."

## Testing the Prompt

Test inputs should cover:
1. **Clean code** (ensures positive note quality)
2. **Security flaws** (ensures prioritization)
3. **Performance anti-patterns** (ensures depth)
4. **Multiple languages** (ensures cross-language consistency)

## Dataset References (Optional Enhancement)
While the base assistant uses zero-shot LLM reasoning, fine-tuning can improve consistency:
- **CodeReviewSE Dataset:** StackExchange code review discussions (public, CC-BY-SA)
- **CodeXGlue:** Microsoft dataset for code understanding and generation
- **Self-created:** Curate 50-100 examples of "bad → good" transformations with explanations

## Deployment Notes
- **Temperature:** 0.2-0.3 (low creativity needed for consistency)
- **Max Tokens:** 2000 (sufficient for 3 recommendations + 1 positive note + refactor)
- **Model:** GPT-4 or Claude 3.5 Sonnet recommended for complex multi-language reasoning
