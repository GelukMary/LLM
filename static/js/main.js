const { useState, useEffect } = React;
const { Layout, Menu, Card, Descriptions, Divider, Spin, Tabs, Input, Button, Tag, Avatar, Slider, Checkbox } = antd;
const { Sider, Content } = Layout;
const { TabPane } = Tabs;

// 侧边栏实验列表
function Sidebar({ experiments, onSelect, selectedId }) {
  return (
    <Menu
      mode="inline"
      selectedKeys={[selectedId]}
      style={{ height: '100%', borderRight: 0, minWidth: 220 }}
      onClick={({ key }) => onSelect(key)}
    >
      <Menu.ItemGroup key="g1" title={<span style={{fontWeight:'bold'}}>实验</span>}>
        {experiments.map(exp => (
          <Menu.Item key={exp.id}>{exp.name}</Menu.Item>
        ))}
      </Menu.ItemGroup>
    </Menu>
  );
}

// 顶部实验信息卡片
function ExperimentHeader({ detail }) {
  return (
    <div style={{display:'flex',alignItems:'center',justifyContent:'space-between',marginBottom:16}}>
      <div style={{display:'flex',alignItems:'center',gap:16}}>
        <span style={{fontSize:22,fontWeight:'bold'}}>{detail.name}</span>
        <Tag color="green">完成</Tag>
        <Button size="small" type="primary" ghost>更多详情</Button>
      </div>
      <div style={{display:'flex',alignItems:'center',gap:32}}>
        <span>创建者 <Avatar size={28} style={{margin:'0 4px'}} src="https://api.dicebear.com/7.x/miniavs/svg?seed=ZeyiLin" />{detail.author}</span>
        <span>主机名 {detail.host}</span>
        <span>Python版本 {detail.python_version}</span>
        <span>运行时间 {detail.run_time}</span>
      </div>
    </div>
  );
}

// 配置/指标卡片（带搜索）
function KVCard({ title, data }) {
  const [search, setSearch] = useState('');
  const filtered = Object.entries(data||{}).filter(([k,v]) => k.includes(search)||String(v).includes(search));
  return (
    <Card title={<span style={{background:'#e6f7ff',padding:'4px 12px',borderRadius:4}}>{title}</span>} size="small" style={{flex:1,marginRight:16}}>
      <Input.Search placeholder="搜索..." allowClear size="small" style={{marginBottom:8}} value={search} onChange={e=>setSearch(e.target.value)} />
      <table style={{width:'100%'}}>
        <thead><tr><th style={{textAlign:'left',color:'#888'}}>键</th><th style={{textAlign:'left',color:'#888'}}>值</th></tr></thead>
        <tbody>
          {filtered.map(([k,v])=>(<tr key={k}><td>{k}</td><td>{v}</td></tr>))}
        </tbody>
      </table>
    </Card>
  );
}

// 图片画廊（可滑动）
function ImageGallery({ images, step, onStepChange }) {
  const pageSize = 8;
  const totalSteps = Math.ceil((images?.length||0)/pageSize);
  const curStep = Math.min(step, totalSteps-1);
  const showImages = images?.slice(curStep*pageSize, (curStep+1)*pageSize) || [];
  return (
    <div style={{marginBottom:16}}>
      <div style={{display:'flex',gap:8,overflowX:'auto',padding:'8px 0'}}>
        {showImages.map((img, idx) => (
          <img
            key={idx}
            src={img.url}
            alt={img.label || ''}
            style={{ width: 120, height: 90, objectFit: 'cover', borderRadius: 4, boxShadow:'0 1px 4px #0001' }}
          />
        ))}
      </div>
      <div style={{display:'flex',alignItems:'center',gap:8,marginTop:8}}>
        <span>Step</span>
        <Slider min={0} max={Math.max(0,totalSteps-1)} value={curStep} onChange={onStepChange} style={{width:200}} />
        <span>{curStep+1}/{totalSteps}</span>
      </div>
    </div>
  );
}

