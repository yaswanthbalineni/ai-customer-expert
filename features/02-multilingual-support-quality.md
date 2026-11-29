# Feature Idea 2: Multilingual Support Quality

## Problem and user
Businesses serving customers in several languages may give inconsistent answers or lose meaning when translating technical instructions. Support managers need reliable multilingual responses.

## Who pays and why
International SaaS companies and support teams would pay to serve more markets without hiring a separate support team for every language.

## User flow
1. An administrator enables supported languages in Settings.
2. The customer sends a message in any enabled language.
3. The chat detects the language and retrieves source knowledge in the business's configured source language.
4. The assistant drafts a response in the customer's language while preserving product names, URLs and technical terms.
5. The response shows the original knowledge citations and a language-quality indicator.
6. A human can correct a translation and submit it as an approved language example.

## Screens and navigation
Add a **Languages** tab under Settings, language indicators in Ask & Teach Chat, and a Language Quality tab in Eval Lab.

## Database changes
Add `business_languages(id, business_id, language_code, is_enabled, fallback_language_code)`, `translation_examples(id, business_id, source_language, target_language, source_text, approved_translation, approved_by, created_at)`, and `language_eval_results(id, business_id, eval_result_id, language_code, fluency_score, meaning_preservation_score)`.

## Connection to existing features
Use the Knowledge Brain API for retrieval, the selected agent role for tone, and Eval Lab for language-specific test cases. Translation examples are business-scoped and approved by a human.

## Measurement
Measure answer correctness, meaning preservation, citation correctness and human correction rate separately for each language.

**Done when:** the same benchmark question can be answered in each enabled language without changing its factual meaning or losing citations, with scores reported per language.

## Risks
Low-resource languages may produce unreliable translations. Product terminology may be mistranslated. The UI must show when a language is not sufficiently tested and allow human review.

## Estimate
Approximately 28–36 engineering hours for a first usable version.
