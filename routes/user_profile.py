from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models import Candidate, JobOpening, JobSubmission
from app_factory import db
from functools import wraps
import os

user_profile = Blueprint('user_profile', __name__)

def candidates_only(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.access_level != 'student':
            flash('Access for candidates only.', 'error')
            return redirect(url_for('gate.entry'))
        return f(*args, **kwargs)
    return decorated_function

@user_profile.route('/profile/hub')
@login_required
@candidates_only
def hub():
    opportunities = JobOpening.query.filter_by(current_state='Approved').all()
    logged_ids = [sub.opening_id for sub in current_user.candidate_info.submissions]
    return render_template('user_profile/hub.html', opportunities=opportunities, logged_ids=logged_ids)

@user_profile.route('/profile/apply/<int:o_id>')
@login_required
@candidates_only
def submit_interest(o_id):
    opening = JobOpening.query.get_or_404(o_id)
    if opening.current_state != 'Approved':
        flash('Opening inactive.', 'error')
        return redirect(url_for('user_profile.hub'))
    
    # Duplicate check
    prior = JobSubmission.query.filter_by(candidate_id=current_user.candidate_info.id, opening_id=o_id).first()
    if prior:
        flash('Already submitted.', 'warning')
        return redirect(url_for('user_profile.hub'))
    
    submission = JobSubmission(candidate_id=current_user.candidate_info.id, opening_id=o_id)
    db.session.add(submission)
    db.session.commit()
    flash('Application sent!', 'success')
    return redirect(url_for('user_profile.hub'))

@user_profile.route('/profile/activity')
@login_required
@candidates_only
def activity_log():
    submissions = current_user.candidate_info.submissions
    return render_template('user_profile/log.html', submissions=submissions)

@user_profile.route('/profile/settings', methods=['GET', 'POST'])
@login_required
@candidates_only
def settings():
    candidate = current_user.candidate_info
    if request.method == 'POST':
        candidate.full_name = request.form.get('full_name')
        candidate.phone_number = request.form.get('phone')
        
        file = request.files.get('cv_doc')
        if file and file.filename:
            storage = 'static/docs'
            if not os.path.exists(storage):
                os.makedirs(storage)
            
            f_name = f"cv_{candidate.id}_{file.filename}"
            full_path = os.path.join(storage, f_name)
            file.save(full_path)
            candidate.cv_file = full_path
            
        db.session.commit()
        flash('Updates saved.', 'success')
        return redirect(url_for('user_profile.settings'))
    
    return render_template('user_profile/settings.html', candidate=candidate)
