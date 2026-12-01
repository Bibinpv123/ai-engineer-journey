# week03/seed.py
from sqlmodel import Session
from week03.db import engine, init_db
from week03.models import Customer, Product, Ticket

init_db()
with Session(engine) as s:
    acme, globex = Customer(name="Acme", plan="premium"), Customer(name="Globex")
    db_prod, api_prod = Product(name="Cloud DB"), Product(name="API Gateway")
    s.add_all([acme, globex, db_prod, api_prod]); s.commit()
    s.add_all([
        Ticket(title="DB slow at night", customer_id=acme.id, product_id=db_prod.id, priority="high"),
        Ticket(title="401 from gateway", customer_id=globex.id, product_id=api_prod.id),
        Ticket(title="Billing question", customer_id=acme.id, status="closed"),
    ]); s.commit()
print("seeded")

# run:  uv run python -m week03.seed
# then: docker exec -it pg psql -U postgres -d support
