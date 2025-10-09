from flask import Blueprint, render_template

dashboard_bp = Blueprint('dashboard', __name__, url_prefix='/admin')

# Admin Dashboard Home
@dashboard_bp.route('/dashboard')
def dashboard():
    return render_template('dashboard/dashboard.html')

# All Doctors
@dashboard_bp.route('/doctors')
def all_doctors():
    return render_template('dashboard/all_doctors.html')

# All Patients
@dashboard_bp.route('/patients')
def all_patients():
    return render_template('dashboard/all_patients.html')

# Appointments
@dashboard_bp.route('/appointments')
def all_appointments():
    return render_template('dashboard/all_appointment.html')

# Invoices
@dashboard_bp.route('/invoices')
def all_invoices():
    return render_template('dashboard/all_invoice.html')

# Messages
@dashboard_bp.route('/messages')
def all_messages():
    return render_template('dashboard/all_messages.html')
# Questions
@dashboard_bp.route('/questions')
def all_questions():
    return render_template('dashboard/all_questions.html')

# Notes
@dashboard_bp.route('/notes')
def all_notes():
    return render_template('dashboard/all_notes.html')

# Reports
@dashboard_bp.route('/reports')
def all_reports():
    return render_template('dashboard/all_reports.html')

# Tasks
@dashboard_bp.route('/tasks')
def all_tasks():
    return render_template('dashboard/all_task.html')

# Payments
@dashboard_bp.route('/payments')
def all_payments():
    return render_template('dashboard/all_payments.html')

# Health Tracker
@dashboard_bp.route('/health-tracker')
def health_tracker():
    return render_template('dashboard/all_health_tracker.html')

# Dictations
@dashboard_bp.route('/dictations')
def dictations():
    return render_template('dashboard/all_dictations.html')
