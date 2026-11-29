# Feature Idea 1: Customer Health Monitor

## Problem and user
Support leads often discover unhappy customers only after repeated tickets or cancellations. A support manager needs an early warning view across conversations.

## Who pays and why
A SaaS business owner or Head of Customer Support would pay because preventing avoidable churn can protect recurring revenue and reduce manual review time.

## User flow
1. The manager opens **Customer Health** from the main navigation.
2. The system groups recent chat sessions and approved Gmail threads by customer identity.
3. It calculates explainable signals such as repeated unresolved questions, negative sentiment, handoff frequency and long response gaps.
4. The manager opens a customer profile and reviews the source conversations behind each signal.
5. The manager assigns a follow-up task or marks the risk as reviewed.
6. The manager records the outcome so the team can measure whether the intervention helped.

## Screens and navigation
Add a **Customer Health** dashboard and a customer detail drawer with Risk Signals, Conversation Timeline and Follow-up tabs. Link from the main dashboard and from chat/handoff records.

## Database changes
Add `customer_profiles(id, business_id, external_customer_key, display_name, email_hash, created_at)`, `customer_health_snapshots(id, business_id, customer_profile_id, score, risk_level, signals_json, calculated_at)`, and `customer_followups(id, business_id, customer_profile_id, owner_user_id, due_at, status, outcome_note)`. Link conversations to a profile through `chat_customer_links(chat_session_id, customer_profile_id)`.

## Connection to existing features
Read chat sessions, handoffs, Gmail thread metadata and model traces through existing APIs. Use a dedicated prompt for signal explanation, not for making unsupported claims about a customer's intent.

## Measurement
Track precision of high-risk alerts, percentage of alerts reviewed, follow-up completion and churn/retention outcomes where the business supplies that data.

**Done when:** a manager can inspect why a customer was flagged and create a follow-up, and a reviewed test set achieves a measured alert precision target agreed with pilot users.

## Risks
Incorrect identity matching can combine two customers; sentiment can be misread; sensitive personal data must be minimized. Always show evidence and allow a human to dismiss a signal.

## Estimate
Approximately 24–32 engineering hours for a first usable version.
