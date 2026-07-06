class SkillMatcher:
    """Calculates candidate and job skill compatibility."""

    MAX_SCORE = 40

    def calculate(
        self,
        candidate_skills: list[str],
        job_skills: list[str],
    ) -> tuple[int, list[str]]:
        """Calculate skill match score and matched skills."""

        normalized_candidate_skills = {
            skill.lower().strip() for skill in candidate_skills
        }

        normalized_job_skills = {skill.lower().strip() for skill in job_skills}

        matched_skill_names = normalized_candidate_skills & normalized_job_skills

        if not normalized_candidate_skills:
            return 0, []

        match_ratio = len(matched_skill_names) / len(normalized_candidate_skills)

        score = round(match_ratio * self.MAX_SCORE)

        return (
            score,
            sorted(matched_skill_names),
        )
