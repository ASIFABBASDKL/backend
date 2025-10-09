from flask import Blueprint, request, jsonify
from backend.extensions import db
from backend.models import CallRecord, User
from datetime import datetime

call_bp = Blueprint('call', __name__, url_prefix='/api/calls')

@call_bp.route('/store', methods=['POST'])
def store_call_record():
    try:
        data = request.get_json()

        # ✅ Required fields
        caller_id = data.get('caller_id')
        receiver_id = data.get('receiver_id')
        call_status = data.get('call_status')
        call_type = data.get('call_type')

        if caller_id is None or receiver_id is None or not call_status or not call_type:
            return jsonify({'success': False, 'message': 'Missing required fields'}), 400

        # ✅ Optional fields
        start_time = data.get('start_time', datetime.utcnow())
        end_time = data.get('end_time')
        duration = data.get('duration')
        transcription = data.get('transcription')

        # ✅ Create new CallRecord
        new_record = CallRecord(
            caller_id=caller_id,
            receiver_id=receiver_id,
            call_status=call_status,
            call_type=call_type,
            start_time=datetime.fromisoformat(start_time) if isinstance(start_time, str) else start_time,
            end_time=datetime.fromisoformat(end_time) if end_time and isinstance(end_time, str) else None,
            duration=duration,
            transcription=transcription
        )

        db.session.add(new_record)
        db.session.commit()

        return jsonify({
            'success': True,
            'message': 'Call record stored successfully',
            'data': new_record.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500

@call_bp.route('/get_all_users_for_call', methods=['GET'])
def get_all_users_for_call():
    try:
        users = User.query.all()

        result = []
        for user in users:
            avatar = None
            if user.role.lower() == 'doctor' and user.doctor:
                avatar = getattr(user.doctor, 'image_path', None)
            elif user.role.lower() == 'patient' and user.patient:
                avatar = getattr(user.patient, 'image_path', None)

            result.append({
                'user_id': user.id,
                'name': user.name,
                'role': user.role,
                'phone_number': user.phone_number,
                'avatar': avatar or '',
                'is_online': False
            })

        return jsonify({
            'success': True,
            'users': result
        }), 200

    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500
@call_bp.route('/get_call_history/<int:user_id>', methods=['GET'])
def get_call_history(user_id):
    try:
        user = User.query.get(user_id)
        if not user:
            return jsonify({'success': False, 'message': 'User not found'}), 404

        # ✅ Fetch all call records where this user is caller or receiver
        call_records = CallRecord.query.filter(
            (CallRecord.caller_id == user_id) | (CallRecord.receiver_id == user_id)
        ).order_by(CallRecord.timestamp.desc()).all()

        conversations = {}  # key = other_user_id, value = list of calls

        for record in call_records:
            # Identify the other participant
            other_user_id = record.receiver_id if record.caller_id == user_id else record.caller_id

            if other_user_id not in conversations:
                conversations[other_user_id] = []

            conversations[other_user_id].append(record)

        formatted_conversations = []

        for other_user_id, records in conversations.items():
            other_user = User.query.get(other_user_id)
            if not other_user:
                continue

            # ✅ Get image based on role
            image_path = ''
            if other_user.role.lower() == 'doctor' and other_user.doctor:
                image_path = other_user.doctor.image_path or ''
            elif other_user.role.lower() == 'patient' and other_user.patient:
                image_path = other_user.patient.image_path or ''

            # ✅ Sort records by timestamp (descending)
            sorted_records = sorted(records, key=lambda r: r.timestamp, reverse=True)

            # ✅ Get last call details
            last_call = sorted_records[0] if sorted_records else None

            # ✅ Format call history
            formatted_call_history = []
            for r in sorted_records:
                formatted_call_history.append({
                    'call_id': r.id,
                    'caller_id': r.caller_id,
                    'receiver_id': r.receiver_id,
                    'call_status': r.call_status,
                    'call_type': r.call_type,
                    'duration': r.duration,
                    'transcription': r.transcription,
                    'timestamp': r.timestamp.strftime('%Y-%m-%d %I:%M %p')
                })

            formatted_conversations.append({
                'user_id': other_user.id,
                'name': other_user.name,
                'role': other_user.role,
                'phone_number': other_user.phone_number,
                'avatar': image_path,
                'is_online': False,
                'last_call_status': last_call.call_status if last_call else '',
                'last_call_timestamp': last_call.timestamp.strftime('%B %d, %I:%M %p') if last_call else '',
                'call_history': formatted_call_history
            })

        return jsonify({
            'success': True,
            'calls_with_history': formatted_conversations
        }), 200

    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
    