<template>
  <div>
    <!-- 欢迎信息 -->
    <div class="mb-6">
      <h1 class="text-2xl font-bold mb-2">欢迎使用珠三角地区淡水养殖数字孪生系统</h1>
      <p class="text-secondary-600">实时监测养殖环境，智能预测生产趋势，优化养殖管理决策</p>
    </div>
    
    <!-- 状态卡片 -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-6">
      <!-- 水质状态 -->
      <div class="card">
        <div class="flex items-center justify-between mb-4">
          <h3 class="font-medium">水质状态</h3>
          <div class="w-10 h-10 rounded-full bg-primary-100 flex items-center justify-center">
            <svg class="w-5 h-5 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 14l-7 7m0 0l-7-7m7 7V3"></path>
            </svg>
          </div>
        </div>
        <div class="space-y-2">
          <div class="flex justify-between">
            <span class="text-secondary-500">温度</span>
            <span class="font-medium">25.2 °C</span>
          </div>
          <div class="flex justify-between">
            <span class="text-secondary-500">溶氧</span>
            <span class="font-medium">6.1 mg/L</span>
          </div>
          <div class="flex justify-between">
            <span class="text-secondary-500">pH值</span>
            <span class="font-medium">7.0</span>
          </div>
          <div class="flex justify-between">
            <span class="text-secondary-500">氨氮</span>
            <span class="font-medium">0.1 mg/L</span>
          </div>
        </div>
        <div class="mt-4">
          <router-link to="/water-quality" class="text-primary-600 hover:underline text-sm">
            查看详情 →
          </router-link>
        </div>
      </div>
      
      <!-- 鱼类状态 -->
      <div class="card">
        <div class="flex items-center justify-between mb-4">
          <h3 class="font-medium">鱼类状态</h3>
          <div class="w-10 h-10 rounded-full bg-success-100 flex items-center justify-center">
            <svg class="w-5 h-5 text-success-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"></path>
            </svg>
          </div>
        </div>
        <div class="space-y-2">
          <div class="flex justify-between">
            <span class="text-secondary-500">总鱼数</span>
            <span class="font-medium">100 尾</span>
          </div>
          <div class="flex justify-between">
            <span class="text-secondary-500">平均健康度</span>
            <span class="font-medium">95%</span>
          </div>
          <div class="flex justify-between">
            <span class="text-secondary-500">平均体重</span>
            <span class="font-medium">1.2 kg</span>
          </div>
          <div class="flex justify-between">
            <span class="text-secondary-500">生长率</span>
            <span class="font-medium">0.7%/天</span>
          </div>
        </div>
        <div class="mt-4">
          <router-link to="/fish-growth" class="text-success-600 hover:underline text-sm">
            查看详情 →
          </router-link>
        </div>
      </div>
      
      <!-- 疾病预警 -->
      <div class="card">
        <div class="flex items-center justify-between mb-4">
          <h3 class="font-medium">疾病预警</h3>
          <div class="w-10 h-10 rounded-full bg-warning-100 flex items-center justify-center">
            <svg class="w-5 h-5 text-warning-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-.633-1.964-.633-2.732 0L3.34 16c-.77.633.192 3 1.732 3z"></path>
            </svg>
          </div>
        </div>
        <div class="space-y-2">
          <div class="flex justify-between">
            <span class="text-secondary-500">风险等级</span>
            <span class="font-medium text-success-600">低</span>
          </div>
          <div class="flex justify-between">
            <span class="text-secondary-500">预警数量</span>
            <span class="font-medium">0</span>
          </div>
          <div class="flex justify-between">
            <span class="text-secondary-500">健康鱼群</span>
            <span class="font-medium">98%</span>
          </div>
          <div class="flex justify-between">
            <span class="text-secondary-500">最近检测</span>
            <span class="font-medium">2小时前</span>
          </div>
        </div>
        <div class="mt-4">
          <router-link to="/disease-warning" class="text-warning-600 hover:underline text-sm">
            查看详情 →
          </router-link>
        </div>
      </div>
      
      <!-- 经济效益 -->
      <div class="card">
        <div class="flex items-center justify-between mb-4">
          <h3 class="font-medium">经济效益</h3>
          <div class="w-10 h-10 rounded-full bg-success-100 flex items-center justify-center">
            <svg class="w-5 h-5 text-success-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6"></path>
            </svg>
          </div>
        </div>
        <div class="space-y-2">
          <div class="flex justify-between">
            <span class="text-secondary-500">日成本</span>
            <span class="font-medium">¥1,500</span>
          </div>
          <div class="flex justify-between">
            <span class="text-secondary-500">预计收入</span>
            <span class="font-medium">¥80,000</span>
          </div>
          <div class="flex justify-between">
            <span class="text-secondary-500">利润率</span>
            <span class="font-medium">37.5%</span>
          </div>
          <div class="flex justify-between">
            <span class="text-secondary-500">投资回报</span>
            <span class="font-medium">60%</span>
          </div>
        </div>
        <div class="mt-4">
          <router-link to="/economic-analysis" class="text-success-600 hover:underline text-sm">
            查看详情 →
          </router-link>
        </div>
      </div>
    </div>
    
    <!-- 图表区域 -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <!-- 水质趋势 -->
      <div class="card">
        <h3 class="font-medium mb-4">水质趋势（24小时）</h3>
        <div class="h-64 bg-secondary-50 rounded-md flex items-center justify-center">
          <div id="waterQualityChart"></div>
        </div>
      </div>
      
      <!-- 鱼类生长趋势 -->
      <div class="card">
        <h3 class="font-medium mb-4">鱼类生长趋势（30天）</h3>
        <div class="h-64 bg-secondary-50 rounded-md flex items-center justify-center">
          <div id="fishGrowthChart"></div>
        </div>
      </div>
    </div>
    
    <!-- 系统通知 -->
    <div class="mt-6">
      <div class="card">
        <h3 class="font-medium mb-4">系统通知</h3>
        <div class="space-y-3">
          <div class="flex items-start space-x-3">
            <div class="w-8 h-8 rounded-full bg-success-100 flex items-center justify-center flex-shrink-0 mt-0.5">
              <svg class="w-4 h-4 text-success-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path>
              </svg>
            </div>
            <div>
              <p class="font-medium">系统运行正常</p>
              <p class="text-sm text-secondary-500">所有传感器数据正常，系统运行状态良好</p>
              <p class="text-xs text-secondary-400 mt-1">2024-01-01 08:00:00</p>
            </div>
          </div>
          <div class="flex items-start space-x-3">
            <div class="w-8 h-8 rounded-full bg-info-100 flex items-center justify-center flex-shrink-0 mt-0.5">
              <svg class="w-4 h-4 text-info-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path>
              </svg>
            </div>
            <div>
              <p class="font-medium">水质参数更新</p>
              <p class="text-sm text-secondary-500">水质监测数据已更新，各项指标正常</p>
              <p class="text-xs text-secondary-400 mt-1">2024-01-01 07:30:00</p>
            </div>
          </div>
          <div class="flex items-start space-x-3">
            <div class="w-8 h-8 rounded-full bg-warning-100 flex items-center justify-center flex-shrink-0 mt-0.5">
              <svg class="w-4 h-4 text-warning-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-.633-1.964-.633-2.732 0L3.34 16c-.77.633.192 3 1.732 3z"></path>
              </svg>
            </div>
            <div>
              <p class="font-medium">饵料投放提醒</p>
              <p class="text-sm text-secondary-500">预计3小时后需要投放饵料，请提前准备</p>
              <p class="text-xs text-secondary-400 mt-1">2024-01-01 07:00:00</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'DashboardView',
  mounted() {
    // 初始化图表
    this.initCharts()
  },
  methods: {
    initCharts() {
      // 这里将集成ECharts图表库
      // 暂时显示占位内容
      console.log('初始化仪表盘图表')
    }
  }
}
</script>

<style scoped>
/* 组件特定样式 */
</style>