import sqlite3
import json
from datetime import datetime
import os

class Database:
    def __init__(self, db_path='experiments.db'):
        self.db_path = db_path
        self.init_database()
    
    def get_connection(self):
        return sqlite3.connect(self.db_path)
    
    def init_database(self):
        """初始化数据库表结构"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # 实验表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS experiments (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                author TEXT,
                host TEXT,
                python_version TEXT,
                model_type TEXT,
                optimizer TEXT,
                learning_rate REAL,
                batch_size INTEGER,
                num_epochs INTEGER,
                status TEXT DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # 训练记录表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS training_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                experiment_id TEXT NOT NULL,
                epoch INTEGER NOT NULL,
                train_loss REAL,
                test_acc REAL,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (experiment_id) REFERENCES experiments(id)
            )
        ''')
        
        # 类激活图表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS cam_images (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                experiment_id TEXT NOT NULL,
                image_path TEXT NOT NULL,
                original_image_path TEXT,
                predicted_class TEXT,
                confidence REAL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (experiment_id) REFERENCES experiments(id)
            )
        ''')
        
        # 日志表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                experiment_id TEXT NOT NULL,
                log_type TEXT,
                title TEXT,
                content TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (experiment_id) REFERENCES experiments(id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_experiment(self, exp_data):
        """添加实验"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT OR REPLACE INTO experiments 
            (id, name, author, host, python_version, model_type, optimizer, learning_rate, batch_size, num_epochs, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            exp_data['id'],
            exp_data['name'],
            exp_data.get('author', ''),
            exp_data.get('host', ''),
            exp_data.get('python_version', ''),
            exp_data.get('model', ''),
            exp_data.get('optim', ''),
            exp_data.get('lr', 0.0001),
            exp_data.get('batch_size', 16),
            exp_data.get('num_epochs', 20),
            exp_data.get('status', 'pending')
        ))
        conn.commit()
        conn.close()
    
    def add_training_record(self, exp_id, epoch, train_loss, test_acc):
        """添加训练记录"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO training_records (experiment_id, epoch, train_loss, test_acc)
            VALUES (?, ?, ?, ?)
        ''', (exp_id, epoch, train_loss, test_acc))
        conn.commit()
        conn.close()
    
    def get_training_records(self, exp_id):
        """获取训练记录"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT epoch, train_loss, test_acc FROM training_records
            WHERE experiment_id = ? ORDER BY epoch
        ''', (exp_id,))
        records = cursor.fetchall()
        conn.close()
        return records
    
    def add_cam_image(self, exp_id, image_path, original_image_path=None, predicted_class=None, confidence=None):
        """添加类激活图"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO cam_images (experiment_id, image_path, original_image_path, predicted_class, confidence)
            VALUES (?, ?, ?, ?, ?)
        ''', (exp_id, image_path, original_image_path, predicted_class, confidence))
        conn.commit()
        cam_id = cursor.lastrowid
        conn.close()
        return cam_id
    
    def get_cam_images(self, exp_id):
        """获取类激活图列表"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT id, image_path, original_image_path, predicted_class, confidence, created_at
            FROM cam_images WHERE experiment_id = ? ORDER BY created_at DESC
        ''', (exp_id,))
        images = cursor.fetchall()
        conn.close()
        return images
    
    def add_log(self, exp_id, log_type, title, content):
        """添加日志"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO logs (experiment_id, log_type, title, content)
            VALUES (?, ?, ?, ?)
        ''', (exp_id, log_type, title, content))
        conn.commit()
        conn.close()
    
    def get_logs(self, exp_id):
        """获取日志列表"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT log_type, title, content, timestamp FROM logs
            WHERE experiment_id = ? ORDER BY timestamp DESC
        ''', (exp_id,))
        logs = cursor.fetchall()
        conn.close()
        return logs
    
    def update_experiment_status(self, exp_id, status):
        """更新实验状态"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE experiments SET status = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        ''', (status, exp_id))
        conn.commit()
        conn.close()




