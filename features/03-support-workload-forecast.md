# Feature Idea 3: Support Workload Forecast

## Problem and user
Support managers cannot easily predict busy periods or decide when to add staff. Historical ticket counts alone do not explain which topics are likely to create work.

## Who pays and why
A support operations manager or business owner would pay to plan staffing, prioritize documentation fixes and reduce long response queues.

## User flow
1. The manager opens **Workload Forecast** from Analytics.
2. The system aggregates chat volume, handoffs, unresolved cases and topic categories by day and hour.
3. It identifies recurring demand patterns and projects a short forecast with uncertainty ranges.
4. The manager filters by topic, role or channel.
5. The system highlights topics with rising volume and links them to Knowledge Brain sources.
6. The manager exports the forecast or creates a documentation improvement task.

## Screens and navigation
Add a Workload Forecast dashboard with Volume, Handoff Forecast and Topic Trends tabs under Analytics. Link topic rows to Knowledge Brain and handoff queues.

## Database changes
Add `support_activity_facts(id, business_id, event_date, hour_bucket, channel, topic_key, message_count, handoff_count, unresolved_count)`, `workload_forecasts(id, business_id, generated_at, horizon_days, model_version, forecast_json, evaluation_metrics)`, and `forecast_feedback(id, business_id, workload_forecast_id, actual_value, manager_note, recorded_at)`.

## Connection to existing features
Aggregate metadata from chat sessions, messages and handoff cases. Do not send full customer message bodies to forecasting unless explicitly required. Use Eval Lab to compare forecast methods against held-out historical periods.

## Measurement
Report forecast error by horizon, topic and volume range; compare predicted handoffs with actual handoffs.

**Done when:** a manager can view a dated forecast with uncertainty and later compare it with actual workload.

## Risks
Small datasets and sudden product launches can make forecasts misleading. Display uncertainty, data coverage and a clear warning when history is insufficient.

## Estimate
Approximately 30–40 engineering hours for a first usable version.
