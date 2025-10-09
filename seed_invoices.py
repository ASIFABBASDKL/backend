from backend.extensions import db
from backend.models import Invoice, Payment
from backend.app_factory import create_app
from datetime import datetime, timedelta
import random

app = create_app()

with app.app_context():
    def seed_invoices():
        try:
            payments = Payment.query.all()
            if not payments:
                print("❌ Please seed payments first!")
                return

            status_choices = ["pending", "paid", "overdue"]  # ✅ enum values manually

            invoices = []
            for i, payment in enumerate(payments, start=1):
                invoice_number = f"INV-{i:03d}"
                invoice = Invoice(
                    doctor_id=payment.doctor_id,
                    patient_id=payment.patient_id,
                    payment_id=payment.id,
                    invoice_number=invoice_number,
                    amount_due=payment.amount,
                    due_date=(datetime.utcnow() + timedelta(days=random.randint(5, 20))).date(),
                    payment_status=random.choice(status_choices)  # ✅ fix here
                )
                db.session.add(invoice)
                invoices.append(invoice)

            db.session.commit()
            print(f"✅ Seeded {len(invoices)} invoices successfully!")

        except Exception as e:
            db.session.rollback()
            print(f"❌ Error seeding invoices: {e}")

    seed_invoices()
