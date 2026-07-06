import json


class JobProcessingResponseParser:
    """Parses and validates structured job extraction responses."""

    REQUIRED_FIELDS = {
        "location",
        "remote_status",
        "employment_type",
        "experience",
        "skills",
        "description_summary",
    }

    VALID_REMOTE_STATUSES = {
        "remote",
        "hybrid",
        "onsite",
        "unknown",
    }

    VALID_EMPLOYMENT_TYPES = {
        "full-time",
        "part-time",
        "contract",
        "internship",
        "temporary",
        "unknown",
    }

    def parse(
        self,
        response: str,
    ) -> dict:
        """Parse and validate an LLM structured job response."""

        cleaned_response = self._clean_response(response)

        try:

            data = json.loads(cleaned_response)

        except json.JSONDecodeError as exc:

            raise ValueError("LLM returned invalid job JSON.") from exc

        if not isinstance(
            data,
            dict,
        ):

            raise ValueError("Job extraction response must be a JSON object.")

        missing_fields = self.REQUIRED_FIELDS - data.keys()

        if missing_fields:

            raise ValueError(f"Missing fields: {sorted(missing_fields)}")

        self._validate_remote_status(data)

        self._validate_employment_type(data)

        self._validate_skills(data)

        return data

    def _clean_response(
        self,
        response: str,
    ) -> str:
        """Remove common Markdown JSON formatting returned by LLMs."""

        cleaned = response.strip()

        if cleaned.startswith("```json"):

            cleaned = cleaned[len("```json") :]

        elif cleaned.startswith("```"):

            cleaned = cleaned[len("```") :]

        if cleaned.endswith("```"):

            cleaned = cleaned[: -len("```")]

        return cleaned.strip()

    def _validate_remote_status(
        self,
        data: dict,
    ) -> None:
        """Validate the normalized remote status value."""

        if data["remote_status"] not in self.VALID_REMOTE_STATUSES:

            data["remote_status"] = "unknown"

    def _validate_employment_type(
        self,
        data: dict,
    ) -> None:
        """Validate the normalized employment type value."""

        if data["employment_type"] not in self.VALID_EMPLOYMENT_TYPES:

            data["employment_type"] = "unknown"

    def _validate_skills(
        self,
        data: dict,
    ) -> None:
        """Validate and normalize the extracted skills list."""

        if not isinstance(
            data["skills"],
            list,
        ):

            data["skills"] = []

            return

        normalized_skills = []

        seen_skills = set()

        for skill in data["skills"]:

            if not isinstance(
                skill,
                str,
            ):

                continue

            cleaned_skill = skill.strip()

            normalized_key = cleaned_skill.lower()

            if not cleaned_skill or normalized_key in seen_skills:

                continue

            seen_skills.add(normalized_key)

            normalized_skills.append(cleaned_skill)

        data["skills"] = normalized_skills
