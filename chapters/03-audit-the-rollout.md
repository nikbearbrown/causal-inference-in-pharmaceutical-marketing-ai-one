# 3. Audit what the rollout assigned

A schedule marked “early” is not necessarily as good as random. If a manager puts the busiest teams first, an early-versus-late contrast can inherit a demand difference. The fictional trial avoids that problem by drawing six of twelve teams after freezing the roster. This is a study design, not a property of the word *rollout*.

## The audit reveals a second treatment

The delivery log shows early teams got a new packet **and a reminder call**. Delayed teams received usual access without that call. Two possible mechanisms give the same observed contrast: the packet does all the work and reminders add nothing, or the call does all the work and the packet adds nothing. The trial did not randomize a packet-only arm. Even with perfect follow-up and balance, the assigned policies differ in both components.

For a follow-up, consider a team-level factorial experiment: packet format and reminder are independently assigned where operationally possible. Plan enough clusters for the main contrasts and do not assume the components have no interaction. Alternatively, use a packet-only comparison with the same reminder policy in both arms. Neither design can be retroactively created from the first trial by controlling for who took the call.

## A design review is more than a balance table

1. Preserve assignment records, team eligibility, time zero and protocol versions.
2. Compare pretreatment request rates and roster counts. An imbalance can occur by chance; balance on these variables does not establish absence of contamination or complete follow-up.
3. Record cross-team access and other changes in the outcome pipeline. A request recoded as a delivery event is a changed outcome, not a treatment success.
4. Analyze uncertainty at the assignment unit. Twelve teams are not 200 independent assignments. With complete outcomes, a randomization test of a sharp null can enumerate the 924 equally likely six-of-twelve allocations, recomputing the prespecified statistic each time. Do not plug unobserved outcomes in as zeros. A sharp-null test does not supply a general effect interval.

An observational fallback might compare trends against not-yet-exposed teams, but it requires a defense of untreated parallel trends for the relevant cohorts and windows, plus no anticipation or spillover. A flat pre-period is a diagnostic, not proof. When adoption times differ, avoid using already-treated groups as untreated controls without an explicit method and estimand. If those assumptions fail, report a descriptive result or change the design.
