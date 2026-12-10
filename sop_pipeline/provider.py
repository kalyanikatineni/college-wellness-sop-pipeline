
class MockProvider:

    def generate(self, chapter, evidence):

        evidence_text = "\n".join(
            item.get("text", "")
            for item in evidence
        )

        topics = ", ".join(
            chapter.required_topics
        )

        content = f"""
{chapter.title}

1. Purpose:
This chapter explains the procedures for {chapter.title.lower()}.

2. Scope:
This procedure applies to relevant college support activities.

3. Required Topics:
{topics}

4. Responsibilities:
Authorised college staff must follow approved institutional
policies and procedures.

5. Evidence-Based Guidance:
{evidence_text}

6. Documentation:
All relevant activities must be documented securely.

7. Review:
The procedure must be reviewed and approved by authorised
institutional personnel.
"""

        return content.strip()
