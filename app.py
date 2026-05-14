from app_factory import create_app
from flask import redirect, url_for
from flask_login import current_user

app = create_app()

@app.route('/')
def index():
    if current_user.is_authenticated:
        if current_user.access_level == 'admin':
            return redirect(url_for('manager.console'))
        elif current_user.access_level == 'company':
            return redirect(url_for('partner.workspace'))
        else:
            return redirect(url_for('user_profile.hub'))
    return redirect(url_for('gate.entry'))

if __name__ == '__main__':
    app.run(debug=True)
