class ExperienceMatcher:
    """Calculates candidate and job experience compatibility."""

    MAX_SCORE = 30

    def calculate(
        self,
        candidate_experience: float,
        required_experience,
    ) -> int:
        """Calculate experience compatibility score."""

        if required_experience is None:
            return 20

        try:

            required_years = float(required_experience)

        except (
            TypeError,
            ValueError,
        ):

            return 15

        difference = candidate_experience - required_years

        if difference >= 0:
            return self.MAX_SCORE

        if difference >= -1:
            return 25

        if difference >= -2:
            return 15

        return 0
