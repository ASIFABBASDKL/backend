from backend.extensions import db
from backend.models import Report, Doctor, Patient
from backend.app_factory import create_app
from datetime import datetime, timedelta
import random

app = create_app()

with app.app_context():
    def seed_reports():
        try:
            doctors = Doctor.query.all()
            patients = Patient.query.all()

            if not doctors or not patients:
                print("❌ Please seed doctors and patients first!")
                return

            # Dummy report data
            report_types = ["Blood Test", "X-Ray", "MRI", "CT Scan", "Ultrasound", "ECG"]
            file_urls = [
                "https://dummy-reports.com/report1.pdf",
                "https://dummy-reports.com/report2.pdf",
                "https://dummy-reports.com/report3.pdf",
                "https://dummy-reports.com/report4.pdf",
            ]

            reports = []
            for i in range(10):  # 👈 10 dummy reports
                doctor = random.choice(doctors)
                patient = random.choice(patients)
                report_type = random.choice(report_types)

                report = Report(
                    doctor_id=doctor.id,
                    patient_id=patient.id,
                    report_name=f"{report_type} Report {i+1}",
                    report_type=report_type,
                    report_date=(datetime.utcnow() - timedelta(days=random.randint(0, 30))).strftime("%Y-%m-%d"),
                    report_time=(datetime.utcnow() - timedelta(minutes=random.randint(0, 120))).strftime("%H:%M"),
                    file_url=random.choice(file_urls),
                    created_at=datetime.utcnow()
                )
                db.session.add(report)
                reports.append(report)

            db.session.commit()
            print(f"✅ Seeded {len(reports)} reports successfully!")

        except Exception as e:
            db.session.rollback()
            print(f"❌ Error seeding reports: {e}")

    seed_reports()
