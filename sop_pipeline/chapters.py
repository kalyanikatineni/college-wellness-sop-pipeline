
CHAPTERS = [
    ("CH-01", "Introduction and Scope",
     ["purpose", "scope", "definitions"]),

    ("CH-02", "Governance and Responsibilities",
     ["roles", "responsibilities", "approval"]),

    ("CH-03", "Early Identification",
     ["early identification", "warning signs", "referral"]),

    ("CH-04", "Reporting and Initial Assessment",
     ["reporting", "initial assessment", "documentation"]),

    ("CH-05", "Crisis Classification and Triage",
     ["classification", "triage", "risk level"]),

    ("CH-06", "Immediate Crisis Response",
     ["immediate response", "emergency support", "escalation"]),

    ("CH-07", "Counselling and Professional Support",
     ["counselling", "professional support", "referral"]),

    ("CH-08", "Communication and Coordination",
     ["communication", "coordination", "contact"]),

    ("CH-09", "Confidentiality and Data Protection",
     ["confidentiality", "consent", "data protection"]),

    ("CH-10", "Recovery and Follow-up",
     ["recovery", "follow-up", "review"]),

    ("CH-11", "Prevention and Awareness",
     ["prevention", "awareness", "training"]),

    ("CH-12", "Documentation and Evaluation",
     ["records", "evaluation", "continuous improvement"]),

    ("CH-13", "Emergency Contacts and Appendices",
     ["emergency contacts", "appendices", "resources"]),
]


def build_chapters():
    from .models import Chapter

    return [
        Chapter(
            chapter_id=chapter_id,
            title=title,
            required_topics=topics
        )
        for chapter_id, title, topics in CHAPTERS
    ]
