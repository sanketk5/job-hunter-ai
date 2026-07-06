import hashlib


class JobListingPageState:
    """Creates fingerprints for detecting repeated job listing states."""

    def create_fingerprint(
        self,
        page,
        job_urls: list[str],
    ) -> str:
        """Create a stable fingerprint from page URL and discovered jobs."""

        normalized_url = page.url.lower().rstrip("/")

        normalized_jobs = sorted(url.lower().rstrip("/") for url in job_urls)

        raw_state = "|".join(
            [
                normalized_url,
                *normalized_jobs,
            ]
        )

        return hashlib.sha256(raw_state.encode("utf-8")).hexdigest()
