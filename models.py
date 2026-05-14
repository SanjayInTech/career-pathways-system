from app_factory import db
from flask_login import UserMixin
from datetime import datetime

class SystemAccount(db.Model, UserMixin):
    __tablename__ = 'system_account'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    secret_key = db.Column(db.String(100), nullable=False) # Renamed from password
    access_level = db.Column(db.String(20), nullable=False) # Renamed from role ('admin', 'company', 'student')
    is_enabled = db.Column(db.Boolean, default=True) # Renamed from is_active

    # Relationships
    partner_info = db.relationship('CorporatePartner', backref='account', uselist=False)
    candidate_info = db.relationship('Candidate', backref='account', uselist=False)

    def get_id(self):
        return str(self.id)

class CorporatePartner(db.Model):
    __tablename__ = 'corporate_partner'
    id = db.Column(db.Integer, primary_key=True)
    account_id = db.Column(db.Integer, db.ForeignKey('system_account.id'), nullable=False)
    organization_name = db.Column(db.String(100), nullable=False)
    contact_person = db.Column(db.String(50), nullable=False)
    web_address = db.Column(db.String(100))
    verification_status = db.Column(db.String(20), default='Pending') 
    
    openings = db.relationship('JobOpening', backref='partner', lazy=True)

class Candidate(db.Model):
    __tablename__ = 'candidate'
    id = db.Column(db.Integer, primary_key=True)
    account_id = db.Column(db.Integer, db.ForeignKey('system_account.id'), nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    phone_number = db.Column(db.String(50), nullable=False)
    cv_file = db.Column(db.String(200))
    account_status = db.Column(db.String(20), default='Active')

    submissions = db.relationship('JobSubmission', backref='candidate', lazy=True)

class JobOpening(db.Model):
    __tablename__ = 'job_opening'
    id = db.Column(db.Integer, primary_key=True)
    partner_id = db.Column(db.Integer, db.ForeignKey('corporate_partner.id'), nullable=False)
    title = db.Column(db.String(100), nullable=False)
    details = db.Column(db.Text, nullable=False)
    preferences = db.Column(db.Text, nullable=False)
    closing_date = db.Column(db.DateTime, nullable=False)
    current_state = db.Column(db.String(20), default='Pending') 
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    submissions = db.relationship('JobSubmission', backref='opening', lazy=True)

class JobSubmission(db.Model):
    __tablename__ = 'job_submission'
    id = db.Column(db.Integer, primary_key=True)
    candidate_id = db.Column(db.Integer, db.ForeignKey('candidate.id'), nullable=False)
    opening_id = db.Column(db.Integer, db.ForeignKey('job_opening.id'), nullable=False)
    submission_date = db.Column(db.DateTime, default=datetime.utcnow)
    outcome = db.Column(db.String(20), default='Submitted') 
