from flask_mail import Mail, Message
from flask import current_app
import os
from datetime import datetime

EMAIL_CONFIG = {
    'MAIL_SERVER': 'smtp.gmail.com',
    'MAIL_PORT': 587,
    'MAIL_USE_TLS': True,
    'MAIL_USE_SSL': False,
    'MAIL_USERNAME': 'badithya939@gmail.com',  # Replace with real email
    'MAIL_PASSWORD': 'dtufsllmejtefltw',     # Replace with real app password
    'MAIL_DEFAULT_SENDER': 'badithya939@gmail.com'  # Replace with real email
}

mail = Mail()

def init_mail(app):
    """Initialize Flask-Mail with the app"""
    for key, value in EMAIL_CONFIG.items():
        app.config[key] = value
    mail.init_app(app)

def send_medicine_reminder(user_email, user_name, medicine_name, time, before_after_meal):
    """Send medicine reminder email"""
    try:
        subject = f"🔔 Medicine Reminder: {medicine_name}"
        
        html_body = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body {{
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    line-height: 1.6;
                    color: #333;
                    max-width: 600px;
                    margin: 0 auto;
                    padding: 20px;
                }}
                .header {{
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    color: white;
                    padding: 30px;
                    text-align: center;
                    border-radius: 10px 10px 0 0;
                }}
                .content {{
                    background: #f8f9fa;
                    padding: 30px;
                    border-radius: 0 0 10px 10px;
                }}
                .medicine-info {{
                    background: white;
                    padding: 20px;
                    border-radius: 8px;
                    border-left: 4px solid #667eea;
                    margin: 20px 0;
                }}
                .time-badge {{
                    background: #667eea;
                    color: white;
                    padding: 8px 16px;
                    border-radius: 20px;
                    font-weight: bold;
                    display: inline-block;
                    margin: 10px 0;
                }}
                .meal-info {{
                    background: #e3f2fd;
                    padding: 15px;
                    border-radius: 8px;
                    margin: 15px 0;
                }}
                .footer {{
                    text-align: center;
                    color: #666;
                    font-size: 0.9rem;
                    margin-top: 30px;
                }}
                .icon {{
                    font-size: 2rem;
                    margin-bottom: 10px;
                }}
            </style>
        </head>
        <body>
            <div class="header">
                <div class="icon">💊</div>
                <h1>Medicine Reminder</h1>
                <p>It's time for your medication!</p>
            </div>
            
            <div class="content">
                <h2>Hello {user_name}!</h2>
                <p>This is a friendly reminder to take your medication.</p>
                
                <div class="medicine-info">
                    <h3>📋 Medicine Details</h3>
                    <p><strong>Medicine:</strong> {medicine_name}</p>
                    <div class="time-badge">⏰ {time}</div>
                    
                    <div class="meal-info">
                        <strong>🍽️ Important:</strong> Take this medicine <strong>{before_after_meal} meal</strong>
                    </div>
                </div>
                
                <div style="background: #fff3cd; padding: 15px; border-radius: 8px; border-left: 4px solid #ffc107;">
                    <strong>⚠️ Remember:</strong>
                    <ul>
                        <li>Take the correct dosage as prescribed</li>
                        <li>Follow the meal timing instructions</li>
                        <li>Contact your doctor if you experience any side effects</li>
                    </ul>
                </div>
            </div>
            
            <div class="footer">
                <p>This reminder was sent by MediCare - Your Personal Medicine Tracker</p>
                <p>Stay healthy and take care! 💙</p>
            </div>
        </body>
        </html>
        """
        
        text_body = f"""
        Medicine Reminder - {medicine_name}
        
        Hello {user_name}!
        
        This is a reminder to take your medication:
        
        Medicine: {medicine_name}
        Time: {time}
        Instructions: Take {before_after_meal} meal
        
        Remember to:
        - Take the correct dosage as prescribed
        - Follow the meal timing instructions
        - Contact your doctor if you experience any side effects
        
        Stay healthy!
        MediCare - Your Personal Medicine Tracker
        """
        
        msg = Message(
            subject=subject,
            recipients=[user_email],
            body=text_body,
            html=html_body
        )
        
        mail.send(msg)
        print(f"Medicine reminder sent to {user_email} for {medicine_name}")
        return True
        
    except Exception as e:
        print(f"Error sending medicine reminder: {e}")
        return False

def send_water_reminder(user_email, user_name, current_time):
    """Send water intake reminder email"""
    try:
        subject = "💧 Hydration Reminder - Time to Drink Water!"
        
        html_body = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body {{
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    line-height: 1.6;
                    color: #333;
                    max-width: 600px;
                    margin: 0 auto;
                    padding: 20px;
                }}
                .header {{
                    background: linear-gradient(135deg, #00bcd4 0%, #0097a7 100%);
                    color: white;
                    padding: 30px;
                    text-align: center;
                    border-radius: 10px 10px 0 0;
                }}
                .content {{
                    background: #f0f8ff;
                    padding: 30px;
                    border-radius: 0 0 10px 10px;
                }}
                .water-info {{
                    background: white;
                    padding: 20px;
                    border-radius: 8px;
                    border-left: 4px solid #00bcd4;
                    margin: 20px 0;
                    text-align: center;
                }}
                .time-badge {{
                    background: #00bcd4;
                    color: white;
                    padding: 8px 16px;
                    border-radius: 20px;
                    font-weight: bold;
                    display: inline-block;
                    margin: 10px 0;
                }}
                .tips {{
                    background: #e8f5e8;
                    padding: 15px;
                    border-radius: 8px;
                    margin: 15px 0;
                }}
                .footer {{
                    text-align: center;
                    color: #666;
                    font-size: 0.9rem;
                    margin-top: 30px;
                }}
                .icon {{
                    font-size: 3rem;
                    margin-bottom: 10px;
                }}
            </style>
        </head>
        <body>
            <div class="header">
                <div class="icon">💧</div>
                <h1>Hydration Reminder</h1>
                <p>Time to drink some water!</p>
            </div>
            
            <div class="content">
                <h2>Hello {user_name}!</h2>
                <p>Your body needs hydration to function at its best. It's time for your water break!</p>
                
                <div class="water-info">
                    <h3>🥤 Hydration Time</h3>
                    <div class="time-badge">⏰ {current_time}</div>
                    <p><strong>Recommended:</strong> Drink 1-2 glasses of water (250-500ml)</p>
                </div>
                
                <div class="tips">
                    <h4>💡 Hydration Tips:</h4>
                    <ul>
                        <li>🌡️ Room temperature water is easier to absorb</li>
                        <li>🍋 Add a slice of lemon for extra flavor and vitamin C</li>
                        <li>📱 Keep a water bottle nearby as a visual reminder</li>
                        <li>🏃‍♂️ Increase intake during physical activity</li>
                    </ul>
                </div>
                
                <div style="background: #fff3cd; padding: 15px; border-radius: 8px; text-align: center;">
                    <strong>🎯 Daily Goal:</strong> Aim for 8-10 glasses of water per day
                </div>
            </div>
            
            <div class="footer">
                <p>This reminder was sent by MediCare - Your Personal Health Tracker</p>
                <p>Stay hydrated and healthy! 💙</p>
            </div>
        </body>
        </html>
        """
        
        text_body = f"""
        Hydration Reminder
        
        Hello {user_name}!
        
        It's time to drink some water! Your body needs regular hydration to function at its best.
        
        Current Time: {current_time}
        Recommendation: Drink 1-2 glasses of water (250-500ml)
        
        Hydration Tips:
        - Room temperature water is easier to absorb
        - Add a slice of lemon for extra flavor
        - Keep a water bottle nearby as a reminder
        - Increase intake during physical activity
        
        Daily Goal: Aim for 8-10 glasses of water per day
        
        Stay hydrated and healthy!
        MediCare - Your Personal Health Tracker
        """
        
        msg = Message(
            subject=subject,
            recipients=[user_email],
            body=text_body,
            html=html_body
        )
        
        mail.send(msg)
        print(f"Water reminder sent to {user_email}")
        return True
        
    except Exception as e:
        print(f"Error sending water reminder: {e}")
        return False

