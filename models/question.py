from datetime import datetime
from backend.extensions import db

class Question(db.Model):
    __tablename__ = 'questions'

    id = db.Column(db.Integer, primary_key=True)
    category = db.Column(db.String(100), nullable=False)   # e.g. "Health"
    text = db.Column(db.String(255), nullable=False)       # Question ka text
    type = db.Column(db.String(50), nullable=False)        # "mcq" ya "conditional"

    # MCQ ke liye
    option1 = db.Column(db.String(100), nullable=True)
    option2 = db.Column(db.String(100), nullable=True)

    # Conditional ke liye
    sub_question1 = db.Column(db.String(255), nullable=True)
    sub_question2 = db.Column(db.String(255), nullable=True)

    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<Question {self.id}: {self.text} ({self.type})>"

    def to_dict(self):
        return {
            "id": self.id,
            "category": self.category,
            "text": self.text,
            "type": self.type,
            "option1": self.option1,
            "option2": self.option2,
            "sub_question1": self.sub_question1,
            "sub_question2": self.sub_question2,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }
