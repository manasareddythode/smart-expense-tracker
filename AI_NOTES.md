# AI Collaboration Notes

## Overview
This project was developed through a collaborative approach using AI assistance (ChatGPT / Claude) as a technical co-pilot. I provided system requirements, structure constraints, and acceptance criteria while leveraging AI to generate code templates, refine edge-case validations, and craft unit tests.

---

## 1. AI-Generated Code vs. Developer-Directed Logic

* **AI-Generated Components:**
  * Initial FastAPI app structure and routing declarations (`src/main.py`).
  * Base Pydantic models for request/response serialization (`src/models.py`).
  * Pytest test suite boilerplate and API client setup (`tests/test_main.py`).

* **Developer-Directed Logic & Refinements:**
  * **Input Validation Rules:** Instructed AI to enforce `gt=0` constraints on amount fields to reject zero or negative transaction values at the schema validation layer.
  * **Case-Insensitive Filtering:** Refactored GET `/expenses` endpoint logic to ensure category filtering is case-insensitive (e.g., matching `food` with `Food`).
  * **Category Aggregation Summary:** Designed the schema for `/expenses/summary` to return overall totals alongside a breakdown dictionary grouped by category name.

---

## 2. Validation, Testing, and Changes Made

* **Floating-Point Precision Fix:**
  * *Issue:* Floating-point addition produced long decimal artifacts during summary calculation (e.g., `15.0 + 35.0` resulting in numbers like `50.00000000000001`).
  * *Fix:* Added explicit rounding using `round(amount, 2)` across all summary operations to guarantee proper currency formatting in response JSON payloads.
* **Category Name Normalization:**
  * *Issue:* Expenses submitted under `food` vs `Food` were aggregated as separate categories in summary counts.
  * *Fix:* Enforced title-case formatting (`expense.category.title()`) when storing and aggregating category summaries.
* **HTTP Status Code Alignment:**
  * *Issue:* AI initially produced DELETE endpoints that returned HTTP 200 with a response body.
  * *Fix:* Updated the delete endpoint to return standard HTTP 204 (No Content) to follow REST best practices.

---

## 3. AI Suggestions Rejected & Reasons

1. **SQLAlchemy ORM & Database Integration:**
   * *AI Suggestion:* Recommended adding SQLite with SQLAlchemy ORM for data persistence.
   * *Decision:* **Rejected.** The project guidelines specified no database was required. Keeping data in-memory (`dict[str, Expense]`) ensures quick execution and lightweight evaluation for automated test runners.
2. **JWT Authentication & Middleware:**
   * *AI Suggestion:* Suggested adding JWT user authentication middleware.
   * *Decision:* **Rejected.** Out of scope for core requirements and would introduce unnecessary setup friction for reviewer automated testing.