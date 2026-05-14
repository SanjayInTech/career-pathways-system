from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models import CorporatePartner, JobOpening, JobSubmission, Candidate
from app_factory import db
from datetime import datetime
from functools import wraps

partner = Blueprint('partner', __name__)

def partner_only(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.access_level != 'company':
            flash('Restricted to corporate partners.', 'error')
            return redirect(url_for('gate.entry'))
        if current_user.partner_info.verification_status != 'Approved':
            flash('Pending verification.', 'warning')
            return redirect(url_for('gate.entry'))
        return f(*args, **kwargs)
    return decorated_function

@partner.route('/partner/workspace')
@login_required
@partner_only
def workspace():
    p_id = current_user.partner_info.id
    listings = JobOpening.query.filter_by(partner_id=p_id).all()
    return render_template('partner/workspace.html', listings=listings, partner=current_user.partner_info)

@partner.route('/partner/opening/post', methods=['GET', 'POST'])
@login_required
@partner_only
def post_opening():
    if request.method == 'POST':
        job_name = request.form.get('job_name')
        job_info = request.form.get('job_info')
        job_reqs = request.form.get('job_reqs')
        expiry_date = request.form.get('expiry')
        date_obj = datetime.strptime(expiry_date, '%Y-%m-%d')
        
        new_listing = JobOpening(
            partner_id=current_user.partner_info.id,
            title=job_name,
            details=job_info,
            preferences=job_reqs,
            closing_date=date_obj
        )
        db.session.add(new_listing)
        db.session.commit()
        flash('Listing posted. Awaiting moderation.', 'success')
        return redirect(url_for('partner.workspace'))
    
    return render_template('partner/post_opening.html')

@partner.route('/partner/opening/<int:o_id>/modify', methods=['GET', 'POST'])
@login_required
@partner_only
def modify_opening(o_id):
    opening = JobOpening.query.get_or_404(o_id)
    if opening.partner_id != current_user.partner_info.id:
        flash('Access violation.', 'error')
        return redirect(url_for('partner.workspace'))
    
    if request.method == 'POST':
        opening.title = request.form.get('job_name')
        opening.details = request.form.get('job_info')
        opening.preferences = request.form.get('job_reqs')
        expiry_date = request.form.get('expiry')
        opening.closing_date = datetime.strptime(expiry_date, '%Y-%m-%d')
        opening.current_state = 'Pending' 
        db.session.commit()
        flash('Listing updated and sent for re-moderation.', 'success')
        return redirect(url_for('partner.workspace'))
    
    return render_template('partner/modify_opening.html', opening=opening)

@partner.route('/partner/opening/<int:o_id>/withdraw')
@login_required
@partner_only
def withdraw_opening(o_id):
    opening = JobOpening.query.get_or_404(o_id)
    if opening.partner_id != current_user.partner_info.id:
        flash('Access violation.', 'error')
        return redirect(url_for('partner.workspace'))
    
    db.session.delete(opening)
    db.session.commit()
    flash('Listing removed.', 'success')
    return redirect(url_for('partner.workspace'))

@partner.route('/partner/opening/<int:o_id>/inbox')
@login_required
@partner_only
def view_inbox(o_id):
    opening = JobOpening.query.get_or_404(o_id)
    if opening.partner_id != current_user.partner_info.id:
        flash('Access violation.', 'error')
        return redirect(url_for('partner.workspace'))
    
    return render_template('partner/inbox.html', opening=opening)

@partner.route('/partner/submission/<int:s_id>/finalize/<string:state>')
@login_required
@partner_only
def finalize_submission(s_id, state):
    submission = JobSubmission.query.get_or_404(s_id)
    if submission.opening.partner_id != current_user.partner_info.id:
        flash('Access violation.', 'error')
        return redirect(url_for('partner.workspace'))
    
    if state in ['Shortlisted', 'Selected', 'Rejected']:
        submission.outcome = state
        db.session.commit()
        flash(f'Candidate status: {state}.', 'success')
    
    return redirect(url_for('partner.view_inbox', o_id=submission.opening_id))
