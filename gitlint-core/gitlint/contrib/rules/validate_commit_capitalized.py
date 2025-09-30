from __future__ import annotations

from gitlint.git import GitCommit
from gitlint.rules import CommitRule, RuleViolation


class ValidateCommitCapitalized(CommitRule):  # type: ignore
    """
    Enforce that the first word of each commit is capitalized
    See https://cbea.ms/git-commit/#capitalize
    """

    name = "commit-capitalize"
    id = "CC4"

    def validate(self, commit: GitCommit) -> None | list[RuleViolation]:
        title = commit.message.title

        first_word = title.split()[0]

        self.log.debug("The first word is %s", first_word)

        if not self.is_capitalised(first_word):
            msg = (
                f"The first word ({first_word!r}) of the commit should be capitalized. "
                f"This word looks like it's not! See https://cbea.ms/git-commit/#capitalize."
            )
            return [RuleViolation(self.id, msg, line_nr=1)]

        return None

    def is_capitalised(self, first_word: str) -> bool:
        return first_word[0].isupper()
