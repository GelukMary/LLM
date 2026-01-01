from flask import Flask, render_template, jsonify, request, redirect, url_for
import random
import os
import datetime
import threading
import time
from database import Database

app = Flask(__name__)
db = Database()

# 假数据，实际可用你的后端逻辑替换
EXPERIMENTS = [
    {"id": "1", "name": "ResNet50_July02_00-12-49"},
    {"id": "2", "name": "VGG16_July02_00-10-08"}
]

# 初始化数据库中的实验数据
for exp in EXPERIMENTS:
    db.add_experiment({
        'id': exp['id'],
        'name': exp['name'],
        'author': 'Mary',
        'host': 'qingdeMBP',
        'python_version': '3.10.13',
        'model': 'resnet50' if 'ResNet50' in exp['name'] else 'vgg16',
        'optim': 'Adam',
        'lr': 0.0001,
        'batch_size': 16,
        'num_epochs': 20
    })

# 添加示例类激活图数据
db.add_cam_image("1", "/static/cam_sample1.png", "/static/original1.png", "Fire", 0.95)
db.add_cam_image("1", "/static/cam_sample2.png", "/static/original2.png", "No Fire", 0.87)
db.add_cam_image("2", "/static/cam_sample3.png", "/static/original3.png", "Fire", 0.92)

# 生成实验1日志
logs1 = []
start_time = datetime.datetime(2024, 7, 1, 10, 0)
for i in range(1, 158):
    acc = 50 + (98.57-50)*(i-1)/156
    time_str = (start_time + datetime.timedelta(minutes=2*(i-1))).strftime('%Y-%m-%d %H:%M')
    title = f"Batch [{i}/157]  ---  Accuracy： [ {acc:.2f}% ]"
    content = f"训练第{i}个batch，准确率为{acc:.2f}%。"
    logs1.append({"time": time_str, "title": title, "type": "train", "content": content})
    db.add_log("1", "train", title, content)
# 生成实验2日志
logs2 = []
start_time2 = datetime.datetime(2024, 7, 2, 9, 0)
for i in range(1, 158):
    acc = 50 + (98.00-50)*(i-1)/156
    time_str = (start_time2 + datetime.timedelta(minutes=2*(i-1))).strftime('%Y-%m-%d %H:%M')
    title = f"Batch [{i}/157]  ---  Accuracy： [ {acc:.2f}% ]"
    content = f"训练第{i}个batch，准确率为{acc:.2f}%。"
    logs2.append({"time": time_str, "title": title, "type": "train", "content": content})
    db.add_log("2", "train", title, content)

DETAILS = {
    "1": {
        "id": "1",
        "name": "ResNet50_July02_00-12-49",
        "author": "Mary",
        "host": "qingdeMBP",
        "python_version": "3.10.13",
        "run_time": "15分钟45秒",
        "config": {
            "model": "resnet50",
            "optim": "Adam",
            "lr": 0.0001,
            "batch_size": 16,
            "num_epochs": 20
        },
        "metrics": {
            "test_acc": 98.5714,
            "train_loss": 0.00103
        },
        "images": [
            {"url": "/static/sample_1.png"},
            {"url": "/static/img2.jpg"}
        ],
        "train_loss_curve": {
            "steps": [i for i in range(5)],
            "values": [random.random() for _ in range(5)]
        },
        "test_acc_curve": {
            "steps": [i for i in range(5)],
            "values": [98.0, 99.0, 99.5, 99.0, 98.5]
        },
        "logs": logs1,
        "env": {
            "实验": {
                "实验名称": "MNIST-LeNet-Web-5",
                "SwanLab版本": "0.3.26",
                "开始于": "2025/01/01 22:14:30",
                "运行时间": "9天3小时9分钟49秒",
                "日志目录": "D:\\Users\\19131\\Desktop\\base\\Mytorch_1.0.0\\cases\\web\\logs\\run-20250101_221429-fae1ee8b"
            },
            "系统": {
                "主机名": "sail",
                "操作系统": "Windows-10-10.0.22631-SP0",
                "进程ID": "9660"
            },
            "Python": {
                "版本": "3.9.20",
                "详细信息": "3.9.20 | packaged by conda-forge | (main, Sep 30 2024, 17:43:23) [MSC v.1929 64 bit (AMD64)]",
                "Python解释器": "D:\\anaconda\\envs\\torch\\python.exe",
                "运行目录": "D:\\Users\\19131\\Desktop\\base\\Mytorch_1.0.0\\cases\\web",
                "运行命令": ".\\mnist_lenet_web.py"
            },
            "Git": {
                "分支": "main",
                "commit": "abcdef1234567890",
                "远程仓库": "https://github.com/your/repo"
            }
        },
        "dataset_images": [
            {"url": f"/static/fire_sample{i}.jpg"} for i in range(1, 13)
        ],
    },
    "2": {
        "id": "2",
        "name": "VGG16_July02_00-10-08",
        "author": "Mary",
        "host": "qingdeMBP",
        "python_version": "3.10.13",
        "run_time": "12分钟30秒",
        "config": {
            "model": "vgg16",
            "optim": "Adam",
            "lr": 0.0001,
            "batch_size": 16,
            "num_epochs": 20
        },
        "metrics": {
            "test_acc": 98.0,
            "train_loss": 0.002
        },
        "images": [
            {"url": "/static/img3.jpg"},
            {"url": "/static/img4.jpg"}
        ],
        "train_loss_curve": {
            "steps": [i for i in range(5)],
            "values": [random.random() for _ in range(5)]
        },
        "test_acc_curve": {
            "steps": [i for i in range(5)],
            "values": [97.0, 98.0, 98.5, 98.0, 97.5]
        },
        "logs": logs2,
        "env": {
            "实验": {
                "实验名称": "MNIST-LeNet-Web-5",
                "SwanLab版本": "0.3.26",
                "开始于": "2025/01/01 22:14:30",
                "运行时间": "9天3小时9分钟49秒",
                "日志目录": "D:\\Users\\19131\\Desktop\\base\\Mytorch_1.0.0\\cases\\web\\logs\\run-20250101_221429-fae1ee8b"
            },
            "系统": {
                "主机名": "sail",
                "操作系统": "Windows-10-10.0.22631-SP0",
                "进程ID": "9660"
            },
            "Python": {
                "版本": "3.9.20",
                "详细信息": "3.9.20 | packaged by conda-forge | (main, Sep 30 2024, 17:43:23) [MSC v.1929 64 bit (AMD64)]",
                "Python解释器": "D:\\anaconda\\envs\\torch\\python.exe",
                "运行目录": "D:\\Users\\19131\\Desktop\\base\\Mytorch_1.0.0\\cases\\web",
                "运行命令": ".\\mnist_lenet_web.py"
            },
            "Git": {
                "分支": "main",
                "commit": "abcdef1234567890",
                "远程仓库": "https://github.com/your/repo"
            }
        },
        "dataset_images": [
            {"url": f"/static/fire_sample{i}.jpg"} for i in range(1, 13)
        ],
    }
}

