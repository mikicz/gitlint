from __future__ import annotations

from gitlint.git import GitCommit
from gitlint.rules import CommitRule, RuleViolation


class ValidateCommitTense(CommitRule):  # type: ignore
    """
    Enforce that each commit is in present tense, ie imperitive
    See https://cbea.ms/git-commit/#imperative
    """

    name = "commit-tense"
    id = "CC5"

    def validate(self, commit: GitCommit) -> None | list[RuleViolation]:
        title = commit.message.title

        first_word = title.split()[0]

        self.log.debug("The first word is %s", first_word)

        if not self.is_imperative(first_word) and first_word.lower() not in ["speed", "embed", "bring"]:
            msg = (
                f"The first word ({first_word!r}) of the commit should be imperative, ie not paste tense. "
                f"This word look like it's not! See https://cbea.ms/git-commit/#imperative."
            )
            return [RuleViolation(self.id, msg, line_nr=1)]

        return None

    def is_imperative(self, first_word: str) -> bool:
        """Returns whether the first word is in imperative tense."""
        return not first_word.lower().endswith(("ed", "ing"))
