# paper 04 review: using survival models to estimate user engagement in online experiments

q1. what are the main analytical questions answered in this paper? do you think these are well-formulated analytical questions? explain your reasoning

the paper addresses two main research questions [1]:
- rq1: how can we estimate the long-term impact of a new feature on user engagement (specifically, time-to-inactivity or long-term retention) without having to wait for the long-term outcome to be observed at the end of an a/b test?
- rq2: how can time-to-event metrics (developed using survival models) be validated in a practical setting to ensure they are trustworthy for decision-making in online experiments?
- rq3: does the proposed survival-based time-to-inactivity metric perform better than existing naive retention metrics in terms of directionality and statistical sensitivity?

- are these well-formulated? yes, these are highly well-formulated analytical questions because they directly address a widespread, practical bottleneck in the tech industry: balancing the need for rapid iteration (fast a/b testing) with the necessity of optimizing for long-term user satisfaction rather than myopic, short-term gains. the questions progress logically from proposing a theoretical model (survival analysis), to establishing a framework for validation (crucial for real-world application), and finally to empirically testing its effectiveness against the status


q2. how the authors design and perform the regression or survival analysis?   
the authors designed their survival analysis by casting user churn as a "time-to-event" problem:
- they utilize the cox proportional hazards model to estimate the time it takes for a user to become completely inactive for a full week
- to estimate this long-term outcome, they rely on a concept called "surrogacy". they combine short-term behavioral metrics (like media consumption during the first two weeks of an experiment) and user characteristics to act as proxies (surrogates) to predict the expected survival time
- the survival model is trained on historical data ($d_h$) where the true long-term outcomes are already known
- once trained, the model is applied to experimental a/b testing data ($d_e$) to predict the survival estimates, which are then used to calculate the average treatment effect (ate) between the control and treatment groups

**validation framework (more detail):**
- the authors propose a three-stage validation framework to ensure the survival-based metric is trustworthy for real-world decision-making:
  - stage 1 (historical validation): train the cox model on historical data where both short-term surrogates and long-term outcomes are known. evaluate discrimination (c-index) and calibration (calibration plots)
  - stage 2 (synthetic validation): simulate a/b tests using the trained model to verify that the survival-based ate can correctly detect known treatment effects. they test both positive and negative control scenarios
  - stage 3 (online validation): apply the model to real a/b tests and compare survival-based ate against naive retention metrics (7-day retention) in terms of directionality (does the sign match?) and statistical power (can it detect true effects with smaller sample sizes?)
- this validation approach is critical because it addresses the fundamental challenge: we cannot wait months to observe true long-term outcomes in a/b tests, so we must validate that surrogate-based predictions are reliable proxies


q3. what are the two most critical limitations of the study around the design of the regression or survival analysis?

- type-1 error rate estimation: the authors acknowledge that using surrogate-based metrics typically underestimates the variance of the true target metric, which inflates the type-1 error rate (false positives). critically, they note that because survival analysis lacks a standard parametrization for residual variance, calculating and mitigating this impact on type-1 error rates is non-trivial and remains an unsolved future problem for their specific design

- reliance on historical surrogacy: the entire model relies on the "surrogacy assumption"—the idea that the treatment (the new feature) affects the long-term outcome only through the short-term surrogate metrics used in the model. the authors admit that this assumption is notoriously difficult to directly test or definitively prove in practice. if the treatment influences user churn through a mechanism not captured by the short-term metrics, the model's estimations will be biased

note: i highlighted on each part of my previous review in paper 04 here: `docs/03-part1-paper-review/04-using-survival-models-to-estimate-user-engagement-in-online-experiments.pdf`