RUNNING_STATUS = {}

def simulate_experiment_run(exp_id):
    RUNNING_STATUS[exp_id] = True
    db.update_experiment_status(exp_id, 'running')
    
    logs = DETAILS[exp_id]['logs']
    loss_curve = DETAILS[exp_id]['train_loss_curve'] if 'train_loss_curve' in DETAILS[exp_id] else {'steps': [], 'values': []}
    acc_curve = DETAILS[exp_id]['test_acc_curve'] if 'test_acc_curve' in DETAILS[exp_id] else {'steps': [], 'values': []}
    logs.clear()
    loss_curve['steps'].clear()
    loss_curve['values'].clear()
    acc_curve['steps'].clear()
    acc_curve['values'].clear()
    
    start_time = time.time()
    for epoch in range(1, 11):
        if not RUNNING_STATUS.get(exp_id):
            break
        # 模拟loss和acc
        loss = max(0.01, 1.0 - 0.1 * epoch + random.uniform(-0.05, 0.05))
        acc = min(99.0, 50.0 + 5.0 * epoch + random.uniform(-1, 1))
        now = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(start_time + epoch))
        
        # 保存到数据库
        db.add_training_record(exp_id, epoch, loss, acc)
        log_entry = {
            'time': now,
            'title': f'Epoch [{epoch}/10]  ---  Loss: [{loss:.4f}]  Accuracy: [{acc:.2f}%]',
            'type': 'train',
            'content': f'第{epoch}轮训练，损失{loss:.4f}，准确率{acc:.2f}%。'
        }
        logs.append(log_entry)
        db.add_log(exp_id, 'train', log_entry['title'], log_entry['content'])
        
        loss_curve['steps'].append(epoch)
        loss_curve['values'].append(loss)
        acc_curve['steps'].append(epoch)
        acc_curve['values'].append(acc)
        time.sleep(1)
    
    RUNNING_STATUS[exp_id] = False
    db.update_experiment_status(exp_id, 'completed')

@app.route('/')
def index():
    selected_id = EXPERIMENTS[0]['id'] if EXPERIMENTS else None
    return redirect(url_for('experiment_page', id=selected_id))

@app.route('/experiment/<id>')
def experiment_page(id):
    return render_template('index.html', experiments=EXPERIMENTS, detail=DETAILS.get(id, {}), selected_id=id)

@app.route('/api/experiments')
def api_experiments():
    return jsonify(EXPERIMENTS)

@app.route('/api/run_experiment/<id>', methods=['POST'])
def api_run_experiment(id):
    if RUNNING_STATUS.get(id):
        return jsonify({'status': 'already_running'})
    t = threading.Thread(target=simulate_experiment_run, args=(id,), daemon=True)
    t.start()
    return jsonify({'status': 'started'})

@app.route('/api/experiment/<id>')
def api_experiment_detail(id):
    detail = DETAILS.get(id, {})
    running = RUNNING_STATUS.get(id, False)
    
    # 从数据库获取训练记录
    records = db.get_training_records(id)
    if records:
        detail['train_loss_curve'] = {
            'steps': [r[0] for r in records],
            'values': [r[1] for r in records]
        }
        detail['test_acc_curve'] = {
            'steps': [r[0] for r in records],
            'values': [r[2] for r in records]
        }
    
    return jsonify({**detail, 'running': running})

@app.route('/api/cam_images/<id>')
def api_cam_images(id):
    """获取类激活图列表"""
    cam_images = db.get_cam_images(id)
    result = []
    for img in cam_images:
        result.append({
            'id': img[0],
            'cam_url': img[1],
            'original_url': img[2] or img[1],
            'predicted_class': img[3] or 'Unknown',
            'confidence': img[4] or 0.0,
            'created_at': img[5]
        })
    return jsonify(result)

@app.route('/api/experiment/<id>', methods=['DELETE'])
def api_delete_experiment(id):
    """删除实验"""
    if id in DETAILS:
        del DETAILS[id]
        # 从数据库删除（这里简化处理，实际应该删除数据库记录）
        return jsonify({'status': 'deleted'})
    return jsonify({'status': 'not_found'}), 404

if __name__ == '__main__':
    # 确保 static 和 templates 目录存在
    os.makedirs('static/js', exist_ok=True)
    os.makedirs('static/css', exist_ok=True)
    os.makedirs('templates', exist_ok=True)
    app.run(debug=True) 