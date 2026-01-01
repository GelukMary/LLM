# Web可视化训练系统 - 新增功能说明

## 1. 类激活图 (CAM) 可视化功能

### 功能描述
- 新增"类激活图"选项卡，展示模型的类激活图可视化结果
- 支持原图和CAM图的对比展示
- 显示预测类别和置信度
- 点击图片可放大查看

### 使用方法
1. 在实验详情页面，点击"类激活图"选项卡
2. 系统会自动加载该实验的所有类激活图
3. 每个类激活图卡片显示：
   - 预测类别和置信度
   - 原图和CAM图的对比
   - 点击图片可放大查看

### API接口
- `GET /api/cam_images/<id>` - 获取指定实验的类激活图列表

## 2. 数据库设计

### 数据库文件
- 使用SQLite数据库，文件名为 `experiments.db`
- 数据库文件会在首次运行时自动创建

### 数据表结构

#### 1. experiments (实验表)
- `id`: 实验ID (主键)
- `name`: 实验名称
- `author`: 作者
- `host`: 主机名
- `python_version`: Python版本
- `model_type`: 模型类型
- `optimizer`: 优化器
- `learning_rate`: 学习率
- `batch_size`: 批次大小
- `num_epochs`: 训练轮数
- `status`: 实验状态 (pending/running/completed)
- `created_at`: 创建时间
- `updated_at`: 更新时间

#### 2. training_records (训练记录表)
- `id`: 记录ID (主键，自增)
- `experiment_id`: 实验ID (外键)
- `epoch`: 训练轮次
- `train_loss`: 训练损失
- `test_acc`: 测试准确率
- `timestamp`: 记录时间

#### 3. cam_images (类激活图表)
- `id`: 图片ID (主键，自增)
- `experiment_id`: 实验ID (外键)
- `image_path`: CAM图片路径
- `original_image_path`: 原图路径
- `predicted_class`: 预测类别
- `confidence`: 置信度
- `created_at`: 创建时间

#### 4. logs (日志表)
- `id`: 日志ID (主键，自增)
- `experiment_id`: 实验ID (外键)
- `log_type`: 日志类型
- `title`: 日志标题
- `content`: 日志内容
- `timestamp`: 日志时间

### 数据库操作
所有数据库操作都封装在 `database.py` 中的 `Database` 类中：
- `add_experiment()` - 添加实验
- `add_training_record()` - 添加训练记录
- `get_training_records()` - 获取训练记录
- `add_cam_image()` - 添加类激活图
- `get_cam_images()` - 获取类激活图列表
- `add_log()` - 添加日志
- `get_logs()` - 获取日志列表
- `update_experiment_status()` - 更新实验状态

## 3. 在线训练系统改进

### 改进内容
1. **数据持久化**: 训练过程中的所有数据都会保存到数据库
2. **状态管理**: 实验状态（pending/running/completed）会实时更新到数据库
3. **训练记录**: 每个epoch的训练损失和准确率都会保存到数据库
4. **日志记录**: 所有训练日志都会保存到数据库

### 工作流程
1. 点击"运行"按钮启动实验
2. 实验状态更新为"running"
3. 每个epoch的训练数据自动保存到数据库
4. 训练日志实时写入数据库
5. 训练完成后状态更新为"completed"
6. 前端通过API实时获取最新数据并更新界面

## 4. 前端界面改进

### 新增选项卡
- **类激活图**: 展示模型的类激活图可视化结果

### 界面特性
- 响应式布局，适配不同屏幕尺寸
- 图片点击放大功能
- 实时数据更新
- 美观的卡片式设计

## 使用说明

### 启动系统
```bash
python app.py
```

### 访问系统
打开浏览器访问: `http://localhost:5000`

### 查看类激活图
1. 选择任意实验
2. 点击"类激活图"选项卡
3. 查看该实验的所有类激活图

### 运行实验
1. 选择实验
2. 点击"运行"按钮
3. 切换到"图像"或"实验日志"选项卡查看实时更新
4. 训练数据会自动保存到数据库

## 注意事项

1. **类激活图文件**: 需要将类激活图文件放在 `static/` 目录下
2. **数据库文件**: 首次运行会自动创建 `experiments.db` 数据库文件
3. **图片路径**: 确保类激活图的路径在数据库中正确配置