// 曲线图表
function LineChart({ title, xData, yData, seriesName }) {
  const ref = React.useRef(null);
  useEffect(() => {
    if (ref.current && xData && yData) {
      const chart = echarts.init(ref.current);
      chart.setOption({
        title: { text: title, left: 'center', top: 10, textStyle:{fontSize:16} },
        tooltip: { trigger: 'axis' },
        xAxis: { type: 'category', data: xData },
        yAxis: { type: 'value' },
        series: [{
          name: seriesName,
          data: yData,
          type: 'line',
          smooth: true,
          showSymbol: false,
          lineStyle: { width: 2 }
        }]
      });
      return () => chart.dispose();
    }
  }, [xData, yData, title, seriesName]);
  return <div ref={ref} style={{ height: 260, width: '100%', background:'#fff', borderRadius:8 }} />;
}

// 实验对比曲线
function CompareCharts({ selectedIds, experiments }) {
  const [details, setDetails] = useState([]);
  useEffect(()=>{
    Promise.all(selectedIds.map(id=>fetch(`/api/experiment/${id}`).then(r=>r.json()))).then(setDetails);
  },[selectedIds]);
  if(details.length===0) return <Spin style={{margin:40}}/>;
  const steps = details[0]?.train_loss?.steps || [];
  return (
    <div style={{display:'flex',gap:24}}>
      <div style={{flex:1}}>
        <div style={{fontWeight:'bold',marginBottom:8}}>train_loss</div>
        <CompareLineChart details={details} metric="train_loss" />
      </div>
      <div style={{flex:1}}>
        <div style={{fontWeight:'bold',marginBottom:8}}>test_acc</div>
        <CompareLineChart details={details} metric="test_acc" />
      </div>
    </div>
  );
}
function CompareLineChart({ details, metric }) {
  const ref = React.useRef(null);
  useEffect(() => {
    if (ref.current && details.length>0) {
      const chart = echarts.init(ref.current);
      chart.setOption({
        tooltip: { trigger: 'axis' },
        legend: { data: details.map(d=>d.name) },
        xAxis: { type: 'category', data: details[0][metric]?.steps||[] },
        yAxis: { type: 'value' },
        series: details.map(d=>(
          {
            name: d.name,
            data: d[metric]?.values||[],
            type: 'line',
            smooth: true,
            showSymbol: false,
            lineStyle: { width: 2 }
          }
        ))
      });
      return () => chart.dispose();
    }
  }, [details, metric]);
  return <div ref={ref} style={{ height: 260, width: '100%', background:'#fff', borderRadius:8 }} />;
}

