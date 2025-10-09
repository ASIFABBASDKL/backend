from backend.extensions import db
from backend.models import Note, Doctor, Patient
from backend.app_factory import create_app
from datetime import datetime, timedelta
import random

app = create_app()

with app.app_context():
    def seed_notes():
        try:
            doctors = Doctor.query.all()
            patients = Patient.query.all()

            if not doctors or not patients:
                print("❌ Please seed doctors and patients first!")
                return

            notes = []
            for i in range(15):  # 👈 15 dummy notes
                doctor = random.choice(doctors)
                patient = random.choice(patients)

                note = Note(
                    notes_title=f"Note {i+1} for {patient.user.name}",
                    notes_description=f"This is a dummy note {i+1} created by Dr. {doctor.user.name} for patient {patient.user.name}.",
                    date=datetime.utcnow() - timedelta(days=random.randint(0, 30)),
                    doctor_id=doctor.id,
                    patient_id=patient.id
                )
                db.session.add(note)
                notes.append(note)

            db.session.commit()
            print(f"✅ Seeded {len(notes)} notes successfully!")

        except Exception as e:
            db.session.rollback()
            print(f"❌ Error seeding notes: {e}")

    seed_notes()
