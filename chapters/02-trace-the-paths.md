# 2. Trace the paths into the comparison

Before the randomized rollout, teams had distributed an older packet whenever capacity allowed. Well-staffed teams served more contacts already looking for training. A pooled comparison of contacts offered the packet versus those not offered it answers a descriptive question. The rows do not tell you how the same people would have fared under the other policy.

## The pooled effect has the wrong audience mix

| Pre-offer demand | Offered: requests / total | Not offered: requests / total |
| --- | ---: | ---: |
| High | 32 / 80 | 10 / 20 |
| Low | 2 / 20 | 16 / 80 |
| Pooled | 34 / 100 | 26 / 100 |

The crude contrast is +8 points. Within high demand it is 40% versus 50%, or −10 points. Within low demand it is 10% versus 20%, also −10 points. Giving each stratum weight one-half yields 25% versus 35%. Nothing about that arithmetic identifies an effect if staffing or unrecorded interest still predicts both offer and outcome within strata. Standardization specifies whose rates are averaged; it does not certify exchangeability.

```text
Pre-offer demand -> Offer -> Request
Pre-offer demand ----------> Request
Unrecorded need  -> Offer
Unrecorded need  ----------> Request
```

## A control can manufacture a path

In the later experiment, even in a simplified world where opening the materials has no effect on requests, openings can be caused by assignment and by unrecorded need:

```text
Random assignment -> Opened <- Unrecorded need -> Request
```

The arrows meet at **Opened**, a collider. In the full randomized roster the path through Opened is blocked. Among openers only, delayed contacts may be unusually motivated because they found a preview on their own. The assigned arms can become associated with need in that selected group. If opening does affect requests, holding it fixed can also block part of the policy pathway; conditioning on opening still does not estimate the total assigned effect.

To defend baseline adjustment, specify when the variable was recorded, why it belongs in the graph, and where each strategy has support. Check the balance you can see. Mark the causes you cannot measure. A regression on more columns is not an argument about which paths are open.
