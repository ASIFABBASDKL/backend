from backend.extensions import db
from backend.models import Task, Doctor, Patient
from backend.app_factory import create_app
from datetime import datetime, timedelta
import random

app = create_app()

with app.app_context():
    def seed_tasks():
        try:
            doctors = Doctor.query.all()
            patients = Patient.query.all()

            if not doctors or not patients:
                print("❌ Please seed doctors and patients first!")
                return

            # ✅ Correct enum values from backend/utils/enum.py
            priorities = ["low", "medium", "high"]
            categories = ["patient care", "admin", "follow up", "regular"]

            tasks = []
            for i in range(15):  # 15 dummy tasks
                doctor = random.choice(doctors)
                patient = random.choice(patients)

                due_date = datetime.utcnow().date() + timedelta(days=random.randint(1, 15))
                due_time = (datetime.utcnow() + timedelta(minutes=random.randint(30, 300))).time()

                task = Task(
                    doctor_id=doctor.id,
                    patient_id=patient.id,
                    task_title=f"Task {i+1} for {patient.user.name}",
                    task_priority=random.choice(priorities),
                    task_category=random.choice(categories),
                    task_due_date=due_date,
                    task_due_time=due_time,
                    task_description=f"Dummy task {i+1} for patient {patient.user.name}, assigned by Dr. {doctor.user.name}.",
                    created_at=datetime.utcnow()
                )
                db.session.add(task)
                tasks.append(task)

            db.session.commit()
            print(f"✅ Seeded {len(tasks)} tasks successfully!")

        except Exception as e:
            db.session.rollback()
            print(f"❌ Error seeding tasks: {e}")

    seed_tasks()
