# Potential User Survey — Results

## Method

| | |
| --- | --- |
| Date | 30 November 2026 |
| Channel | WhatsApp, the form as an image ([survey-form-tr.png](survey-form-tr.png), in Turkish) |
| Respondents | 5 people who travel, from my personal network (convenience sample) |
| Format | 10 closed questions (yes/no or multiple choice), one-line answers |
| Anonymity | Respondents are listed as P1–P5; names are not stored in the repository |

The survey was designed in Milestone 1 ([#2](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/2)), but responses were only collected at the end of Milestone 2. This short version therefore **validates** requirements that were already implemented, rather than eliciting them.

## Questions (English translation)

| # | Question | Options | Related requirement |
| --- | --- | --- | --- |
| Q1 | Do you travel at least once a year? | Yes / No | Target users |
| Q2 | Are you interested in handmade local products where you travel? | Yes / No | Target users |
| Q3 | Have you had difficulty finding authentic crafts? | Yes / No | Problem |
| Q4 | How do you find them today? | A) Internet/blogs B) Social media C) Locals/guides D) I don't look | Problem |
| Q5 | Would seeing crafts on a map be useful? | Yes / No | FR-10 |
| Q6 | Would you like to read about materials and how it is made? | Yes / No | FR-06, FR-07 |
| Q7 | Is browsing without an account important to you? | Yes / No | FR-01 |
| Q8 | Would you add a craft you know? | Yes / No | FR-04 |
| Q9 | Would you like to see ratings and reviews? | Yes / No | Deferred feature |
| Q10 | Which device would you use most? | A) Phone B) Computer | NFR-01 |

## Raw responses (anonymised)

| | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Q9 | Q10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P1 | Yes | No | No | D | No | No | Yes | No | Yes | Computer |
| P2 | Yes | Yes | No | D | Yes | Yes | Yes | No | Yes | Phone |
| P3 | Yes | No | Yes | A | Yes | Yes | Yes | Yes | Yes | Phone |
| P4 | Yes | No | Yes | D | No | No | Yes | No | No | Phone |
| P5 | Yes | Yes | No | B | Yes | Yes | Yes | No | Yes | Phone |

## Summary

| Question | Result |
| --- | --- |
| Q1 Travel at least once a year | 5/5 yes |
| Q2 Interested in local handmade products | 2/5 yes |
| Q3 Difficulty finding authentic crafts | 2/5 yes |
| Q4 How they find crafts | 3 don't look, 1 internet/blogs, 1 social media |
| Q5 Map is useful | 3/5 yes (2/2 of the interested respondents) |
| Q6 Materials and production details | 3/5 yes (2/2 of the interested respondents) |
| Q7 Browse without an account | **5/5 yes** |
| Q8 Would contribute a craft | 1/5 yes |
| Q9 Ratings and reviews | **4/5 yes** |
| Q10 Device | 4 phone, 1 computer |

## Findings

The results are consistent with the requirements and the MVP report; they do not change the scope.

1. **Browsing without an account (FR-01):** 5/5 yes.
2. **Map and production details (FR-10, FR-06, FR-07):** 3/5 yes overall, and 2/2 among the respondents interested in local crafts, who are the target users described in the README.
3. **Ratings and reviews:** 4/5 yes. This supports the plan in the report to add them in the final milestone.
4. **Device (NFR-01):** 4/5 would use a phone, which supports the mobile requirement and the planned mobile acceptance test.
5. **Contributing (FR-04):** 1/5 would add a craft, so most users are expected to browse; this fits the moderated category catalogue (FR-08) and the curated demo data.

## Limitations

- Very small sample (5) from my own network, so the results are indicative, not representative.
- Responses were collected after implementation, so the survey can confirm or challenge requirements but did not shape the MVP.
- Closed questions only; no free-text feedback. Short follow-up interviews with the two craft-interested respondents are planned for the final milestone.
