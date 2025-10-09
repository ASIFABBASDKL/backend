from backend.extensions import db
from backend.models.question import Question
from backend.app_factory import create_app
from datetime import datetime

app = create_app()

with app.app_context():
    def seed_questions():
        try:
            questions = [
                # ✅ MCQ Question
                Question(
                    category="Health",
                    text="Do you smoke?",
                    type="mcq",
                    option1="Yes",
                    option2="No",
                    created_at=datetime.utcnow(),
                    updated_at=datetime.utcnow()
                ),
                # ✅ Conditional Question
                Question(
                    category="Health",
                    text="Do you have diabetes?",
                    type="conditional",
                    sub_question1="Since how many years?",
                    sub_question2="Are you taking medicines?",
                    created_at=datetime.utcnow(),
                    updated_at=datetime.utcnow()
                ),
                # ✅ Another MCQ
                Question(
                    category="Diet",
                    text="Do you drink coffee daily?",
                    type="mcq",
                    option1="Yes",
                    option2="No",
                    created_at=datetime.utcnow(),
                    updated_at=datetime.utcnow()
                ),
                # ✅ Another Conditional
                Question(
                    category="Lifestyle",
                    text="Do you exercise regularly?",
                    type="conditional",
                    sub_question1="How many days per week?",
                    sub_question2="What type of exercise?",
                    created_at=datetime.utcnow(),
                    updated_at=datetime.utcnow()
                )
            ]

            for q in questions:
                db.session.add(q)

            db.session.commit()
            print(f"✅ Seeded {len(questions)} questions successfully!")

        except Exception as e:
            db.session.rollback()
            print(f"❌ Error seeding questions: {e}")

    seed_questions()
