import json
import re

from pydantic import ValidationError

from app.schemas.navigation import NavigationDecision


class NavigationResponseParser:
    """Parses and validates raw LLM navigation responses."""

    def parse(self, response: str) -> NavigationDecision:
        """Convert a raw LLM response into a validated navigation decision."""

        if not response or not response.strip():
            raise ValueError("LLM returned an empty response.")

        cleaned_response = self._clean_response(response)

        try:
            data = json.loads(cleaned_response)

            return NavigationDecision(**data)

        except json.JSONDecodeError as exc:
            raise ValueError(f"LLM returned invalid JSON: {response}") from exc

        except ValidationError as exc:
            raise ValueError(
                f"LLM returned an invalid navigation decision: {response}"
            ) from exc

    def _clean_response(self, response: str) -> str:
        """Remove Markdown wrappers and extract a JSON object."""

        response = response.strip()

        response = re.sub(
            r"^```(?:json)?\s*",
            "",
            response,
            flags=re.IGNORECASE,
        )

        response = re.sub(
            r"\s*```$",
            "",
            response,
        )

        json_match = re.search(
            r"\{.*\}",
            response,
            flags=re.DOTALL,
        )

        if json_match:
            return json_match.group(0)

        return response
