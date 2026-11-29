# Roadmap: Planned Product Extensions

These four ideas are **not part of the six required capstone features and must not distract from completing them**. The order below is a proposed future build order.

| Order | Idea | Why this order | Dependency |
|---|---|---|---|
| 1 | [Knowledge Gap Workflow](features/04-knowledge-gap-workflow.md) | Directly improves the core knowledge quality loop and reuses existing chat/evaluation evidence. | Requires Knowledge Brain, Ask & Teach and Eval Lab. |
| 2 | [Customer Health Monitor](features/01-customer-health-monitor.md) | Turns support conversations and handoffs into a useful retention workflow. | Requires chat, Gmail metadata and handoff records. |
| 3 | [Multilingual Support Quality](features/02-multilingual-support-quality.md) | Expands the addressable customer base, but needs language-specific evaluation coverage. | Requires Knowledge Brain, role prompts and Eval Lab. |
| 4 | [Support Workload Forecast](features/03-support-workload-forecast.md) | Needs sufficient historical usage data to make forecasts useful and trustworthy. | Requires accumulated chat, handoff and topic activity data. |

## Dependency notes

- The Knowledge Gap Workflow should be built first because it closes the feedback loop between unanswered questions, human approval and regression evaluation.
- Customer Health Monitor and Multilingual Support Quality can be developed independently after the core product is stable.
- Workload Forecast should come later because useful forecasting depends on enough real business activity history.