def send_welcome_email(user_email, user_name):
    """Send welcome email to new users"""
    try:
        subject = "🎉 Welcome to MediCare - Your Health Journey Starts Here!"
        
        html_body = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body {{
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    line-height: 1.6;
                    color: #333;
                    max-width: 600px;
                    margin: 0 auto;
                    padding: 20px;
                }}
                .header {{
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    color: white;
                    padding: 30px;
                    text-align: center;
                    border-radius: 10px 10px 0 0;
                }}
                .content {{
                    background: #f8f9fa;
                    padding: 30px;
                    border-radius: 0 0 10px 10px;
                }}
                .feature {{
                    background: white;
                    padding: 20px;
                    border-radius: 8px;
                    margin: 15px 0;
                    border-left: 4px solid #667eea;
                }}
                .footer {{
                    text-align: center;
                    color: #666;
                    font-size: 0.9rem;
                    margin-top: 30px;
                }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🎉 Welcome to MediCare!</h1>
                <p>Your Personal Medicine & Water Intake Tracker</p>
            </div>
            
            <div class="content">
                <h2>Hello {user_name}!</h2>
                <p>Thank you for joining MediCare! We're excited to help you stay on top of your health routine.</p>
                
                <div class="feature">
                    <h3>💊 Medicine Reminders</h3>
                    <p>Never miss a dose again! Set up your medications and receive timely email reminders.</p>
                </div>
                
                <div class="feature">
                    <h3>💧 Hydration Tracking</h3>
                    <p>Stay properly hydrated with personalized water intake reminders based on your age.</p>
                </div>
                
                <div class="feature">
                    <h3>📱 Easy Management</h3>
                    <p>Manage all your medications and settings from our user-friendly dashboard.</p>
                </div>
                
                <div style="background: #e8f5e8; padding: 20px; border-radius: 8px; text-align: center; margin: 20px 0;">
                    <h3>🚀 Get Started</h3>
                    <p>Log in to your dashboard and add your first medicine or set up water reminders!</p>
                </div>
            </div>
            
            <div class="footer">
                <p>If you have any questions, feel free to reach out to our support team.</p>
                <p>Stay healthy with MediCare! 💙</p>
            </div>
        </body>
        </html>
        """
        
        text_body = f"""
        Welcome to MediCare!
        
        Hello {user_name}!
        
        Thank you for joining MediCare - Your Personal Medicine & Water Intake Tracker!
        
        Features you can enjoy:
        
        💊 Medicine Reminders
        Never miss a dose again! Set up your medications and receive timely email reminders.
        
        💧 Hydration Tracking  
        Stay properly hydrated with personalized water intake reminders based on your age.
        
        📱 Easy Management
        Manage all your medications and settings from our user-friendly dashboard.
        
        Get Started:
        Log in to your dashboard and add your first medicine or set up water reminders!
        
        If you have any questions, feel free to reach out to our support team.
        
        Stay healthy with MediCare!
        """
        
        msg = Message(
            subject=subject,
            recipients=[user_email],
            body=text_body,
            html=html_body
        )
        
        mail.send(msg)
        print(f"Welcome email sent to {user_email}")
        return True
        
    except Exception as e:
        print(f"Error sending welcome email: {e}")
        return False