// 主内容区
function ExperimentDetail({ experimentId, allExperiments }) {
  const [detail, setDetail] = useState(null);
  const [tab, setTab] = useState('card');
  const [imgStep, setImgStep] = useState(0);
  useEffect(() => {
    if (experimentId) {
      setDetail(null);
      fetch(`/api/experiment/${experimentId}`)
        .then(res => res.json())
        .then(d => { setDetail(d); setImgStep(0); });
    }
  }, [experimentId]);
  if (!detail) return <Spin style={{ margin: 40 }} />;
  return (
    <div>
      <ExperimentHeader detail={detail} />
      <Tabs activeKey={tab} onChange={setTab} style={{background:'#fff',borderRadius:8,padding:'0 8px'}}>
        <TabPane tab={<span><i className="anticon anticon-appstore"/>实验卡片</span>} key="card">
          <div style={{display:'flex',gap:16,marginBottom:16}}>
            <KVCard title="配置" data={detail.config||{}} />
            <KVCard title="指标" data={detail.metrics||{}} />
          </div>
          <div style='text-align:center;margin-bottom:16px;'>
            <img src='/static/image.png' alt='自定义图片' style='max-width:420px;max-height:260px;box-shadow:none;border-radius:0;margin-bottom:8px;'>
            <img src='/static/screenshot_20250629_183456.png' alt='截图' style='max-width:420px;max-height:260px;box-shadow:none;border-radius:0;'>
          </div>
        </TabPane>
        <TabPane tab={<span><i className="anticon anticon-picture"/>图像</span>} key="image">
          <ImageGallery images={detail.images||[]} step={imgStep} onStepChange={setImgStep} />
        </TabPane>
        <TabPane tab={<span><i className="anticon anticon-line-chart"/>图表</span>} key="chart">
          <div style={{display:'flex',gap:24}}>
            <div style={{flex:1}}>
              <LineChart title="train_loss" xData={detail.train_loss?.steps||[]} yData={detail.train_loss?.values||[]} seriesName="train_loss" />
            </div>
            <div style={{flex:1}}>
              <LineChart title="test_acc" xData={detail.test_acc?.steps||[]} yData={detail.test_acc?.values||[]} seriesName="test_acc" />
            </div>
          </div>
        </TabPane>
        <TabPane tab={<span><i className="anticon anticon-file-text"/>日志</span>} key="log">
          <div style={{padding:32,color:'#888'}}>暂无日志内容</div>
        </TabPane>
        <TabPane tab={<span><i className="anticon anticon-setting"/>环境</span>} key="env">
          <div style={{padding:32,color:'#888'}}>暂无环境信息</div>
        </TabPane>
      </Tabs>
    </div>
  );
}

// 实验对比页面
function ComparePage({ experiments }) {
  const [selected, setSelected] = useState(experiments.slice(0,2).map(e=>e.id));
  return (
    <div>
      <div style={{marginBottom:16}}>
        <span style={{fontWeight:'bold',marginRight:8}}>选择实验对比：</span>
        {experiments.map(e=>(
          <Checkbox key={e.id} checked={selected.includes(e.id)} onChange={ev=>{
            if(ev.target.checked) setSelected([...selected,e.id]);
            else setSelected(selected.filter(id=>id!==e.id));
          }}>{e.name}</Checkbox>
        ))}
      </div>
      <CompareCharts selectedIds={selected} experiments={experiments} />
    </div>
  );
}

// 总入口
function App() {
  const [experiments, setExperiments] = useState([]);
  const [selectedId, setSelectedId] = useState(null);
  const [mainTab, setMainTab] = useState('exp');
  useEffect(() => {
    fetch('/api/experiments')
      .then(res => res.json())
      .then(data => {
        setExperiments(data);
        if (data.length > 0) setSelectedId(data[0].id);
      });
  }, []);
  return (
    <Layout style={{ minHeight: '100vh' }}>
      <Sider width={240} style={{ background: '#fff', borderRight:'1px solid #eee' }}>
        <div style={{height:44}}></div>
        <Sidebar
          experiments={experiments}
          onSelect={id=>{setSelectedId(id);setMainTab('exp')}}
          selectedId={selectedId}
        />
        <Menu mode="inline" selectedKeys={[mainTab]} style={{marginTop:32}}>
          <Menu.Item key="exp" onClick={()=>setMainTab('exp')}>实验详情</Menu.Item>
          <Menu.Item key="compare" onClick={()=>setMainTab('compare')}>图表对比视图</Menu.Item>
        </Menu>
      </Sider>
      <Layout>
        <Content style={{ margin: 24, background: '#f5f6fa', padding: 0 }}>
          <div style={{background:'#fff',borderRadius:8,padding:24,minHeight:600}}>
            {mainTab==='exp' && selectedId && <ExperimentDetail experimentId={selectedId} allExperiments={experiments} />}
            {mainTab==='compare' && <ComparePage experiments={experiments} />}
          </div>
        </Content>
      </Layout>
    </Layout>
  );
}

ReactDOM.render(<App />, document.getElementById('root')); 