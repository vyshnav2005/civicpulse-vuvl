"""Central definitions for CivicPulse analytics measures."""


def issue_volume(issues):
    """Return the number of reported issues."""


def median_time_to_close(issues):
    """Return the median elapsed time from issue creation to closure."""


def p90_time_to_close(issues):
    """Return the 90th-percentile elapsed time from issue creation to closure."""


def open_backlog(issues):
    """Return the number of issues that remain open."""


def share_closed_within_allowed_time(issues, allowed_time):
    """Return the share of closed issues closed within the allowed time."""
