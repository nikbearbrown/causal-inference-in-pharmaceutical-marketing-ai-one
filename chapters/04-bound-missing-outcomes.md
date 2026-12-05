# 4. Bound the missing outcomes

The follow-up audit finds five early and ten delayed contacts for whom the outcome could not be recovered. The 34 and 27 confirmed requests are real within the fictional experiment. But an unresolved record is not a confirmed nonrequest. Distinguish outcome ascertainment from assignment: a randomized design does not make missing outcomes ignorable.

| Arm | Assigned | Requests | Confirmed nonrequests | Unknown |
| --- | ---: | ---: | ---: | ---: |
| Early | 100 | 34 | 61 | 5 |
| Delayed | 100 | 27 | 63 | 10 |

Complete cases give 34/95 versus 27/90: +5.79 percentage points. Coding every unknown as a nonrequest gives +7 points. Neither answers whether the positive sign survives all admissible completions. Let a be early requests among the unknown and b delayed requests among the unknown. For these observed arms, the all-assigned difference in percentage points is 7 + a − b, with a from 0 to 5 and b from 0 to 10.

- Minimum: a=0 and b=10 gives −3 points.
- Maximum: a=5 and b=0 gives +12 points.
- Tie: b − a=7. Reversal: b − a is at least 8. For example, if two early unknowns were requests, nine delayed unknowns would tie and ten would reverse.

These are limits on the **realized assigned-arm contrast** under binary outcomes and the recorded counts. They are not a confidence interval, an interval for the causal effect in a population, or a substitute for cluster-aware analysis. They do not solve spillover or isolate the packet. Randomization uncertainty is a separate question requiring the assignment design and the team outcome records. Missing at random is an additional assumption, not a reward for having assigned teams by lottery.

## Write the decision in the right order

“More early contacts had confirmed requests. Unresolved outcomes can reverse the all-assigned comparison. The rollout changed the packet and the reminder together, so we cannot defend a positive bundle contrast under unrestricted missingness or attribute any change to the packet alone.”

Ask for outcome recovery according to a protocol that does not privilege one arm. Register how uncertain cases will be adjudicated. If a narrower missingness scenario is defensible, show its consequences beside the unrestricted range, name the evidence, and state how it could fail. The no-claim rule here is simple: when a policy recommendation requires a positive sign and admissible records allow a nonpositive result, do not make that recommendation from these data.
