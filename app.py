from flask import Flask, render_template, request, redirect, url_for, flash, session
from datetime import datetime
import random

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

# Sample data
users = {
    'user1': {'password': 'pass123', 'role': 'user', 'name': 'John Doe'},
    'admin1': {'password': 'admin123', 'role': 'admin', 'name': 'Admin User'},
    'agent1': {'password': 'agent123', 'role': 'agent', 'name': 'Support Agent'}
}

sample_tickets = [
    {
        'id': 1,
        'title': 'Website Loading Slowly',
        'description': 'The homepage takes over 10 seconds to load completely. This happens consistently across different browsers.',
        'status': 'Open',
        'priority': 'High',
        'category': 'Technical',
        'created_date': '2024-01-15',
        'updated_date': '2024-01-16',
        'user': 'user1',
        'assigned_agent': 'agent1',
        'comments': [
            {'user': 'agent1', 'message': 'Looking into this issue.', 'timestamp': '2024-01-15 14:30'},
            {'user': 'user1', 'message': 'Any updates?', 'timestamp': '2024-01-16 09:15'}
        ]
    },
    {
        'id': 2,
        'title': 'Payment Processing Issue',
        'description': 'Customers reporting failed transactions during checkout process.',
        'status': 'In Progress',
        'priority': 'Critical',
        'category': 'Billing',
        'created_date': '2024-01-14',
        'updated_date': '2024-01-16',
        'user': 'user1',
        'assigned_agent': 'agent1',
        'comments': []
    },
    {
        'id': 3,
        'title': 'Mobile App Crash',
        'description': 'App crashes on iOS when opening settings menu.',
        'status': 'Resolved',
        'priority': 'Medium',
        'category': 'Mobile',
        'created_date': '2024-01-13',
        'updated_date': '2024-01-15',
        'user': 'user1',
        'assigned_agent': 'agent1',
        'comments': []
    },
    {
        'id': 4,
        'title': 'Feature Request - Dark Mode',
        'description': 'Please add dark mode support to the web application.',
        'status': 'Open',
        'priority': 'Low',
        'category': 'Feature Request',
        'created_date': '2024-01-12',
        'updated_date': '2024-01-12',
        'user': 'user1',
        'assigned_agent': '',
        'comments': []
    }
]

@app.route('/')
def index():
    if 'user' in session:
        role = users[session['user']]['role']
        if role == 'admin':
            return redirect(url_for('admin_dashboard'))
        elif role == 'agent':
            return redirect(url_for('agent_dashboard'))
        else:
            return redirect(url_for('user_dashboard'))
    return render_template('index.html', tickets=sample_tickets[:3])

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if username in users and users[username]['password'] == password:
            session['user'] = username
            session['role'] = users[username]['role']
            session['name'] = users[username]['name']
            flash('Login successful!', 'success')
            
            # Redirect based on role
            if session['role'] == 'admin':
                return redirect(url_for('admin_dashboard'))
            elif session['role'] == 'agent':
                return redirect(url_for('agent_dashboard'))
            else:
                return redirect(url_for('user_dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']
        
        if password == confirm_password:
            if username not in users:
                users[username] = {
                    'password': password,
                    'role': 'user',
                    'name': username,
                    'email': email
                }
                session['user'] = username
                session['role'] = 'user'
                session['name'] = username
                flash('Registration successful!', 'success')
                return redirect(url_for('user_dashboard'))
            else:
                flash('Username already exists', 'error')
        else:
            flash('Passwords do not match', 'error')
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out', 'info')
    return redirect(url_for('index'))

# User Dashboard
@app.route('/user/dashboard')
def user_dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    user_tickets = [ticket for ticket in sample_tickets if ticket['user'] == session['user']]
    return render_template('user_dashboard.html', tickets=user_tickets)

# Admin Dashboard
@app.route('/admin/dashboard')
def admin_dashboard():
    if 'user' not in session or session['role'] != 'admin':
        flash('Access denied', 'error')
        return redirect(url_for('index'))
    
    return render_template('admin_dashboard.html', tickets=sample_tickets, users=users)

# Agent Dashboard
@app.route('/agent/dashboard')
def agent_dashboard():
    if 'user' not in session or session['role'] != 'agent':
        flash('Access denied', 'error')
        return redirect(url_for('index'))
    
    agent_tickets = [ticket for ticket in sample_tickets if ticket.get('assigned_agent') == session['user']]
    return render_template('agent_dashboard.html', tickets=agent_tickets)

# Create Ticket
@app.route('/user/tickets/create', methods=['GET', 'POST'])
def create_ticket():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        priority = request.form['priority']
        category = request.form['category']
        
        new_ticket = {
            'id': len(sample_tickets) + 1,
            'title': title,
            'description': description,
            'status': 'Open',
            'priority': priority,
            'category': category,
            'created_date': datetime.now().strftime('%Y-%m-%d'),
            'updated_date': datetime.now().strftime('%Y-%m-%d'),
            'user': session['user'],
            'assigned_agent': '',
            'comments': []
        }
        
        sample_tickets.append(new_ticket)
        flash('Ticket created successfully!', 'success')
        return redirect(url_for('user_dashboard'))
    
    return render_template('create_ticket.html')

# View Ticket
@app.route('/tickets/<int:ticket_id>')
def view_ticket(ticket_id):
    if 'user' not in session:
        return redirect(url_for('login'))
    
    ticket = next((t for t in sample_tickets if t['id'] == ticket_id), None)
    if not ticket:
        flash('Ticket not found', 'error')
        return redirect(url_for('user_dashboard'))
    
    # Check permissions
    if session['role'] == 'user' and ticket['user'] != session['user']:
        flash('Access denied', 'error')
        return redirect(url_for('user_dashboard'))
    
    return render_template('view_ticket.html', ticket=ticket)

if __name__ == '__main__':
    app.run(debug=True)