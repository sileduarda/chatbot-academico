import re

INTENT_PATTERNS = {
    "choose_test": [r"\bqual teste\b", r"\bque teste\b", r"\banova\b", r"\bregress"],
    "experimental_design": [r"\bdelineamento\b", r"\bdesenho\b", r"\bexperimental\b"],
    "hypothesis_kpi": [r"\bhip[oó]tese\b", r"\bm[eé]trica\b", r"\bkpi\b"],
    "assumption_check": [r"\bpressupost", r"\bnormalidade\b", r"\bres[ií]duo"],
    "results_interpretation": [r"\bp[- ]?valor\b", r"\bintervalo de confian", r"\befeito\b"],
    "data_prep": [r"\bmissing\b", r"\boutlier\b", r"\blimpeza\b", r"\bdicion[aá]rio\b"],
    "power_sample_size": [r"\btamanho amostral\b", r"\bpoder\b", r"\bpower\b"],
    "writing_reporting": [r"\bcomo escrever\b", r"\bm[eé]todos\b", r"\bresultados\b", r"\babnt\b"],
}

def detect_intent(text: str) -> str:
    t = text.lower()
    for intent, patterns in INTENT_PATTERNS.items():
        for p in patterns:
            if re.search(p, t):
                return intent
    return "general"