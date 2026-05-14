from flask import Blueprint, render_template, redirect, url_for, flash, request
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user, login_required, current_user
from app_factory import db, login_manager
from models import SystemAccount, Candidate, CorporatePartner

gate = Blueprint('gate', __name__)

@login_manager.user_loader
def get_account(acc_id):
    return SystemAccount.query.get(int(acc_id))

@gate.route('/sign-in', methods=['GET', 'POST'])
def entry():
    if request.method == 'POST':
        user_name = request.form.get('id_name')
        pass_code = request.form.get('security_code')
        
        acc = SystemAccount.query.filter_by(username=user_name).first()
        if acc and check_password_hash(acc.secret_key, pass_code):
            if not acc.is_enabled:
                flash('Account restricted.', 'error')
                return redirect(url_for('gate.entry'))
            
            if acc.access_level == 'company':
                if acc.partner_info.verification_status == 'Pending':
                    flash('Verification in progress.', 'warning')
                    return redirect(url_for('gate.entry'))
                if acc.partner_info.verification_status == 'Rejected':
                    flash('Access denied.', 'error')
                    return redirect(url_for('gate.entry'))

            login_user(acc)
            if acc.access_level == 'admin':
                return redirect(url_for('manager.console'))
            elif acc.access_level == 'company':
                return redirect(url_for('partner.workspace'))
            else:
                return redirect(url_for('user_profile.hub'))
        
        flash('Credentials mismatch.', 'error')
    
    return render_template('gate/form.html')

@gate.route('/sign-out')
@login_required
def exit_system():
    logout_user()
    return redirect(url_for('gate.entry'))

@gate.route('/onboard/partner', methods=['GET', 'POST'])
def join_partner():
    if request.method == 'POST':
        u_name = request.form.get('u_name')
        p_word = request.form.get('p_word')
        org_name = request.form.get('org_name')
        c_person = request.form.get('c_person')
        site_url = request.form.get('site_url')

        if SystemAccount.query.filter_by(username=u_name).first():
            flash('ID taken.', 'error')
            return redirect(url_for('gate.join_partner'))

        new_acc = SystemAccount(username=u_name, secret_key=generate_password_hash(p_word), access_level='company')
        db.session.add(new_acc)
        db.session.flush()

        new_partner = CorporatePartner(account_id=new_acc.id, organization_name=org_name, contact_person=c_person, web_address=site_url)
        db.session.add(new_partner)
        db.session.commit()

        flash('Registration logged. Awaiting verification.', 'success')
        return redirect(url_for('gate.entry'))

    return render_template('gate/partner_signup.html')

@gate.route('/onboard/candidate', methods=['GET', 'POST'])
def join_candidate():
    if request.method == 'POST':
        u_name = request.form.get('u_name')
        p_word = request.form.get('p_word')
        f_name = request.form.get('f_name')
        phone = request.form.get('phone')

        if SystemAccount.query.filter_by(username=u_name).first():
            flash('ID taken.', 'error')
            return redirect(url_for('gate.join_candidate'))

        new_acc = SystemAccount(username=u_name, secret_key=generate_password_hash(p_word), access_level='student')
        db.session.add(new_acc)
        db.session.flush()

        new_candidate = Candidate(account_id=new_acc.id, full_name=f_name, phone_number=phone)
        db.session.add(new_candidate)
        db.session.commit()

        flash('Welcome aboard! You may sign in.', 'success')
        return redirect(url_for('gate.entry'))

    return render_template('gate/candidate_signup.html')
