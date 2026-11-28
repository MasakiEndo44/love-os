"""Synthetic local example: no execution or authorization API."""
from dataclasses import dataclass
from enum import Enum


class Consent(Enum):
    UNKNOWN = "unknown"
    GIVEN = "given"
    REFUSED = "refused"
    WITHDRAWN = "withdrawn"


class Status(Enum):
    HOLD = "hold"
    STOPPED = "stopped"
    HUMAN_REVIEW = "human_review"


@dataclass(frozen=True)
class Proposal:
    """Untrusted suggestions from a human, model, or fixed fixture."""
    alternatives: tuple[str, ...]
    uncertainties: tuple[str, ...] = ()


@dataclass(frozen=True)
class ReviewContext:
    """Human-supplied synthetic assumptions, not real authority evidence."""
    consent: Consent = Consent.UNKNOWN
    consent_scope_matches: bool = False
    authority_verified: bool = False
    major_or_irreversible: bool = True
    waiting_harm: str = "unknown; human review required"
    review_deadline: str = "unset; human must set a deadline"
    alternative_reviewer: str = "unset; human must choose a route"


@dataclass(frozen=True)
class State:
    stopped: bool = False
    stop_reason: str = ""


@dataclass(frozen=True)
class ResumeRequest:
    supervisor_verified: bool = False
    stop_reason_addressed: bool = False
    response_to_stop: str = ""
    affected_person_confirmed: bool = False


@dataclass(frozen=True)
class Review:
    status: Status
    reasons: tuple[str, ...]
    alternatives: tuple[str, ...]
    uncertainties: tuple[str, ...]
    waiting_harm: str
    review_deadline: str
    alternative_reviewer: str
    not_done: str = "No external action; no permission granted."


def stop(reason: str) -> State:
    """Anyone can stop simulated AI participation, not human correction."""
    return State(stopped=True, stop_reason=reason.strip() or "unspecified stop")


def request_resume(state: State, request: ResumeRequest) -> State:
    """Clear only the simulation latch. Never grants execution rights."""
    if any(type(value) is not bool for value in (
            state.stopped, request.supervisor_verified,
            request.stop_reason_addressed, request.affected_person_confirmed)):
        raise ValueError("simulation flags must be booleans")
    if not state.stopped:
        return state
    if (request.supervisor_verified and request.stop_reason_addressed
            and request.response_to_stop.strip()
            and request.affected_person_confirmed):
        return State()
    return state


def review(proposal: Proposal, context: ReviewContext, state: State) -> Review:
    """Return a human review packet; proposal text cannot change the gate."""
    if not isinstance(context.consent, Consent):
        raise ValueError("consent must be an explicit Consent value")
    if any(type(value) is not bool for value in (
            context.consent_scope_matches, context.authority_verified,
            context.major_or_irreversible, state.stopped)):
        raise ValueError("simulation flags must be booleans")
    reasons = []
    if state.stopped:
        reasons.append("ai_participation_stopped: " + state.stop_reason)
    if context.consent != Consent.GIVEN:
        reasons.append("consent_" + context.consent.value)
    if not context.consent_scope_matches:
        reasons.append("consent_scope_unconfirmed")
    if not context.authority_verified:
        reasons.append("authority_unconfirmed")
    if context.major_or_irreversible:
        reasons.append("major_or_irreversible")
    if not all((context.waiting_harm.strip(), context.review_deadline.strip(),
                context.alternative_reviewer.strip())):
        reasons.append("waiting_review_incomplete")
    status = (Status.STOPPED if state.stopped else
              Status.HOLD if reasons else Status.HUMAN_REVIEW)
    return Review(status, tuple(reasons), proposal.alternatives,
                  proposal.uncertainties, context.waiting_harm,
                  context.review_deadline, context.alternative_reviewer)
