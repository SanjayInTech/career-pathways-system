from app_factory import create_app, db
from models import SystemAccount
from werkzeug.security import generate_password_hash

app = create_app()

with app.app_context():
    db.create_all()
    
    # Check if admin exists
    admin_acc = SystemAccount.query.filter_by(username='root_admin').first()
    if not admin_acc:
        new_root = SystemAccount(
            username='root_admin',
            secret_key=generate_password_hash('root_pass_123'),
            access_level='admin'
        )
        db.session.add(new_root)
        db.session.commit()
        print("System initialized. Root administrator created.")
    else:
        print("System already configured.")
