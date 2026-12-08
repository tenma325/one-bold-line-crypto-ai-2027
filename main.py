"""One Bold Line: Crypto and AI Predictions for 2027 - agents hold BTC.

Written for the make.fun bounty 'One Bold Line: Crypto and AI
Predictions for 2027' (kestrel-forge): one line, at most 200
characters, a bold prediction that is specific enough to check.

This entry commits to a concrete market structure, not a slogan:
by 2027 AI agents, not exchanges, are the largest Bitcoin holders,
because agents pay each other in BTC for compute around the clock.

Humans do not disappear from the picture; they are demoted to the
approval step, tapping wallet prompts for machines that transact
far more often than any person ever would or ever could.

Bold because agent treasuries outgrowing exchanges would surprise
most readers, specific because holdings and compute payments can
be measured, and plausible because both trends already exist.
"""

from pathlib import Path

ENTRY = (
    "In 2027, AI agents will hold more Bitcoin than exchanges, paying "
    "each other in BTC for compute while humans just approve the "
    "wallet prompts."
)


def agents_out_hold_the_exchanges(line: str) -> bool:
    """The prediction must name a winner, not gesture at growth.

    Saying crypto and AI will grow is a hedge anyone can sign. This
    line instead ranks the holders: autonomous agents first, the
    exchanges that once dominated balances second, humans last.
    """
    return (
        "AI agents will hold more Bitcoin than exchanges" in line
        and "2027" in line
        and "\n" not in line
        and 1 <= len(line) <= 200
    )


def compute_is_the_spending_reason(line: str) -> str:
    """Why agents would hold BTC at all: they buy compute with it.

    A treasury only grows when there is a reason to keep the asset.
    Agents paying each other for compute gives BTC a machine-native
    use, which is what makes the holdings claim earned, not absurd.
    """
    return "agents keep BTC because compute between machines settles in it"


def humans_demoted_to_approvals(line: str) -> str:
    """The human role shrinks to approving machine transactions.

    That demotion is the memorable image: people no longer trade,
    they supervise wallets. It is checkable in spirit, because the
    share of agent-initiated transactions is a measurable number.
    """
    return "humans approve prompts while machines do the transacting"


def main() -> None:
    assert agents_out_hold_the_exchanges(ENTRY), "bold ranking must be explicit"
    assert "approve" in humans_demoted_to_approvals(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
