from backend.extensions import db
from backend.models import User, Doctor, Patient
from backend.app_factory import create_app
from datetime import datetime
from werkzeug.security import generate_password_hash

app = create_app()

with app.app_context():
    def seed_patients():
        try:
            doctors = Doctor.query.all()
            if not doctors:
                print("❌ No doctors found. Run doctor seeder first.")
                return

            dummy_patients = [
                {"name": "Ahmed Raza", "email": "ahmed.raza@example.com"},
                {"name": "Fatima Noor", "email": "fatima.noor@example.com"},
                {"name": "Bilal Khan", "email": "bilal.khan@example.com"},
                {"name": "Ayesha Malik", "email": "ayesha.malik@example.com"},
                {"name": "Usman Ali", "email": "usman.ali@example.com"},
                {"name": "Sana Ahmed", "email": "sana.ahmed@example.com"},
                {"name": "Hamza Tariq", "email": "hamza.tariq@example.com"},
                {"name": "Zara Iqbal", "email": "zara.iqbal@example.com"},
                {"name": "Kashif Hussain", "email": "kashif.hussain@example.com"},
                {"name": "Laiba Aslam", "email": "laiba.aslam@example.com"},
            ]

            patients = []
            for i, pdata in enumerate(dummy_patients):
                # Create user for patient
                user = User(
                    name=pdata["name"],
                    email=pdata["email"],
                    role="PATIENT",
                    email_confirmed=True,
                    password=generate_password_hash("patient123")
                )
                db.session.add(user)
                db.session.flush()

                # Create patient profile
                patient = Patient(
                    user_id=user.id,
                    address="Dummy Address",
                    contact="0300123456",
                    date_of_birth=datetime(1995, 1, (i % 28) + 1)
                )
                db.session.add(patient)
                db.session.flush()

                # Assign doctor (round-robin style)
                assigned_doctor = doctors[i % len(doctors)]
                assigned_doctor.patients.append(patient)

                patients.append(patient)

            db.session.commit()
            print(f"✅ Seeded {len(patients)} patients successfully!")

        except Exception as e:
            db.session.rollback()
            print(f"❌ Error seeding patients: {e}")

    seed_patients()
