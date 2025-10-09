from flask import Blueprint, jsonify, request
from backend.extensions import db
from backend.models.question import Question

question_bp = Blueprint('question', __name__, url_prefix='/api')

# ✅ API to fetch all questions
@question_bp.route('/fetch_all_questions', methods=['GET'])
def fetch_all_questions():
    try:
        questions = Question.query.all()
        return jsonify({
            "success": True,
            "questions": [q.to_dict() for q in questions]
        }), 200
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500


# ✅ API to add a new question
@question_bp.route('/add_question', methods=['POST'])
def add_question():
    try:
        data = request.get_json()

        category = data.get("category")
        text = data.get("text")
        q_type = data.get("type")
        option1 = data.get("option1")
        option2 = data.get("option2")
        sub_question1 = data.get("sub_question1")
        sub_question2 = data.get("sub_question2")

        if not category or not text or not q_type:
            return jsonify({"success": False, "message": "Category, text, and type are required"}), 400

        new_question = Question(
            category=category,
            text=text,
            type=q_type,
            option1=option1 if q_type == "mcq" else None,
            option2=option2 if q_type == "mcq" else None,
            sub_question1=sub_question1 if q_type == "conditional" else None,
            sub_question2=sub_question2 if q_type == "conditional" else None
        )

        db.session.add(new_question)
        db.session.commit()

        return jsonify({
            "success": True,
            "message": "Question added successfully",
            "question": new_question.to_dict()
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "message": str(e)}), 500
# ✅ API to delete a question
@question_bp.route('/delete_question/<int:question_id>', methods=['DELETE'])
def delete_question(question_id):
    try:
        question = Question.query.get(question_id)
        if not question:
            return jsonify({"success": False, "message": "Question not found"}), 404

        db.session.delete(question)
        db.session.commit()

        return jsonify({"success": True, "message": "Question deleted successfully"}), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "message": str(e)}), 500
# ✅ API to fetch a single question by ID
@question_bp.route('/get_question/<int:id>', methods=['GET'])
def get_question(id):
    try:
        question = Question.query.get_or_404(id)
        return jsonify({"success": True, "question": question.to_dict()}), 200
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

# ✅ Get all unique categories
@question_bp.route('/categories', methods=['GET'])
def get_all_categories():
    try:
        # Distinct categories nikalna
        categories = db.session.query(Question.category).distinct().all()

        # Result ko simple list mein convert karna
        category_list = [c[0] for c in categories]

        return jsonify({
            "status": True,
            "message": "All categories fetched successfully",
            "categories": category_list
        }), 200
    except Exception as e:
        return jsonify({
            "status": False,
            "message": f"Error: {str(e)}"
        }), 500
        # ✅ API: Get questions by category (from JSON body)
@question_bp.route('/questions_by_category', methods=['POST'])
def get_questions_by_category():
    try:
        data = request.get_json()
        category = data.get("category")

        if not category:
            return jsonify({
                "status": False,
                "message": "Category is required"
            }), 400

        # Questions filter by category
        questions = Question.query.filter_by(category=category).all()

        if not questions:
            return jsonify({
                "status": False,
                "message": f"No questions found in category '{category}'"
            }), 404

        return jsonify({
            "status": True,
            "message": f"Questions fetched for category '{category}'",
            "questions": [q.to_dict() for q in questions]
        }), 200

    except Exception as e:
        return jsonify({
            "status": False,
            "message": f"Error: {str(e)}"
        }), 500
