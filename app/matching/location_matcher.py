class LocationMatcher:
    """Calculates candidate and job location compatibility."""

    MAX_SCORE = 30

    def calculate(
        self,
        job_location: str | None,
        remote_status: str | None,
        preferred_locations: list[str],
        accepts_remote: bool,
    ) -> int:
        """Calculate location and remote-work compatibility score."""

        normalized_remote_status = (remote_status or "").lower()

        if accepts_remote and normalized_remote_status == "remote":
            return self.MAX_SCORE

        if not job_location:
            return 10

        normalized_location = job_location.lower()

        for preferred_location in preferred_locations:

            if preferred_location.lower() in normalized_location:
                return self.MAX_SCORE

        if normalized_remote_status == "hybrid":
            return 15

        return 0
