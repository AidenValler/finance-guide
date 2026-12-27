from fastapi import FastAPI
from pydantic import BaseModel
from database import get_connected

app = FastAPI()

class needs(BaseModel):
    name : str
    price : int
    month : int
    year : int

class wants(BaseModel):
    name : str
    price : int
    month : int
    year : int
    why : str

class Total_Budget(BaseModel):
    year : int
    month : int
    income : int
    wants_limit : int

@app.post("/transection/needs")
def need(needs:needs):
    conn = get_connected()
    try:
        conn.execute("INSERT INTO needs_transection (name,price,month,year) VALUES(?,?,?,?)",
           (needs.name,needs.price,needs.month,needs.year)
        )
        conn.commit()
        return {"Message":"Needs Saved"}

    finally:
        conn.close()

@app.post("/transection/wants")
def want(wants:wants):
    conn = get_connected()
    try:
        conn.execute("INSERT INTO wants_transection (name,price,month,year,why) VALUES(?,?,?,?,?)",
           (wants.name,wants.price,wants.month,wants.year,wants.why)
        )
        conn.commit()
        return {"Message":"Wants Saved"}

    finally:
        conn.close()

@app.post("/budget")
def budget(budget:Total_Budget):
    conn = get_connected()
    try:
        conn.execute("""
            INSERT INTO monthly_budget (year,month,income,wants_limit)
            VALUES(?,?,?,?)
            ON CONFLICT(year, month) DO UPDATE SET
            income = excluded.income,
            wants_limit = excluded.wants_limit
        """,
        (budget.year,budget.month,budget.income,budget.wants_limit))
        conn.commit()
        return {"Message":"Budget Saved"}

    finally:
        conn.close()

@app.get("/transections/{month}/{year}")
def history(month : int,year : int):
    conn = get_connected()

    try:
        needs = conn.execute(
            "SELECT * FROM needs_transection WHERE month = ? AND year = ?",
            (month,year)
        ).fetchall()

        wants = conn.execute(
            "SELECT * FROM wants_transection WHERE month = ? AND year = ?",
            (month,year)
        ).fetchall()

        return {"needs" : [dict(row)for row in needs],
                "wants" : [dict(row) for row in wants]
                }
    finally:
        conn.close()

@app.get("/dashbord/{month}/{year}")
def calculations(month:int , year:int):
    conn = get_connected()

    try:
        budgets = conn.execute(
            "SELECT * FROM monthly_budget WHERE month = ? AND year = ?",
            (month,year)
        ).fetchone()

        if budgets is None:
            return{"message":"Set your budget first"}

        income = budgets["income"]
        wants_limit = budgets["wants_limit"]

        need_amount = conn.execute("""SELECT SUM(price) FROM needs_transection
        WHERE month = ? AND year = ?""",
        (month,year)).fetchone()[0]

        want_amount = conn.execute("""SELECT SUM(price) FROM wants_transection
        WHERE month = ? AND year = ?""",
        (month,year)).fetchone()[0]

        need_amount = need_amount or 0
        want_amount = want_amount or 0

        total_spend = need_amount + want_amount
        balance = income - total_spend
        wants_remaining = wants_limit - want_amount

        return{"Your Budget":income,
               "Total_Spend":total_spend,
               "Remaining":balance,
               "wants_remaining":wants_remaining}
    finally:
        conn.close()