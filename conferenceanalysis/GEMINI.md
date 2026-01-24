---
title: GEMINI Lead Scan Rules and Reporting Guide
description: Guidelines for processing lead scan data and creating executive-ready analysis reports.
tags: [lead processing, data cleaning, executive report, segmentation, conference insights]
---

# GEMINI Lead Scan Rules and Reporting Guide

## 🧹 Data Processing Rules

When processing and cleaning up lead scan data, follow these steps:

1. **Consolidate & Deduplicate**  
   Merge all files into a single dataset using `Email` as the unique identifier.

2. **Conflict Resolution**  
   If a lead appears multiple times, use the contact details (`Name`, `Company`, `Phone`) from the *most recent* `Timestamp`.

3. **Aggregation**  
   - Combine all distinct `Session ID` values into a single semicolon-separated list.  
   - Append all `Notes` together.  
   - Retain the *highest* `Lead Score` recorded for that person.

4. **Validation**  
   - Filter out any rows where `Email` is missing or does not contain an `@` symbol and a domain extension.  
   - Report how many bad records were dropped.

5. **Scoring & Segmentation**  
   Create a new column named `Priority_Segment` based on the final `Lead Score`:

   | Segment | Lead Score Criteria |
   |--------|---------------------|
   | Hot    | Score > 75          |
   | Warm   | Score 40–75         |
   | Cold   | Score < 40          |

---

## 📊 Analysis Report Structure

When creating an analysis report, ensure it is professional and executive-ready. Include the following sections:

1. **Executive Summary**  
   High-level overview of the results.

2. **Methodology**  
   Brief explanation of the cleaning and scoring logic.

3. **Audience Insights**  
   - Summary of audience data findings.  
   - List the **Top 5 Companies**, **Top Countries**, and **Top Job Titles** to identify who is attending.

4. **Conference Insights**  
   - Summary of conference engagement.  
   - Highlight the **Most Attended Sessions** per session type and the **Popular Session Topics**.

5. **Strategic Recommendations**  
   Actionable advice for the sales team based on insights (e.g., specific companies to target).

6. **Marketing Recommendations**  
   Actionable advice for the marketing team based on insights (e.g., specific job roles or topics to target).

---

