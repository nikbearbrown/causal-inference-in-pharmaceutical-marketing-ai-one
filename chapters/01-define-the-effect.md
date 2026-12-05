# 1. Define the effect before counting

A fictional pharmaceutical education office has a new format for its administrative training packet, a guide to finding forms and workshops. The office reports that 34 of 100 professional contacts in early-rollout teams filed a verified information request, compared with 27 of 100 in delayed teams. Someone writes: “The packet increased professional engagement by seven percentage points.” Stop at *the packet*. The spreadsheet has not yet earned those words.

## Write a quantity that could be wrong

| Element | Study specification |
| --- | --- |
| Population | Professional contacts on the 12 team rosters frozen before assignment |
| Unit of assignment | Whole team, six assigned early and six delayed |
| Strategies | Offer the early package under the trial protocol, or keep usual access until day 31 |
| Outcome | At least one nonclinical information request verified in days 1–30; duplicate requests count once |
| Summary | Difference in contact-weighted risks, early minus delayed, in percentage points |

Fix time zero at assignment, before access, attendance, or reminders. Freeze eligibility before then. Count contacts regardless of whether they open the packet. The causal target is the average difference between each rostered contact's potential outcome under its team's early policy and under its delayed policy, assuming well-defined policy versions and no spillovers between teams. Interactions inside a team can be part of a team policy. If teams share materials across assignment boundaries, revisit the stated policies rather than quietly dropping contaminated contacts.

Random assignment provides a basis for causal comparison; it does not reveal both outcomes for any contact. Here the two realized arms are equal in size and the team sizes vary. The reported difference of pooled contact proportions describes those arms. It is not the unweighted difference of team percentages. For a fixed roster of N contacts and known 1/2 marginal assignment probabilities, an inverse-probability estimator of the roster-level policy effect divides the difference of doubled arm outcome totals by N. With N=200 and 100 contacts in each realized arm, this equals the reported difference. Those formulas need not agree in another allocation.

The outcome is an information request. It is not learning, adoption, clinical value, or an outcome for a patient. A document-open rate, calculated only for people who received the packet, is a different quantity again.

**Stop rule:** If you cannot distinguish what was assigned from what was subsequently delivered, write the assignment contrast first. Leave the mechanism blank.
