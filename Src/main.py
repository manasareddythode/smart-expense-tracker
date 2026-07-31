import uuid
from typing import Dict, List, Optional
from fastapi import FastAPI, HTTPException, Query, status
from models import Expense, ExpenseCreate, ExpenseSummary

app = FastAPI(title="Smart Expense Tracker API")

# In-memory database storing expenses by ID
expenses_db: Dict[str, Expense] = {}

@app.post("/expenses", response_model=Expense, status_code=status.HTTP_201_CREATED, tags=["Expenses"])
def create_expense(expense_in: ExpenseCreate):
    """Add a new expense."""
    expense_id = str(uuid.uuid4())
    expense = Expense(id=expense_id, **expense_in.model_dump())
    expenses_db[expense_id] = expense
    return expense

@app.get("/expenses", response_model=List[Expense], tags=["Expenses"])
def get_expenses(category: Optional[str] = Query(None, description="Filter expenses by category")):
    """Get all expenses, optionally filtered by category (case-insensitive)."""
    if category:
        category_lower = category.lower()
        return [
            expense for expense in expenses_db.values()
            if expense.category.lower() == category_lower
        ]
    return list(expenses_db.values())

@app.get("/expenses/summary", response_model=ExpenseSummary, tags=["Expenses"])
def get_expense_summary():
    """Get total amount spent, total count, and breakdown grouped by category."""
    total_amount = sum(e.amount for e in expenses_db.values())
    total_count = len(expenses_db)
    by_category: Dict[str, float] = {}

    for expense in expenses_db.values():
        cat = expense.category.title()
        by_category[cat] = round(by_category.get(cat, 0.0) + expense.amount, 2)

    return ExpenseSummary(
        total_amount=round(total_amount, 2),
        total_count=total_count,
        by_category=by_category
    )

@app.delete("/expenses/{expense_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Expenses"])
def delete_expense(expense_id: str):
    """Delete an expense by ID."""
    if expense_id not in expenses_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expense not found")
    del expenses_db[expense_id]
    return None