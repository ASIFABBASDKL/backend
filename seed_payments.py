from backend.extensions import db
from backend.models import Payment, Doctor, Patient, Report
from backend.app_factory import create_app
from datetime import datetime, timedelta
import random

app = create_app()

with app.app_context():
    def seed_payments():
        try:
            doctors = Doctor.query.all()
            patients = Patient.query.all()
            reports = Report.query.all()

            if not doctors or not patients:
                print("❌ Please seed doctors and patients first!")
                return

            payment_methods = ["Cash", "Card", "Online"]
            payment_statuses = ["Paid", "Unpaid"]

            payments = []
            for i in range(15):  # 👈 15 dummy payments
                doctor = random.choice(doctors)
                patient = random.choice(patients)
                report = random.choice(reports) if reports else None

                amount = random.randint(500, 5000)

                payment = Payment(
                    doctor_id=doctor.id,
                    patient_id=patient.id,
                    report_id=report.id if report else None,
                    amount=amount,
                    status=random.choice(payment_statuses),
                    method=random.choice(payment_methods),
                    created_at=datetime.utcnow() - timedelta(days=random.randint(0, 30))
                )
                db.session.add(payment)
                payments.append(payment)

            db.session.commit()
            print(f"✅ Seeded {len(payments)} payments successfully!")

        except Exception as e:
            db.session.rollback()
            print(f"❌ Error seeding payments: {e}")

    seed_payments()
