from flask import Blueprint, jsonify, request
from app import db
from app.models.user import User
from app.models.progress import Progress
from datetime import datetime

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def home():
    return jsonify({
        'message': 'Dyslexia Adaptive Learning System Backend',
        'version': '1.0.0',
        'endpoints': {
            'math': '/api/math/*',
            'spelling': '/api/spelling/*', 
            'reading': '/api/reading/*',
            'users': '/api/users/*',
            'camera': '/api/camera/*',
            'monitoring': '/api/monitoring/*'
        }
    })

@main_bp.route('/api/users', methods=['POST'])
def create_user():
    """Create a new user"""
    data = request.get_json()
    
    if not data or not data.get('name') or not data.get('age'):
        return jsonify({'error': 'Name and age are required'}), 400
    
    try:
        user = User(
            name=data['name'],
            age=int(data['age'])
        )
        
        db.session.add(user)
        db.session.commit()
        
        # Create initial progress records for all modules
        modules = ['math', 'spelling', 'reading']
        for module in modules:
            progress = Progress(
                user_id=user.id,
                module=module,
                current_level='easy',
                total_points=0,
                questions_attempted=0,
                questions_correct=0
            )
            db.session.add(progress)
        
        db.session.commit()
        
        return jsonify({
            'message': 'User created successfully',
            'user': user.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@main_bp.route('/api/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Get user details and progress"""
    user = User.query.get(user_id)
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    progress_records = Progress.query.filter_by(user_id=user_id).all()
    
    return jsonify({
        'user': user.to_dict(),
        'progress': [p.to_dict() for p in progress_records]
    })

@main_bp.route('/api/users/<int:user_id>/progress', methods=['PUT'])
def update_user_progress(user_id):
    """Update user progress across modules"""
    data = request.get_json()
    
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    try:
        for module_data in data.get('progress', []):
            module = module_data.get('module')
            points = module_data.get('points_earned', 0)
            correct = module_data.get('correct_answers', 0)
            attempted = module_data.get('questions_attempted', 0)
            
            progress = Progress.query.filter_by(user_id=user_id, module=module).first()
            if progress:
                progress.total_points += points
                progress.questions_attempted += attempted
                progress.questions_correct += correct
                
                # Update level based on performance
                accuracy = progress.questions_correct / progress.questions_attempted if progress.questions_attempted > 0 else 0
                if accuracy >= 0.8 and progress.current_level != 'hard':
                    progress.current_level = 'hard'
                elif accuracy >= 0.6 and progress.current_level == 'easy':
                    progress.current_level = 'medium'
        
        db.session.commit()
        
        return jsonify({'message': 'Progress updated successfully'})
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@main_bp.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'database': 'connected'
    })

