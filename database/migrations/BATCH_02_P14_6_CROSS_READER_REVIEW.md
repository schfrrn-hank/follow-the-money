# Batch 2 — P-14.6 Cross-Reader Consistency Review / Blind Comparison

```
STATUS: FAIL — MATERIAL READER DIVERGENCE
```

**Date:** 2026-08-28
**Scope:** `F-01` only, using the already governed Batch-2 evidence and artefacts
**Compared artefacts:** `database/staging/batch_02_br_f01.yaml` and `database/staging/batch_02_adjudicated.yaml`
**Governed sequence:** blind conclusion recorded first; comparison opened only afterwards
**Batch state:** staged / not promoted; G3 not run

## 1. BR-2-F01 independent conclusion as it stood

This section records BR-2-F01 without applying, importing or retrofitting the later Product HQ adjudication.

BR-2-F01 reconstructed one Vehicle Object: the specifically named Luxembourg UCITS sub-fund, with the sub-fund itself as the Vehicle Entity. It did not use Goldman Sachs generally or portfolio issuers as the Object boundary.

Its sequential qualification conclusion was B2.1 `met`, B2.2 `met`, B2.3 `met`, B2.4 `met`, and therefore `qualification: qualifies`. The independent reader treated the labelled-bond portion of the investment policy as a bounded P-14 designated allocation. Its reasoning was that the sub-fund portfolio supplied an identifiable capital base; the prospectus supplied an express policy restriction to eligible labelled green, social and sustainability bonds whose proceeds support projects or activities aligned with specified biodiversity-related SDGs; and that policy traced the bounded labelled-bond portion to the qualifying uses. It found no narrower sleeve, facility, mandate, legal counterparty or capital pool. The allocation amount and minimum portfolio share remained unestablished, and the allocation was expressly not extended to all fund assets, AUM, coupons, issuer revenues or the unlabelled-bond portion.

For B2.4, BR-2-F01 concluded that the sub-fund receives investor subscriptions and organises the qualifying designated-allocation path by selecting and holding eligible labelled bonds under its policy.

BR-2-F01 encoded four economically material Legs: realised investor capital into the fund; realised fund deployment into eligible corporate bonds; realised issuer credit service into the fund; and realised investor value return through fund distribution/redemption mechanics. It classified the mixed portfolio deployment `unclear` for Nature Relationship and the other three Legs `none`. It did not establish a Nature-linked payment at the fund boundary. It treated issuer credit service as ordinary earned support and investor return as supported by general pooled vehicle economics, not by a specific Nature engine. It recorded launch, capital, deployment and investor return as realised, while payments remained unresolved. It preserved unresolved investor identities, subscription totals, allocation magnitude, portfolio-wide Nature classification, transaction-level debt-service receipts, and specific payment-to-return attribution.

Its G1 result was 0 violations of implemented validation rules for 1 Object, 1 Entity, 4 Legs and 19 evidence pointers.

## 2. Governed clean-integrated F-01 conclusion

The clean-integrated record reconstructs one Vehicle Object at the same economic boundary: the Goldman Sachs Biodiversity Bond sub-fund/fund, with the fund Entity used as Vehicle Entity and operating Entity.

Under Product HQ ruling B2-A1 it records B2.1 `met`, B2.2 `met`, B2.3 `unresolved`, B2.4 `unresolved`, and therefore `qualification: unresolved`. It does not record a designated allocation. Its basis is that the mixed labelled/use-of-proceeds and unlabelled/issuer-revenue-screen portfolio evidence does not establish all P-14 allocation antecedents at the fund boundary; without a qualifying B2.3 path, strict P-16 B2.4 remains unresolved.

The integrated record encodes one realised investor-capital Leg into the fund, with `nature_relationship: unclear`, market return expectation and unknown Payer state. It does not encode separate portfolio deployment, issuer debt-service support or investor-return Legs, does not encode an economic-support or investor-return block, and does not carry an Object-level lifecycle block. Its qualifying-payment state remains unresolved. The whole integrated Batch-2 file passed G1 with 0 violations of implemented validation rules.

## 3. Structured difference classification

