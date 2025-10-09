from backend.extensions import db
from backend.models import User, Doctor
from datetime import datetime
from backend.app_factory import create_app
from werkzeug.security import generate_password_hash

app = create_app()

with app.app_context():
    def seed_users_and_doctors():
        try:
            # ✅ Check or Create User 1
            user1 = User.query.filter_by(email="dr.ali@example.com").first()
            if user1:
                user1.name = "Dr. Ali Khan"
                user1.phone_number = "03001234567"
                user1.role = "DOCTOR"
                user1.email_confirmed = True
                user1.password = generate_password_hash("password123")  # 🔒 update hash
            else:
                user1 = User(
                    name="Dr. Ali Khan",
                    email="dr.ali@example.com",
                    phone_number="03001234567",
                    role="DOCTOR",
                    email_confirmed=True,
                    password=generate_password_hash("password123")
                )
                db.session.add(user1)

            # ✅ Check or Create User 2
            user2 = User.query.filter_by(email="dr.sara@example.com").first()
            if user2:
                user2.name = "Dr. Sara Ahmed"
                user2.phone_number = "03007654321"
                user2.role = "DOCTOR"
                user2.email_confirmed = True
                user2.password = generate_password_hash("password123")
            else:
                user2 = User(
                    name="Dr. Sara Ahmed",
                    email="dr.sara@example.com",
                    phone_number="03007654321",
                    role="DOCTOR",
                    email_confirmed=True,
                    password=generate_password_hash("password123")
                )
                db.session.add(user2)

            db.session.commit()

            # ✅ Check or Create Doctors
            doctor1 = Doctor.query.filter_by(user_id=user1.id).first()
            if doctor1:
                doctor1.specialization = "Cardiologist"
                doctor1.qualification = "MBBS, FCPS"
                doctor1.years_of_experience = "10"
                doctor1.practice_name = "Heart Care Clinic"
                doctor1.initial_consultation_fee = 2000
            else:
                doctor1 = Doctor(
                    user_id=user1.id,
                    specialization="Cardiologist",
                    qualification="MBBS, FCPS",
                    years_of_experience="10",
                    practice_name="Heart Care Clinic",
                    initial_consultation_fee=2000,
                    created_at=datetime.utcnow()
                )
                db.session.add(doctor1)

            doctor2 = Doctor.query.filter_by(user_id=user2.id).first()
            if doctor2:
                doctor2.specialization = "Dermatologist"
                doctor2.qualification = "MBBS, MCPS"
                doctor2.years_of_experience = "7"
                doctor2.practice_name = "Skin Care Center"
                doctor2.initial_consultation_fee = 1500
            else:
                doctor2 = Doctor(
                    user_id=user2.id,
                    specialization="Dermatologist",
                    qualification="MBBS, MCPS",
                    years_of_experience="7",
                    practice_name="Skin Care Center",
                    initial_consultation_fee=1500,
                    created_at=datetime.utcnow()
                )
                db.session.add(doctor2)

            db.session.commit()

            print("✅ Users and Doctors seeded/updated successfully!")

        except Exception as e:
            db.session.rollback()
            print(f"❌ Error seeding data: {e}")

    # Run seeder
    seed_users_and_doctors()
