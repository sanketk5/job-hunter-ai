import json

from app.job_details.model import JobDetail


class JobProcessingPromptBuilder:
    """Builds prompts for extracting structured information from job pages."""

    def build(
        self,
        job: JobDetail,
    ) -> str:
        """Build a strict structured job extraction prompt."""

        input_data = {
            "title": job.title,
            "url": job.url,
            "description": job.description,
        }

        return f"""
You are a job information extraction system.

Extract structured information from the supplied job posting.

Return ONLY valid JSON.

Do not return markdown.

Do not return explanations.

Do not invent information.

If information is unavailable, use null.

For skills:
- Return only explicitly mentioned technical or professional skills.
- Remove duplicates.
- Do not include generic phrases.

For experience:
- Extract the required years of experience when explicitly mentioned.
- Otherwise return null.

For remote_status:
Return one of:
- remote
- hybrid
- onsite
- unknown

For employment_type:
Return one of:
- full-time
- part-time
- contract
- internship
- temporary
- unknown

Keep description_summary under 80 words.

Required JSON format:

{{
    "location": null,
    "remote_status": "unknown",
    "employment_type": "unknown",
    "experience": null,
    "skills": [],
    "description_summary": null
}}

JOB DATA:

{json.dumps(input_data, ensure_ascii=False)}
""".strip()
