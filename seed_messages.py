from backend.extensions import db
from backend.models import Message, User, Doctor, Patient
from backend.app_factory import create_app
from datetime import datetime, timedelta
import random

app = create_app()

with app.app_context():
    def seed_messages():
        try:
            doctors = Doctor.query.all()
            patients = Patient.query.all()

            if not doctors or not patients:
                print("❌ Please seed doctors and patients first!")
                return

            messages = []
            for i in range(20):  # 👈 20 dummy messages
                doctor = random.choice(doctors)
                patient = random.choice(patients)

                # Doctor user
                doctor_user = doctor.user
                # Patient user
                patient_user = patient.user

                # Random decide sender and receiver
                if random.choice([True, False]):
                    sender, receiver = doctor_user, patient_user
                else:
                    sender, receiver = patient_user, doctor_user

                msg = Message(
                    conversation_id=1,  # 👈 Dummy conversation (ensure conversation exists)
                    sender_id=sender.id,
                    receiver_id=receiver.id,
                    encrypted_message=f"Dummy message {i+1} from {sender.name} to {receiver.name}",
                    message_type="text",
                    timestamp=datetime.utcnow() - timedelta(minutes=random.randint(1, 500)),
                    is_read=random.choice([True, False]),
                    read_at=datetime.utcnow() if random.choice([True, False]) else None
                )

                db.session.add(msg)
                messages.append(msg)

            db.session.commit()
            print(f"✅ Seeded {len(messages)} messages between doctors and patients successfully!")

        except Exception as e:
            db.session.rollback()
            print(f"❌ Error seeding messages: {e}")

    seed_messages()
