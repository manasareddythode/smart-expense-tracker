from typing import Dict
from pydantic import BaseModel, Field

class ExpenseCreate(BaseModel):
    title: str = Field(..., description="Title of the expense")
    amount: float = Field(..., gt=0, description="Amount must be greater than 0")
    category: str = Field(..., description="Category of the expense")

class Expense(BaseModel):
    id: str
    title: str
    amount: float
    category: str

class ExpenseSummary(BaseModel):
    total_amount: float
    total_count: int
    by_category: Dict[str, float]