| # | Comparison area | Finding | Class |
|---:|---|---|:---:|
| 1 | Object identity / boundary | Both reconstruct one named Goldman Sachs Biodiversity Bond sub-fund Vehicle and exclude the manager generally and portfolio issuers. UID and naming granularity do not change the boundary. | **A** |
| 2 | relevant Entity identity | Both identify the fund/sub-fund as the Vehicle Entity. BR leaves `operating_entity` null; integration repeats the fund Entity as operating Entity. No different economic actor or relationship results. | **B** |
| 3 | B2.3 | BR records `met` through the labelled-bond allocation; integration records `unresolved` under B2-A1 because the policy evidence is insufficient to establish all P-14 antecedents. | **C** |
| 4 | B2.4 | BR records `met` because the fund receives subscriptions and organises the labelled-bond path; integration records `unresolved` because no qualifying B2.3 path is established and strict P-16 cannot be satisfied derivatively. | **C** |
| 5 | designated-allocation reasoning | BR creates a bounded parent-vehicle allocation with no amount/minimum share and explicit attribution prohibitions. Integration creates no allocation. This is the same already-adjudicated policy-versus-P-14-antecedent interpretation issue, not a new representation problem. | **C** |
| 6 | Nature qualification / Nature Relationship | BR derives `qualifies`; integration derives `unresolved`. On the shared investor-capital relationship BR uses `none`, while integration uses `unclear`; that Leg-level distinction follows different evidence sufficiency judgments and is independent of Object qualification. Neither reader creates a Nature-payment existence claim at the fund boundary. | **C** |
| 7a | economically material Legs — shared capital inflow | Both encode realised investor capital into the fund with market return expectation. | **A** |
| 7b | capital-in representation | `fund_equity` versus `[equity]`, Entity naming and investor-class wording do not change the economic relationship. | **B** |
| 7c | economically material Legs — deployment, support and return | BR encodes bond deployment, issuer credit service and investor return; integration omits all three even though its own B2.2 basis says bond investments are established. This changes how much of the fund's economic structure is reconstructable and is not merely richer wording. The omission is an encoding/completeness error candidate requiring governed correction, not automatic adoption of BR's exact values. | **F** |
| 8 | lifecycle states | Both make the observed capital relationship realised. BR additionally resolves launch, deployment and investor return as realised and payments as unresolved; integration has no Object lifecycle block and no relationships on which to carry most of those states. The material part is consequential to the missing relationships in 7b. | **F** |
| 9a | evidence assignment — granularity | Both rely on issuer prospectus/launch material for identity, policy and capital mechanics. BR additionally assigns more granular KID, factsheet and press pointers. Greater pointer richness alone has no economic significance. | **B** |
| 9b | evidence assignment — qualification | The same governed policy evidence supports opposing B2.3/B2.4 readings. | **C** |
| 9c | evidence assignment — omitted relationships | Integration assigns no evidence to deployment, support or return because it omits those relationships; this is consequential to 7c rather than an independent preference for BR detail. | **F** |
| 10 | unresolved states | Both preserve absence of a Nature-linked payment/specific Nature-engine return link and do not attribute full AUM to Nature. BR nevertheless resolves allocation qualification and more lifecycle/economic states; integration preserves B2.3/B2.4 and qualification as unresolved. | **C** |
| 11 | material relationship in only one encoding | BR alone contains fund-to-issuer capital deployment, issuer-to-fund credit service, and fund-to-investor return. These are ordinary fund economics, not new Nature-payment claims, but their collective absence prevents materially the same complete economic structure from being read from the integrated record. | **F** |

## 4. Material convergence / divergence assessment

The readers converge exactly or semantically on the Object boundary, the relevant fund Entity, the existence and realisation of investor capital, the mixed labelled/unlabelled portfolio, the absence of an established Nature-linked payment at the fund boundary, the ordinary credit-service character of portfolio economics, the lack of a specific Nature-engine-to-investor-return link, and the need not to attribute total fund assets to Nature.

They diverge materially in two ways:

1. **Qualification interpretation:** B2.3/B2.4 and the designated allocation differ. This is a Class C evidence-interpretation difference within frozen V1. It reproduces the already known FR/SR issue decided by B2-A1; it does not reopen B2-A1 and does not reveal a new operational ambiguity or representation failure.
2. **Economic reconstruction coverage:** only BR represents deployment, ordinary portfolio support and investor return as Legs. Because these are the principal outward, support and return relationships of the Vehicle, the two records do not expose materially the same economic structure. This is classified F as an integrated/FR encoding error candidate. The blind result does not authorise copying BR fields: exact relationship identities, states and evidence must pass governed corrective review.

Answer to the central reproducibility question: **No.** Two independent governed readers reached the same economic boundary and several important negative/uncertainty conclusions, but did not reconstruct materially the same qualification state or the same leg-level economic structure.

Under QA Protocol §5, the material BR divergence on mandatory judgement areas triggers full Batch-2 re-review before G3. The finding is about reproducibility under the frozen method; agreement on other records may not be presumed from F-01.

## 5. Error / ambiguity / representation assessment

- **Reader / encoding error:** indicated for the integrated omission of the evidenced fund deployment, ordinary support and investor-return relationships; exact corrective encoding remains to be governed.
- **Evidence interpretation:** indicated for P-14/B2.3, strict P-16/B2.4, the derived qualification verdict and the shared capital-in Leg's `none` versus `unclear` Nature Relationship.
- **Operational ambiguity:** none newly demonstrated. The allocation disagreement is resolvable under existing frozen rules and has already been resolved for the governed record by B2-A1.
- **Possible empirical V1 representation failure:** none. Both readings represent their chosen conclusions within the frozen schema.

## 6. Effect on Batch-2 staging

Batch-2 staging requires corrective review before G3, specifically:

- record: `F-01#fund`;
- fields/relationships: `legs` for fund-to-bond-issuer deployment, issuer-to-fund credit service and fund-to-investor return; corresponding lifecycle, economic-support and investor-return representation where supported;
- reason: the integrated record currently exposes investor capital entering the Vehicle but not the evidenced deployment, ordinary support or return side of that Vehicle's economic model.

No correction is applied in this review. The needed additions and classifications require evidentiary and coding judgment and therefore are not purely mechanical corrections already entailed by B2-A1. The governed integrated encoding remains untouched.

The existing validator state therefore remains: **0 violations of implemented validation rules** on the staged Batch-2 file at K-3/G1. No post-correction validator run exists because no correction was authorised or applied. The validator result does not cure the P-14.6 finding.

## 7. Recommendation

**Corrective adjudication required.** Do not proceed to G3 yet. Perform the QA §5 full Batch-2 re-review triggered by the material blind divergence, and govern the exact F-01 economic-relationship correction without changing the accepted B2-A1 conclusion. Product HQ escalation is not required for a new V1 operational or representation issue on the evidence reviewed here.

No G3 review or promotion was performed.
