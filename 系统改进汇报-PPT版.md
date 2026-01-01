# Web可视化训练系统改进汇报
## PPT演示版本

---

## 幻灯片 1：封面

# Web可视化训练系统改进汇报

**汇报人**：[您的姓名]  
**日期**：2024年7月

---

## 幻灯片 2：改进概述

# 改进概述

### 核心成果
- ✅ **四大核心功能模块**
- ✅ **12项具体功能点**
- ✅ **对标业界先进系统**

### 独特优势
- 🎯 **类激活图（CAM）可视化** - 参考系统不具备

---

## 幻灯片 3：改进内容总览

# 主要改进内容

| 模块 | 功能点 | 状态 |
|------|--------|------|
| **实验管理** | 概览、搜索、删除 | ✅ |
| **图表交互** | 缩放、详情、复制 | ✅ |
| **训练控制** | 参数设置、状态监控 | ✅ |
| **日志管理** | 复制、下载 | ✅ |

---

## 幻灯片 4：实验管理功能增强

# 实验管理功能增强

### 改进前
- ❌ 仅支持侧边栏选择
- ❌ 无法快速浏览状态
- ❌ 缺少搜索和删除

### 改进后
- ✅ 实验列表集中展示
- ✅ 实时搜索过滤
- ✅ 实验删除功能
- ✅ 快速跳转详情

### 技术要点
- Fetch API异步获取
- 事件驱动搜索
- RESTful API删除接口

---

## 幻灯片 5：实验管理核心代码

# 实验管理核心代码

```javascript
// 实验概览页面渲染
function showExperimentOverview() {
    let html = `<div class='card'>
        <input type='text' id='exp-search-input' 
               placeholder='搜索实验名称...' 
               oninput='filterExperiments()'>
        <div id='exp-overview-list'></div>
    </div>`;
    document.getElementById('main-content').innerHTML = html;
    renderExperimentList();
}

// 实时搜索过滤
function filterExperiments() {
    let search = document.getElementById('exp-search-input').value.toLowerCase();
    document.querySelectorAll('[data-exp-name]').forEach(el => {
        el.style.display = el.getAttribute('data-exp-name')
            .toLowerCase().includes(search) ? '' : 'none';
    });
}
```

---

## 幻灯片 6：图表交互功能增强

# 图表交互功能增强

### 改进前
- ❌ 仅支持基本显示
- ❌ 无法缩放查看细节
- ❌ 无法复制数据

### 改进后
- ✅ 双模式数据缩放（滑块+滚轮）
- ✅ 数据点详情展示
- ✅ 一键复制数据点

### 技术要点
- ECharts dataZoom组件
- 自定义tooltip.formatter
- Clipboard API

---

## 幻灯片 7：图表交互核心代码

# 图表交互核心代码

```javascript
// ECharts配置（支持缩放和数据复制）
chart.setOption({
    // 双模式数据缩放
    dataZoom: [
        {type: 'slider', start: 0, end: 100},  // 滑块缩放
        {type: 'inside', start: 0, end: 100}    // 鼠标滚轮缩放
    ],
    tooltip: {
        formatter: function(params) {
            let result = params[0].name + '<br/>';
            params.forEach(param => {
                result += param.seriesName + ': ' + param.value + '<br/>';
            });
            // 在工具提示中嵌入复制按钮
            result += '<button onclick="copyChartData(...)">复制数据</button>';
            return result;
        }
    }
});
```

---

## 幻灯片 8：训练控制面板

# 训练控制面板（全新模块）

### 三大子模块

#### 1. 网络结构参数修改
- Conv1/Conv2卷积核大小
- 输出通道数设置
- 实时结构图可视化

#### 2. 训练参数设置
- 学习率、批量大小、训练轮数
- 优化器选择
- **实时参数验证**

#### 3. 训练状态监控
- 实时显示轮次、批次、准确率、损失值
- 运行时间统计

---

## 幻灯片 9：训练控制核心代码

# 训练控制核心代码

```javascript
// 参数验证机制（实时反馈）
function validateLearningRate(input) {
    let val = parseFloat(input.value);
    let errorDiv = document.getElementById('lr-error');
    
    if(isNaN(val) || val < 0 || val > 1) {
        errorDiv.textContent = '学习率必须在0-1之间';
        input.style.borderColor = '#ff4d4f';  // 红色边框
    } else {
        errorDiv.textContent = '';
        input.style.borderColor = '#d9d9d9';  // 恢复正常
    }
}

// 训练状态实时解析
function updateTrainStatus(data, startTime) {
    let logs = data.logs || [];
    if(logs.length > 0) {
        let lastLog = logs[logs.length - 1];
        // 使用正则表达式提取信息
        let epochMatch = lastLog.title.match(/Epoch \[(\d+)\/10\]/);
        if(epochMatch) {
            document.getElementById('current-epoch').textContent = epochMatch[1];
        }
    }
}
```

---

## 幻灯片 10：日志功能增强

# 日志功能增强

### 改进前
- ❌ 仅支持查看和搜索
- ❌ 无法复制日志
- ❌ 无法导出文件

### 改进后
- ✅ 单条日志复制
- ✅ 全部日志复制
- ✅ 日志文件下载（.txt格式）

### 技术要点
- Clipboard API
- Blob对象创建文件
- URL.createObjectURL()

---

## 幻灯片 11：日志功能核心代码

# 日志功能核心代码

