from flask import Blueprint, request
from ..extensions import db

from ..model.model_admin import Admin

admin = Blueprint('admin', __name__, url_prefix='/api')

@admin.route('/add/admin', methods=['POST'])
def add_admin():
    try:
        username = request.form.get('username')
        password = request.form.get('password')
        email = request.form.get('email')

        # Add a new admin
        new_admin = Admin(username=username,
                          password=password,
                          email=email)

        db.session.add(new_admin)
        db.session.commit()

        return {'msg': 'Successful', 'code': 200}

    except Exception as e:
        db.session.rollback()
        return {'msg': 'Failed', 'error': str(e), 'code': 500}

@admin.route('/get/admins', methods=['GET'])
def get_admins():
    try:
        # Get all admins
        admins = Admin.query.all()
        admin_list = [{'id': admin.id, 'username': admin.username, 'email': admin.email} for admin in admins]

        return {'msg': 'Successful', 'admins': admin_list, 'code': 200}

    except Exception as e:
        return {'msg': 'Failed', 'error': str(e), 'code': 500}

@admin.route('/delete/admin', methods=['POST'])
def delete_admin():
    try:
        admin_id = request.json.get('id')
        if not admin_id:
            return {'msg': 'Missing ID', 'code': 400}

        # Get the admin by ID
        admin = Admin.query.get(admin_id)
        if not admin:
            return {'msg': 'Admin not exits', 'code': 404}

        # Delete the admin
        db.session.delete(admin)
        db.session.commit()

        return {'msg': 'Successful', 'code': 200}

    except Exception as e:
        db.session.rollback()
        return {'msg': 'Failed', 'error': str(e), 'code': 500}


