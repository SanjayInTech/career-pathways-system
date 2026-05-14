from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models import SystemAccount, CorporatePartner, Candidate, JobOpening, JobSubmission
from app_factory import db
from functools import wraps

manager = Blueprint('manager', __name__)

def staff_only(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.access_level != 'admin':
            flash('Unauthorized access.', 'error')
            return redirect(url_for('gate.entry'))
        return f(*args, **kwargs)
    return decorated_function

@manager.route('/mgmt/console')
@login_required
@staff_only
def console():
    metrics = {
        'total_candidates': Candidate.query.count(),
        'total_partners': CorporatePartner.query.count(),
        'total_openings': JobOpening.query.count(),
        'total_submissions': JobSubmission.query.count()
    }
    awaiting_partners = CorporatePartner.query.filter_by(verification_status='Pending').all()
    awaiting_openings = JobOpening.query.filter_by(current_state='Pending').all()
    return render_template('manager/console.html', metrics=metrics, awaiting_partners=awaiting_partners, awaiting_openings=awaiting_openings)

@manager.route('/mgmt/audits/partners')
@login_required
@staff_only
def partner_list():
    query = request.args.get('query', '')
    if query:
        partners = CorporatePartner.query.filter(CorporatePartner.organization_name.like(f'%{query}%')).all()
    else:
        partners = CorporatePartner.query.all()
    return render_template('manager/partners.html', partners=partners, query=query)

@manager.route('/mgmt/audits/candidates')
@login_required
@staff_only
def candidate_list():
    query = request.args.get('query', '')
    if query:
        candidates = Candidate.query.filter(Candidate.full_name.like(f'%{query}%') | Candidate.id.like(f'%{query}%')).all()
    else:
        candidates = Candidate.query.all()
    return render_template('manager/candidates.html', candidates=candidates, query=query)

@manager.route('/mgmt/partner/<int:p_id>/update/<string:task>')
@login_required
@staff_only
def partner_action(p_id, task):
    partner = CorporatePartner.query.get_or_404(p_id)
    if task == 'verify':
        partner.verification_status = 'Approved'
        flash('Entity verified.', 'success')
    elif task == 'dismiss':
        partner.verification_status = 'Rejected'
        flash('Entity dismissed.', 'warning')
    elif task == 'suspend':
        partner.verification_status = 'Blacklisted'
        partner.account.is_enabled = False
        flash('Entity suspended.', 'error')
    elif task == 'restore':
        partner.verification_status = 'Approved'
        partner.account.is_enabled = True
        flash('Entity restored.', 'success')
    db.session.commit()
    return redirect(request.referrer or url_for('manager.console'))

@manager.route('/mgmt/candidate/<int:c_id>/update/<string:task>')
@login_required
@staff_only
def candidate_action(c_id, task):
    candidate = Candidate.query.get_or_404(c_id)
    if task == 'suspend':
        candidate.account_status = 'Blacklisted'
        candidate.account.is_enabled = False
        flash('Profile suspended.', 'error')
    elif task == 'restore':
        candidate.account_status = 'Active'
        candidate.account.is_enabled = True
        flash('Profile restored.', 'success')
    db.session.commit()
    return redirect(request.referrer or url_for('manager.console'))

@manager.route('/mgmt/opening/<int:o_id>/update/<string:task>')
@login_required
@staff_only
def opening_action(o_id, task):
    opening = JobOpening.query.get_or_404(o_id)
    if task == 'authorize':
        opening.current_state = 'Approved'
        flash('Opening authorized.', 'success')
    elif task == 'decline':
        opening.current_state = 'Rejected'
        flash('Opening declined.', 'warning')
    db.session.commit()
    return redirect(request.referrer or url_for('manager.console'))

@manager.route('/mgmt/archival')
@login_required
@staff_only
def records():
    openings = JobOpening.query.all()
    return render_template('manager/records.html', openings=openings)
