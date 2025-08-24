LEGAL_JSON_SCHEMA = (
    "From the combined bullet summary, produce a JSON object with keys strictly as below:\n"
    "- \"parties\" (one sentence)\n"
    "- \"jurisdiction\" (one phrase)\n"
    "- \"issues\" (bulleted markdown string)\n"
    "- \"clauses\" (bulleted markdown string for key clauses/precedents)\n"
    "- \"outcome\" (one sentence)\n"
    "- \"implications\" (bulleted markdown string)\n"
    "Fill missing with 'Not available'. Return minified JSON only."
)

MEDICAL_JSON_SCHEMA = (
    "From the combined bullet summary, produce a JSON object with keys strictly as below:\n"
    "- \"patient\" (one phrase of context)\n"
    "- \"chief_concern\" (one sentence)\n"
    "- \"findings\" (bulleted markdown string)\n"
    "- \"impression\" (bulleted markdown or 1–2 sentences)\n"
    "- \"recommendations\" (bulleted markdown string)\n"
    "Fill missing with 'Not available'. Return minified JSON only."
)

TECHNICAL_JSON_SCHEMA = (
    "From the combined bullet summary, produce a JSON object with keys strictly as below:\n"
    "- \"problem\" (one sentence)\n"
    "- \"approach\" (bulleted markdown string)\n"
    "- \"results\" (bulleted markdown string)\n"
    "- \"limitations\" (bulleted markdown string)\n"
    "- \"takeaways\" (bulleted markdown string)\n"
    "Fill missing with 'Not available'. Return minified JSON only."
)

GENERAL_JSON_SCHEMA = (
    "From the combined bullet summary, produce a JSON object with keys strictly as below:\n"
    "- \"overview\" (1–2 sentences)\n"
    "- \"key_points\" (bulleted markdown string)\n"
    "- \"conclusion\" (1–2 sentences)\n"
    "Fill missing with 'Not available'. Return minified JSON only."
)

SCHEMAS = {
    "legal": LEGAL_JSON_SCHEMA,
    "medical": MEDICAL_JSON_SCHEMA,
    "technical": TECHNICAL_JSON_SCHEMA,
    "general": GENERAL_JSON_SCHEMA,
}