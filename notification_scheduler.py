from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from datetime import datetime, timedelta
import atexit
from src.models.user import User
from src.models.medicine import Medicine
from src.models.water_settings import WaterSettings
from src.email_service import send_medicine_reminder, send_water_reminder

class NotificationScheduler:
    def __init__(self):
        self.scheduler = BackgroundScheduler()
        self.scheduler.start()
        atexit.register(lambda: self.scheduler.shutdown())
    
    def start(self):
        """Start the notification scheduler"""
        print("Starting notification scheduler...")
        
        
        self.scheduler.add_job(
            func=self.check_medicine_reminders,
            trigger="interval",
            minutes=1,
            id='medicine_check',
            replace_existing=True
        )
        
        
        self.scheduler.add_job(
            func=self.check_water_reminders,
            trigger="interval",
            minutes=5,
            id='water_check',
            replace_existing=True
        )
        
        print("Notification scheduler started successfully")
    
    def check_medicine_reminders(self):
        """Check and send medicine reminders"""
        try:
            current_time = datetime.now()
            current_time_str = current_time.strftime("%H:%M")
            
            
            medicines = Medicine.get_all_active_medicines()
            
            for medicine in medicines:
               
                if current_time_str in medicine.timing:
                   
                    user = User.find_by_user_id(medicine.user_id)
                    if user:
                       
                        send_medicine_reminder(
                            user_email=user.email,
                            user_name=user.name,
                            medicine_name=medicine.name,
                            time=current_time_str,
                            before_after_meal=medicine.before_after_meal
                        )
                        print(f"Medicine reminder sent: {medicine.name} to {user.email}")
        
        except Exception as e:
            print(f"Error in medicine reminder check: {e}")
    
    def check_water_reminders(self):
        """Check and send water reminders"""
        try:
            current_time = datetime.now()
            current_time_str = current_time.strftime("%H:%M")
            current_hour = current_time.hour
            current_minute = current_time.minute
            
            
            water_settings_list = WaterSettings.get_all_enabled_settings()
            
            for water_settings in water_settings_list:
                
                start_hour, start_minute = map(int, water_settings.start_time.split(':'))
                end_hour, end_minute = map(int, water_settings.end_time.split(':'))
                
                start_total_minutes = start_hour * 60 + start_minute
                end_total_minutes = end_hour * 60 + end_minute
                current_total_minutes = current_hour * 60 + current_minute
                
                if start_total_minutes <= current_total_minutes <= end_total_minutes:
                    minutes_since_start = current_total_minutes - start_total_minutes
                    
                    if minutes_since_start % water_settings.interval_minutes == 0:
                        user = User.find_by_user_id(water_settings.user_id)
                        if user:
                            send_water_reminder(
                                user_email=user.email,
                                user_name=user.name,
                                current_time=current_time_str
                            )
                            print(f"Water reminder sent to {user.email}")
        
        except Exception as e:
            print(f"Error in water reminder check: {e}")
    
    def schedule_immediate_medicine_reminder(self, user_id, medicine_id):
        """Schedule an immediate medicine reminder (for testing)"""
        try:
            medicine = Medicine.find_by_medicine_id(medicine_id)
            user = User.find_by_user_id(user_id)
            
            if medicine and user and medicine.user_id == user_id:
                current_time = datetime.now().strftime("%H:%M")
                send_medicine_reminder(
                    user_email=user.email,
                    user_name=user.name,
                    medicine_name=medicine.name,
                    time=current_time,
                    before_after_meal=medicine.before_after_meal
                )
                return True
        except Exception as e:
            print(f"Error sending immediate medicine reminder: {e}")
        return False
    
    def schedule_immediate_water_reminder(self, user_id):
        """Schedule an immediate water reminder (for testing)"""
        try:
            user = User.find_by_user_id(user_id)
            
            if user:
                current_time = datetime.now().strftime("%H:%M")
                send_water_reminder(
                    user_email=user.email,
                    user_name=user.name,
                    current_time=current_time
                )
                return True
        except Exception as e:
            print(f"Error sending immediate water reminder: {e}")
        return False
    
    def get_next_medicine_reminders(self, user_id, limit=5):
        """Get next upcoming medicine reminders for a user"""
        try:
            medicines = Medicine.find_by_user_id(user_id)
            current_time = datetime.now()
            upcoming_reminders = []
            
            for medicine in medicines:
                for time_str in medicine.timing:
                    
                    hour, minute = map(int, time_str.split(':'))
                    
                   
                    reminder_time = current_time.replace(hour=hour, minute=minute, second=0, microsecond=0)
                    
                    
                    if reminder_time <= current_time:
                        reminder_time += timedelta(days=1)
                    
                    upcoming_reminders.append({
                        'medicine_name': medicine.name,
                        'time': time_str,
                        'datetime': reminder_time,
                        'before_after_meal': medicine.before_after_meal
                    })
            
            upcoming_reminders.sort(key=lambda x: x['datetime'])
            return upcoming_reminders[:limit]
            
        except Exception as e:
            print(f"Error getting next medicine reminders: {e}")
            return []
    
    def get_next_water_reminders(self, user_id, limit=5):
        """Get next upcoming water reminders for a user"""
        try:
            water_settings = WaterSettings.find_by_user_id(user_id)
            if not water_settings or not water_settings.is_enabled:
                return []
            
            current_time = datetime.now()
            upcoming_reminders = []
            
            start_hour, start_minute = map(int, water_settings.start_time.split(':'))
            end_hour, end_minute = map(int, water_settings.end_time.split(':'))
            
            start_time_today = current_time.replace(hour=start_hour, minute=start_minute, second=0, microsecond=0)
            next_reminder_time = max(current_time, start_time_today)
            
            minutes_since_start = (next_reminder_time.hour - start_hour) * 60 + (next_reminder_time.minute - start_minute)
            next_interval = ((minutes_since_start // water_settings.interval_minutes) + 1) * water_settings.interval_minutes
            
            next_reminder_time = start_time_today + timedelta(minutes=next_interval)
            
            for day_offset in range(2):
                day_start = start_time_today + timedelta(days=day_offset)
                day_end = day_start.replace(hour=end_hour, minute=end_minute)
                
                current_reminder = day_start
                while current_reminder <= day_end and len(upcoming_reminders) < limit:
                    if current_reminder > current_time:
                        upcoming_reminders.append({
                            'type': 'water',
                            'time': current_reminder.strftime("%H:%M"),
                            'datetime': current_reminder,
                            'interval_minutes': water_settings.interval_minutes
                        })
                    current_reminder += timedelta(minutes=water_settings.interval_minutes)
            
            return upcoming_reminders[:limit]
            
        except Exception as e:
            print(f"Error getting next water reminders: {e}")
            return []
    
    def stop(self):
        """Stop the notification scheduler"""
        if self.scheduler.running:
            self.scheduler.shutdown()
            print("Notification scheduler stopped")

notification_scheduler = NotificationScheduler()