```javascript
// 日志文件下载（Blob API实现）
function downloadLogs() {
    let logs = window.currentLogs || [];
    
    // 格式化所有日志
    let text = logs.map(log => 
        `[${log.time}] [${log.type||'info'}] ${log.title}\n${log.content}`
    ).join('\n\n');
    
    // 创建Blob对象
    let blob = new Blob([text], {type: 'text/plain'});
    
    // 创建临时URL并触发下载
    let url = URL.createObjectURL(blob);
    let a = document.createElement('a');
    a.href = url;
    a.download = `experiment_logs_${window.currentExpId}_${Date.now()}.txt`;
    a.click();
    
    // 释放内存
    URL.revokeObjectURL(url);
}
```

---

## 幻灯片 12：技术架构

# 技术架构

### 前端技术栈
- **核心**：原生JavaScript (ES6+)
- **图表**：ECharts 5.4.3
- **模板**：Jinja2
- **样式**：内联CSS + 响应式

### 后端技术栈
- **框架**：Flask 2.x
- **数据库**：SQLite 3
- **并发**：Python threading

### 数据交互
- **协议**：RESTful API
- **格式**：JSON
- **更新**：客户端轮询（1.5秒）

---

## 幻灯片 13：系统架构图

# 系统架构

```
┌─────────────────────────────┐
│   用户界面层 (Frontend)      │
│  ┌──────┐ ┌──────┐ ┌──────┐ │
│  │实验概览│ │图表交互│ │训练控制│ │
│  └──────┘ └──────┘ └──────┘ │
└─────────────────────────────┘
          ↕ RESTful API
┌─────────────────────────────┐
│   业务逻辑层 (Backend)       │
│  ┌──────┐ ┌──────┐ ┌──────┐ │
│  │Flask │ │数据验证│ │训练模拟│ │
│  └──────┘ └──────┘ └──────┘ │
└─────────────────────────────┘
          ↕ SQL操作
┌─────────────────────────────┐
│   数据持久层 (Database)      │
│  ┌──────┐ ┌──────┐ ┌──────┐ │
│  │实验表│ │训练记录│ │类激活图│ │
│  └──────┘ └──────┘ └──────┘ │
└─────────────────────────────┘
```

---

## 幻灯片 14：关键技术实现

# 关键技术实现

### 1. 实时数据更新机制
```javascript
function startRealtimeUpdate() {
    let startTime = Date.now();
    realtimeTimer = setInterval(() => {
        fetch('/api/experiment/' + id)
            .then(res => res.json())
            .then(data => {
                updateImagePanel(data);
                updateLogPanel(data.logs);
                updateTrainStatus(data, startTime);
            });
    }, 1500);
}
```

### 2. 参数验证机制
- 实时验证，无需提交
- 视觉反馈（红色边框）
- 支持边界值验证

---

## 幻灯片 15：改进效果

# 改进效果与优势

### 功能完整性提升
- **改进前**：基础可视化功能
- **改进后**：完整的实验管理、可视化、训练控制一体化平台

### 用户体验提升
- ✅ 操作便捷性（一站式管理）
- ✅ 实时性（1.5秒刷新）
- ✅ 安全性（参数验证、确认对话框）

### 技术优势
- ✅ 轻量级架构（无框架依赖）
- ✅ 可扩展性（RESTful API）
- ✅ 独有功能（类激活图可视化）

---

## 幻灯片 16：功能对比表

# 功能对比表

| 功能模块 | 参考系统 | 我们的系统 | 状态 |
|---------|---------|----------|------|
| 实验卡片 | ✅ | ✅ | 已实现 |
| 图表显示 | ✅ | ✅ | 已实现 |
| 图表放大 | ✅ | ✅ | **新增** |
| 数据复制 | ✅ | ✅ | **新增** |
| 实验概览 | ✅ | ✅ | **新增** |
| 训练控制面板 | ✅ | ✅ | **新增** |
| 参数验证 | ✅ | ✅ | **新增** |
| 日志下载 | ✅ | ✅ | **新增** |
| **类激活图** | ❌ | ✅ | **我们独有** |

---

## 幻灯片 17：总结

# 总结

### 核心成果
- ✅ 四大核心模块开发完成
- ✅ 12项功能点全部实现
- ✅ 对标参考系统，功能完整

### 技术特点
- 🚀 **轻量级、高性能、易维护**
- 🎯 **原生JavaScript + ECharts**
- 💾 **Flask + SQLite**

### 独特优势
- 🌟 **类激活图可视化** - 参考系统不具备

### 未来展望
- 支持更多模型类型
- 增强实验对比分析
- 实现分布式训练监控

---

## 幻灯片 18：谢谢观看

# 谢谢观看

## Web可视化训练系统改进汇报

**问题与讨论**

---

## 附录：核心代码索引

### 实验管理
- `showExperimentOverview()` - 显示实验概览
- `filterExperiments()` - 实时搜索过滤
- `deleteExperiment(id)` - 删除实验

### 图表交互
- `updateImagePanel(d)` - 更新图表配置
- `copyChartData(index, type)` - 复制数据点

### 训练控制
- `renderTrainPanel(d)` - 渲染训练面板
- `validateLearningRate()` - 验证学习率
- `updateTrainStatus()` - 更新训练状态

### 日志功能
- `copyLog(idx)` - 复制单条日志
- `copyAllLogs()` - 复制全部日志
- `downloadLogs()` - 下载日志文件




