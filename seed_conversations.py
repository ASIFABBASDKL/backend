from backend.extensions import db
from backend.models import Conversation, Doctor, Patient
from backend.app_factory import create_app
from datetime import datetime
import random

app = create_app()

with app.app_context():
    def seed_conversations():
        try:
            doctors = Doctor.query.all()
            patients = Patient.query.all()

            if not doctors or not patients:
                print("❌ Please seed doctors and patients first!")
                return

            conversations = []
            for i in range(10):  # 👈 10 dummy conversations
                doctor = random.choice(doctors)
                patient = random.choice(patients)

                conversation = Conversation(
                    participant1_id=doctor.user.id,
                    participant2_id=patient.user.id,
                    chat_secret="dummy_secret_key",
                    created_at=datetime.utcnow()
                )
                db.session.add(conversation)
                conversations.append(conversation)

            db.session.commit()
            print(f"✅ Seeded {len(conversations)} conversations successfully!")

        except Exception as e:
            db.session.rollback()
            print(f"❌ Error seeding conversations: {e}")

    seed_conversations()
