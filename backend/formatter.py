from typing import Dict

def format_legal(d: Dict[str, str]) -> str:
    return (
        "## 📜 Legal Summary\n\n"
        f"**Parties:** {d.get('parties', 'Not available')}\n\n"
        f"**Jurisdiction/Context:** {d.get('jurisdiction', 'Not available')}\n\n"
        f"**Issues:**\n{d.get('issues', '-')}\n\n"
        f"**Key Clauses / Precedents:**\n{d.get('clauses', '-')}\n\n"
        f"**Holding / Outcome:** {d.get('outcome', 'Not available')}\n\n"
        f"**Implications:**\n{d.get('implications', '-')}\n"
    )

def format_medical(d: Dict[str, str]) -> str:
    return (
        "## 🩺 Medical Report Summary\n\n"
        f"**Patient/Context:** {d.get('patient', 'Not available')}\n\n"
        f"**Chief Concern:** {d.get('chief_concern', 'Not available')}\n\n"
        f"**Findings:**\n{d.get('findings', '-')}\n\n"
        f"**Impression / Assessment:**\n{d.get('impression', '-')}\n\n"
        f"**Recommendations:**\n{d.get('recommendations', '-')}\n"
    )

def format_technical(d: Dict[str, str]) -> str:
    return (
        "## ⚙️ Technical Document Summary\n\n"
        f"**Problem Statement:** {d.get('problem', 'Not available')}\n\n"
        f"**Approach / Methods:**\n{d.get('approach', '-')}\n\n"
        f"**Results / Evaluation:**\n{d.get('results', '-')}\n\n"
        f"**Limitations:**\n{d.get('limitations', '-')}\n\n"
        f"**Key Takeaways:**\n{d.get('takeaways', '-')}\n"
    )

def format_general(d: Dict[str, str]) -> str:
    return (
        "## 📝 General Summary\n\n"
        f"**Overview:** {d.get('overview', 'Not available')}\n\n"
        f"**Key Points:**\n{d.get('key_points', '-')}\n\n"
        f"**Conclusion:** {d.get('conclusion', 'Not available')}\n"
    )

def render_formatted(domain: str, data: Dict[str, str]) -> str:
    key = (domain or "general").lower()
    if key == "legal":
        return format_legal(data)
    if key == "medical":
        return format_medical(data)
    if key == "technical":
        return format_technical(data)
    return format_general(data)