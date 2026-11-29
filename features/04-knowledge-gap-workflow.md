# Feature Idea 4: Knowledge Gap Workflow

## Problem and user
Repeated unanswered questions reveal missing or unclear help content, but support teams often fail to turn those questions into documentation improvements.

## Who pays and why
Knowledge managers and customer-support leads would pay because closing recurring knowledge gaps can reduce repeat tickets and improve answer accuracy.

## User flow
1. The system detects unanswered or low-confidence questions from Ask & Teach and Eval Lab.
2. Similar questions are grouped into a proposed knowledge gap.
3. A knowledge manager opens the gap and reviews example questions, failed citations and affected customer conversations.
4. The manager chooses to create an instruction, update a skill or draft a help-center article.
5. A human edits and approves the proposed content.
6. The content is published or added to the Knowledge Brain, then related evaluation cases are rerun.

## Screens and navigation
Add a **Knowledge Gaps** queue under Knowledge, with Gap Detail, Draft Editor and Impact tabs. Link each gap to the relevant chat messages, eval cases and source pages.

## Database changes
Add `knowledge_gaps(id, business_id, normalized_question, category, occurrence_count, confidence, status, first_seen_at, last_seen_at)`, `knowledge_gap_examples(id, business_id, knowledge_gap_id, chat_message_id NULL, eval_case_id NULL)`, and `knowledge_gap_actions(id, business_id, knowledge_gap_id, action_type, target_id NULL, draft_content, status, approved_by NULL, created_at)`.

## Connection to existing features
Consume low-confidence retrieval results, unanswered chat outcomes, human corrections and Eval Lab failures. Approved changes create normal instruction/skill versions or new knowledge sources; existing approval rules remain in force.

## Measurement
Track time from gap detection to resolution, repeat-question rate, and benchmark accuracy before and after the approved update.

**Done when:** a manager can take one repeated unanswered question from detection through human-approved knowledge update and see its evaluation impact.

## Risks
Incorrect clustering can combine unrelated questions; generated drafts may invent facts. Require source evidence, human approval and regression tests before activation.

## Estimate
Approximately 26–34 engineering hours for a first usable version.
